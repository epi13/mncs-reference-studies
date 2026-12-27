"""Reproduce public known-answer vectors and audit native observations."""
import argparse
import hashlib
import hmac
import json
import tempfile
from pathlib import Path

import build_crypto_corpora


class CryptoError(RuntimeError):
    pass


def check_oracle() -> None:
    for msg_hex, digest_hex in build_crypto_corpora.SHA256.items():
        got = hashlib.sha256(bytes.fromhex(msg_hex)).hexdigest()
        if got != digest_hex:
            raise CryptoError(f"oracle rejects SHA-256 pin {msg_hex[:16]}")
    for name, key_hex, data_hex, tag_hex in build_crypto_corpora.HMAC:
        got = hmac.new(bytes.fromhex(key_hex), bytes.fromhex(data_hex),
                       hashlib.sha256).hexdigest()
        if got != tag_hex:
            raise CryptoError(f"oracle rejects HMAC pin {name}")
    for name, vec in build_crypto_corpora.HKDF.items():
        salt = bytes.fromhex(vec["salt"])
        ikm = bytes.fromhex(vec["ikm"])
        info = bytes.fromhex(vec["info"])
        prk = hmac.new(salt, ikm, hashlib.sha256).digest()
        if prk.hex() != vec["prk"]:
            raise CryptoError(f"oracle rejects HKDF {name} PRK")
        out, blk, i = b"", b"", 1
        while len(out) < 32:
            blk = hmac.new(prk, blk + info + bytes([i]), hashlib.sha256).digest()
            out += blk
            i += 1
        if out[:32].hex() != vec["t1"]:
            raise CryptoError(f"oracle rejects HKDF {name} T1")
    try:
        from cryptography.exceptions import InvalidSignature
        from cryptography.hazmat.primitives.asymmetric.ed25519 import (
            Ed25519PublicKey,
        )
    except ImportError as exc:
        raise CryptoError(f"ed25519 oracle unavailable: {exc}")
    for name, (pk_hex, msg_hex, sig_hex) in build_crypto_corpora.ED.items():
        pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(pk_hex))
        try:
            pub.verify(bytes.fromhex(sig_hex), bytes.fromhex(msg_hex))
        except InvalidSignature:
            raise CryptoError(f"oracle rejects Ed25519 pin {name}")
    print("oracle agrees with all pinned vectors")


BACKENDS = ("mncs-research-bytecode", "mncs-portable-wasm-mvp", "mncs-cranelift")


def verify(root: Path, reports: bool) -> None:
    check_oracle()
    total = 0
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp)
        build_crypto_corpora.build(fresh)
        for file in fresh.glob("*.json"):
            if file.read_text() != (root / "corpora" / file.name).read_text():
                raise CryptoError(f"vector drift in {file.name}")
            corpus = json.loads(file.read_text())
            kernel = file.stem.split("-")[1]
            for backend in BACKENDS:
                selected = [c for c in corpus["cases"] if backend in c.get("backends", BACKENDS)]
                if not selected:
                    continue
                if len(selected) != len(corpus["cases"]):
                    subset = json.loads((root / "corpora" / "hkdf-cranelift.json").read_text())
                    if subset != dict(corpus, cases=selected):
                        raise CryptoError("Cranelift subset drift")
                if not reports:
                    continue
                path = root / "target" / "experiments" / kernel / backend / "result.json"
                report = json.loads(path.read_text(encoding="utf-8"))
                if report["backend"]["name"] != backend or report["status"] not in ("PASS", "UNKNOWN"):
                    raise CryptoError(f"unexpected backend or status in {path}")
                expected = {c["id"]: c["expected"] for c in selected}
                cases = report["cases"]
                actual = {c["case_id"]: c["returned"] for c in cases}
                if (len(cases) != len(selected) or len(expected) != len(selected)
                        or any(c["expectation_met"] is not True for c in cases)
                        or json.dumps(actual, sort_keys=True) != json.dumps(expected, sort_keys=True)):
                    raise CryptoError(f"incomplete or mismatched observations in {path}")
                total += len(cases)
                print(kernel, backend, report["status"], len(cases), report.get("unresolved_reasons"))
    print("vectors in sync")
    if reports:
        print(f"{total} applicable observations match the published pins")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--reports", action="store_true")
    args = parser.parse_args()
    verify(args.checkout, args.reports)
