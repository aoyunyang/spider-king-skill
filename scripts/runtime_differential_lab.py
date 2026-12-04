#!/usr/bin/env python3
"""Synthetic offline proof controls, not a target observer or token generator."""

from __future__ import annotations

import argparse
import copy
from dataclasses import dataclass
from enum import Enum
import hashlib
import math


class Special(Enum):
    UNDEFINED = "undefined"


UNDEFINED = Special.UNDEFINED


def typed(value):
    """Lossless tags for this lab's primitive/list/dict fixture domain only."""
    if value is UNDEFINED:
        return ("undefined",)
    if value is None:
        return ("null",)
    if isinstance(value, bool):
        return ("boolean", value)
    if isinstance(value, (int, float)):
        if isinstance(value, float):
            if math.isnan(value):
                return ("number", "NaN")
            if math.isinf(value):
                return ("number", "+Infinity" if value > 0 else "-Infinity")
            if value == 0 and math.copysign(1, value) < 0:
                return ("number", "-0")
        return ("number", value)
    if isinstance(value, str):
        return ("string", value)
    if isinstance(value, (list, tuple)):
        return ("array", tuple(typed(item) for item in value))
    if isinstance(value, dict) and all(isinstance(key, str) for key in value):
        return ("object", tuple((key, typed(item)) for key, item in value.items()))
    raise ValueError("Unsupported fixture value; do not silently coerce")


@dataclass(frozen=True)
class Event:
    op: str
    args: tuple
    value: object
    origin: str = "challenge"
    realm: str = "main"

    def identity(self):
        return self.op, typed(self.args), self.origin, self.realm


class ReplayInvalid(ValueError):
    pass


class Replay:
    """Strict fixture comparator. Never instruments or executes target code."""

    def __init__(self, tape):
        self.tape = copy.deepcopy(tuple(tape))
        self.cursor = 0
        self.invalid = False
        self.first_mismatch = None
        self.calls_after_invalid = 0

    def fail(self, kind, actual=None, expected=None):
        if not self.invalid:
            self.invalid = True
            self.first_mismatch = dict(index=self.cursor, kind=kind,
                                       actual=actual, expected=expected)
        raise ReplayInvalid(kind)

    def read(self, op, args=(), *, origin="challenge", realm="main"):
        if self.invalid:
            self.calls_after_invalid += 1
            raise ReplayInvalid("already-invalid")
        expected = self.tape[self.cursor] if self.cursor < len(self.tape) else None
        try:
            actual = Event(op, args, None, origin, realm).identity()
            wanted = expected.identity() if expected else None
        except (ValueError, RecursionError):
            self.fail("unsupported-argument")
        if actual != wanted:
            self.fail("input-mismatch", actual, wanted)
        self.cursor += 1
        return copy.deepcopy(expected.value)

    def finish(self):
        if self.invalid:
            raise ReplayInvalid("already-invalid")
        if self.cursor != len(self.tape):
            self.fail("unconsumed-input")
        return True


class UnknownEvidence(ValueError):
    pass


def captured_data_value(descriptor):
    if not isinstance(descriptor, dict) or "value" not in descriptor:
        raise UnknownEvidence("Missing data descriptor; do not invoke a getter")
    return descriptor["value"]


def queue_literal(snapshot, register, width):
    """Decode a captured pre-consumption queue, never its live shift method."""
    if type(width) is not int or width not in (1, 2, 4):
        raise UnknownEvidence("Unsupported operand width")
    if len(snapshot) < width + 1 or snapshot[0] != register:
        raise UnknownEvidence("Missing or mismatched pre-consumption queue")
    data = snapshot[1:width + 1]
    if any(type(item) is not int or not 0 <= item <= 255 for item in data):
        raise UnknownEvidence("Non-byte operand")
    value = int.from_bytes(bytes(data), "big")
    return value if value < 0x80000000 else value - 0x100000000


def to_int32(value):
    """Model JS Number's binary64 rounding, then ToInt32; not BigInt coercion."""
    if value is UNDEFINED:
        return 0
    if type(value) not in (int, float):
        raise UnknownEvidence("Numeric fixture domain only")
    try:
        value = float(value)
    except OverflowError:
        return 0  # A Number outside binary64 range is infinite, then ToInt32 is 0.
    if not math.isfinite(value):
        return 0
    number = math.trunc(value) & 0xffffffff
    return number if number < 0x80000000 else number - 0x100000000


def integer_bytes(value, width):
    if type(width) is not int or not 0 <= width <= 8:
        raise UnknownEvidence("Unsupported fixture byte width")
    value = to_int32(value)
    return bytes((value >> ((index * 8) & 31)) & 255
                 for index in reversed(range(width)))


def type_field(value, prefix=b"lab:"):
    label = typed(value)[0].encode("ascii")
    return hashlib.sha256(prefix + label).digest()[:4]


def toy_output(field):
    """Deliberately simple feedback encoding; no target algorithm or key."""
    out = bytearray([13])
    for index, byte in enumerate(b"\x09" + field + b"demo"):
        out.append(byte ^ ((out[-1] * 33 + index) & 255))
    return out.hex()


def verify_toy_chain(value, captured_field, expected_output, *, prefix=b"lab:"):
    derived = type_field(value, prefix)
    checks = {
        "captured_path_equal": toy_output(captured_field) == expected_output,
        "upstream_field_equal": derived == captured_field,
        "upstream_output_equal": toy_output(derived) == expected_output,
    }
    return {**checks, "passed": all(checks.values())}


def self_test():
    checks = {}
    tape = [Event("random", (), 0.25), Event("clock", (), 10)]
    replay = Replay(tape)
    checks["same-input"] = (replay.read("random"), replay.read("clock")) == (0.25, 10) and replay.finish()
    broken = Replay(tape)
    for op in ("clock", "random"):
        try:
            broken.read(op)
        except ReplayInvalid:
            pass
    checks["sticky-failure"] = broken.invalid and broken.cursor == 0 and broken.calls_after_invalid == 1
    for name, kwargs in (("realm", {"realm": "child"}), ("origin", {"origin": "shim"})):
        try:
            Replay(tape).read("random", **kwargs)
        except ReplayInvalid:
            checks[name] = True
        else:
            checks[name] = False
    try:
        Replay(tape).finish()
    except ReplayInvalid:
        checks["unconsumed"] = True
    try:
        Replay([]).read("random")
    except ReplayInvalid:
        checks["extra-input"] = True
    before, after = type_field(UNDEFINED), type_field("")
    checks["type-not-content"] = before != after == type_field("other")
    checks["full-chain"] = verify_toy_chain("", after, toy_output(after))["passed"]
    corrupted = verify_toy_chain("", after, toy_output(after), prefix=b"changed:")
    checks["upstream-corruption"] = corrupted["captured_path_equal"] and not corrupted["passed"]
    try:
        captured_data_value({"get": "not invoked"})
    except UnknownEvidence:
        checks["unknown-descriptor"] = True
    checks["pre-consumption-queue"] = queue_literal([5, 67, 5, 0], 5, 1) == 67
    checks["numeric-boundaries"] = integer_bytes(float("nan"), 1) == b"\0" and to_int32(4294967295) == -1
    origin, start, end = 1000.2, 110.5, 122.9
    checks["rounding-order"] = math.floor(origin + end) - math.floor(origin + start) == 13 and math.floor(end - start) == 12
    if len(checks) != 13 or not all(checks.values()):
        raise AssertionError(checks)
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("Use --self-test; this lab accepts no target artifacts")
    checks = self_test()
    print(f"runtime_differential_lab_self_test=PASS checks={len(checks)} synthetic_only=true network_requests=0")


if __name__ == "__main__":
    main()
