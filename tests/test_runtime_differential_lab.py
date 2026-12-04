from __future__ import annotations

from collections import deque
import json
import shutil
import subprocess
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import runtime_differential_lab as lab


class RuntimeDifferentialTests(unittest.TestCase):
    def test_self_controls(self):
        self.assertTrue(all(lab.self_test().values()))

    def test_caught_mismatch_never_recovers_or_advances(self):
        replay = lab.Replay([lab.Event("random", (), 0.2)])
        with self.assertRaises(lab.ReplayInvalid):
            replay.read("clock")
        first = replay.first_mismatch.copy()
        with self.assertRaises(lab.ReplayInvalid):
            replay.read("random")
        with self.assertRaises(lab.ReplayInvalid):
            replay.finish()
        self.assertEqual(replay.cursor, 0)
        self.assertEqual(replay.calls_after_invalid, 1)
        self.assertEqual(replay.first_mismatch, first)

    def test_tail_and_extra_calls_are_failures(self):
        replay = lab.Replay([lab.Event("random", (), 0.2)])
        with self.assertRaisesRegex(lab.ReplayInvalid, "unconsumed"):
            replay.finish()
        with self.assertRaises(lab.ReplayInvalid):
            lab.Replay([]).read("random")

    def test_arguments_realm_and_origin_each_bind_replay(self):
        for changes in ({"args": (2,)}, {"realm": "child"}, {"origin": "shim"}):
            replay = lab.Replay([lab.Event("random", (1,), 0.2)])
            call = dict(args=(1,), realm="main", origin="challenge") | changes
            with self.subTest(changes=changes), self.assertRaises(lab.ReplayInvalid):
                replay.read("random", **call)

    def test_typed_snapshot_preserves_special_values(self):
        values = [lab.UNDEFINED, None, float("nan"), float("inf"), -float("inf"), -0.0, 0, False, ""]
        self.assertEqual(len({lab.typed(value) for value in values}), len(values))
        self.assertNotEqual(lab.typed({}), lab.typed({"x": lab.UNDEFINED}))

    def test_unsupported_argument_cannot_recover_validity(self):
        cyclic = []
        cyclic.append(cyclic)
        for unsupported in (object(), cyclic):
            replay = lab.Replay([lab.Event("random", (), 0.2)])
            with self.subTest(kind=type(unsupported).__name__):
                with self.assertRaises(lab.ReplayInvalid):
                    replay.read("random", args=(unsupported,))
                self.assertTrue(replay.invalid)
                self.assertEqual(replay.cursor, 0)
                with self.assertRaises(lab.ReplayInvalid):
                    replay.read("random")
                with self.assertRaises(lab.ReplayInvalid):
                    replay.finish()

    def test_valid_input_tape_does_not_imply_output_parity(self):
        outputs = []
        for hidden in (lab.UNDEFINED, ""):
            replay = lab.Replay([lab.Event("random", (), 0.2)])
            self.assertEqual(replay.read("random"), 0.2)
            outputs.append(lab.toy_output(lab.type_field(hidden)))
            self.assertTrue(replay.finish())
        self.assertNotEqual(*outputs)

    def test_descriptor_absence_is_unknown_and_does_not_call_getter(self):
        def poisonous_getter():
            raise AssertionError("Getter was executed")
        for snapshot in (None, {}, {"get": poisonous_getter}):
            with self.assertRaises(lab.UnknownEvidence):
                lab.captured_data_value(snapshot)
        self.assertIs(lab.captured_data_value({"value": lab.UNDEFINED}), lab.UNDEFINED)

    def test_queue_requires_pre_consumption_register_and_actual_width(self):
        queue = deque([5, 67, 5, 0])
        captured = tuple(queue)
        queue.popleft()
        queue.popleft()
        self.assertEqual(lab.queue_literal(captured, 5, 1), 67)
        self.assertNotEqual(lab.queue_literal(tuple(queue), 5, 1), 67)
        for bad, width in (([6, 67], 1), ([5], 1), ([5, 256], 1), (captured, 3),
                           (captured, True), (captured, 1.0)):
            with self.assertRaises(lab.UnknownEvidence):
                lab.queue_literal(bad, 5, width)

    def test_field_splice_and_upstream_corruption_are_distinct(self):
        before, after = lab.type_field(lab.UNDEFINED), lab.type_field("")
        self.assertNotEqual(lab.toy_output(before), lab.toy_output(after))
        self.assertEqual(after, lab.type_field("different-content"))
        expected = lab.toy_output(after)
        self.assertTrue(lab.verify_toy_chain("", after, expected)["passed"])
        bad = lab.verify_toy_chain("", after, expected, prefix=b"tampered:")
        self.assertTrue(bad["captured_path_equal"])
        self.assertFalse(bad["upstream_field_equal"])
        self.assertFalse(bad["upstream_output_equal"])
        self.assertFalse(lab.verify_toy_chain("", after, "wrong")["passed"])

    def test_numeric_fixture_vectors_and_unsupported_inputs(self):
        for value, expected in ((-1.9, -1), (4294967297, 1), (2**53 + 1, 0),
                                (10**400, 0), (float("nan"), 0), (float("inf"), 0)):
            self.assertEqual(lab.to_int32(value), expected)
        self.assertEqual(lab.integer_bytes(4395630592, 4), bytes([6, 0, 0, 0]))
        self.assertEqual(lab.integer_bytes(-1, 4), b"\xff" * 4)
        with self.assertRaises(lab.UnknownEvidence):
            lab.to_int32("unobserved numeric coercion")

    @unittest.skipUnless(shutil.which("node"), "Installed Node required for independent JS numeric oracle")
    def test_numeric_results_match_independent_js_engine(self):
        source = """
        const a=[-1.9,4294967295,4294967297,4395630592,NaN,Infinity,undefined,9007199254740993,1e400];
        const bytes=(x,n)=>Array.from({length:n},(_,i)=>(x>>((n-1-i)*8))&255);
        process.stdout.write(JSON.stringify({ints:a.map(x=>x|0),
          words:a.map(x=>bytes(x,4)),wide:bytes(0x12345678,8),
          time:[Math.floor(1000.2+122.9)-Math.floor(1000.2+110.5),Math.floor(122.9-110.5)]}));
        """
        result = subprocess.run([shutil.which("node"), "-e", source], capture_output=True,
                                text=True, timeout=10, check=True)
        data = json.loads(result.stdout)
        values = [-1.9, 4294967295, 4294967297, 4395630592, float("nan"), float("inf"),
                  lab.UNDEFINED, 2**53 + 1, 10**400]
        self.assertEqual(data["ints"], [lab.to_int32(value) for value in values])
        self.assertEqual(data["words"], [list(lab.integer_bytes(value, 4)) for value in values])
        self.assertEqual(data["wide"], list(lab.integer_bytes(0x12345678, 8)))
        self.assertEqual(data["time"], [13, 12])


if __name__ == "__main__":
    unittest.main()
