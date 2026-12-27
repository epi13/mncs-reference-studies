"""Shared helpers for mncs-numerics corpora generation.

Stdlib only. All floating-point oracle values are exact IEEE-754 binary64
bit patterns produced by Python floats (which are binary64 on every
platform this harness runs on).
"""

import json
import struct


def fbits(x):
    """Bit pattern of a Python float as an unsigned 64-bit int."""
    return struct.unpack("<Q", struct.pack("<d", x))[0]


def from_bits(b):
    return struct.unpack("<d", struct.pack("<Q", b))[0]


def fj(x):
    """Corpus value for an f64."""
    return {"float": {"bits": fbits(x), "type": {"bits": 64}}}


def ij(value, bits=64, signed=True):
    """Corpus value for an integer."""
    return {"integer": {"value": value, "type": {"bits": bits, "signed": signed}}}


def seq(values):
    """Corpus value for a sequence."""
    return {"sequence": {"values": values}}


def finite(module, type_name, variant, discriminant, payload=()):
    """Corpus value for a finite/enum value with optional payload."""
    return {
        "finite": {
            "type_identity": "mncs:0.2:finite-type:%s::%s" % (module, type_name),
            "variant_identity": "mncs:0.2:finite-variant:%s::%s::%s"
            % (module, type_name, variant),
            "discriminant": discriminant,
            "payload": [[name, value] for name, value in payload],
        }
    }


def boolean(value):
    """Corpus value for a bool."""
    return {"boolean": {"value": bool(value)}}


def record(module, type_name, field_types, values):
    """Corpus value for a record.

    field_types: [(name, semantic_type)] in any order, e.g.
    [("n", "i64"), ("r0", "f64")]. values: {name: encoded_value}.
    The type_identity carries the canonical sorted field digest, which
    the backend comparison requires to match exactly.
    """
    import urllib.parse

    joined = "".join("%s:%s;" % (n, t) for n, t in sorted(field_types))
    digest = urllib.parse.quote(joined, safe="")
    return {
        "record": {
            "type_identity": "mncs:0.2:record-type:%s::%s::%s"
            % (module, type_name, digest),
            "name": type_name,
            "fields": [[name, values[name]] for name, _ in sorted(field_types)],
        }
    }


def targs(*nats):
    """type_arguments for a generic instantiation, e.g. targs(4)."""
    return [{"kind": "nat", "value": n} for n in nats]


def case(case_id, module, function, args, expected=None,
         expected_status="returned", step_budget=4096, type_args=None):
    """One corpus case. Trap cases pass expected=None."""
    c = {
        "id": case_id,
        "request": {
            "schema_version": "0.1",
            "target": {"module": module, "function": function},
            "arguments": args,
            "step_budget": step_budget,
        },
        "expected_status": expected_status,
    }
    if type_args is not None:
        c["request"]["type_arguments"] = type_args
    if expected is not None:
        c["expected"] = expected
    return c


def write_corpus(path, name, cases):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(
            {"schema_version": "0.2", "name": name, "cases": cases},
            handle,
            indent=1,
        )
        handle.write("\n")
