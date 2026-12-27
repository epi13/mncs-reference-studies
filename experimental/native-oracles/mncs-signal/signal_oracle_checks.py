"""Independent checks of frozen Signal vectors and native observations."""

from __future__ import annotations

import json
import os
import re
import struct
import tempfile
from pathlib import Path

import build_signal_corpora

ROOT = Path(os.environ["SIGNAL_ROOT"]).resolve()


def f64_bits(value: float) -> int:
    return struct.unpack("<Q", struct.pack("<d", value))[0]


def test_float_encoding_roundtrips() -> None:
    for value in (0.0, -1.0, 0.1, 1e-12, 6.283185307179586, 1.7976931348623157e308):
        encoded = build_signal_corpora.f64(value)["float"]["bits"]
        assert encoded == f64_bits(value)
        back = struct.unpack("<d", struct.pack("<Q", encoded))[0]
        assert back == value


def test_integer_encoding_is_unsigned64() -> None:
    encoded = build_signal_corpora.u64(4)
    assert encoded == {"integer": {"value": 4, "type": {"bits": 64, "signed": False}}}


def test_generator_is_deterministic() -> None:
    with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
        build_signal_corpora.build(Path(first))
        build_signal_corpora.build(Path(second))
        for name, _, _ in build_signal_corpora.KERNELS:
            left = (Path(first) / f"signal-{name}-corpus.json").read_text()
            right = (Path(second) / f"signal-{name}-corpus.json").read_text()
            assert left == right
            pinned = (ROOT / "corpora"
                      / f"signal-{name}-corpus.json")
            assert left == pinned.read_text(), f"corpus drift: {name}"


def test_oracle_vectors_match_known_dft() -> None:
    # The generator's oracle must reproduce textbook values; if numpy ever
    # disagrees here, the frozen corpora (not the kernels) are suspect.
    import numpy as np

    X = np.fft.fft(np.array([1.0, 2.0, 3.0, 4.0]))
    assert X[0] == 10.0
    assert abs(X[1] - (-2 + 2j)) < 1e-12
    hann3 = 0.5 * (1 - np.cos(2 * np.pi * 3 / 7))
    assert abs(hann3 - 0.9504844339512095) < 1e-15


def test_agreement_comparison_is_strict() -> None:
    a = [{"float": {"bits": 1, "type": {"bits": 64}}}]
    b = [{"float": {"bits": 2, "type": {"bits": 64}}}]
    assert json.dumps(a, sort_keys=True) != json.dumps(b, sort_keys=True)
    assert json.dumps(a, sort_keys=True) == json.dumps(a, sort_keys=True)


def test_ci_dependencies_have_manifest_contracts() -> None:
    root = ROOT
    manifest = json.loads((root / ".mncs" / "project.json").read_text())
    ci_repositories = set(re.findall(
        r"^\s*repository:\s*epi13/([A-Za-z0-9_-]+)\s*$",
        (root / ".github" / "workflows" / "ci.yml").read_text(),
        flags=re.MULTILINE,
    ))
    test_contracts = manifest["contracts"]["consumes"]
    declared_ci_repositories = {
        dependency["contract"].split(".", 1)[0]
        for dependency in test_contracts
        if dependency.get("scope") == "CI test path"
    }

    assert ci_repositories == declared_ci_repositories
    assert all(dependency["required"] for dependency in test_contracts)
    assert all(
        ".github/workflows/ci.yml" in dependency["evidence_refs"]
        and all((root / ref).is_file() for ref in dependency["evidence_refs"])
        for dependency in test_contracts
    )


def test_native_observations_match_independent_vectors(tmp_path: Path) -> None:
    kernels = build_signal_corpora.build(tmp_path)
    backends = ("mncs-research-bytecode", "mncs-portable-wasm-mvp", "mncs-cranelift")
    results = ROOT / "target"
    for kernel, count in kernels.items():
        vector = json.loads((tmp_path / f"signal-{kernel}-corpus.json").read_text())
        expected = {case["id"]: case["expected"] for case in vector["cases"]}
        assert len(expected) == count > 0
        for backend in backends:
            path = results / "experiments" / kernel / backend / "result.json"
            report = json.loads(path.read_text(encoding="utf-8"))
            print(kernel, backend, report["status"], report.get("unresolved_reasons"))
            assert report["backend"]["name"] == backend
            assert report["status"] in ("PASS", "UNKNOWN")
            cases = report["cases"]
            assert len(cases) == count
            assert all(case["expectation_met"] is True for case in cases)
            actual = {case["case_id"]: case["returned"] for case in cases}
            assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)

    suites = sorted((ROOT / "tests" / "signal").glob("*_tests.mncs"))
    assert len(suites) >= 5
    for suite in suites:
        result = results / "suites" / (suite.stem + ".json")
        doc = json.loads(result.read_text(encoding="utf-8"))
        assert doc["classification"] == "passed"
        assert doc["summary"]["failed"] == 0
        assert doc["summary"]["passed"] == doc["summary"]["total"] > 0
