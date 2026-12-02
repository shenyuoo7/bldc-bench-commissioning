import binascii
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest


def record(ms, target, rpm, fault):
    payload = struct.pack(">Bhhiiiihihiiiiiib", 4, 215, 236, 175, -50,
                          0, 0, 550, rpm, 245, 0, 0, 0, 0, 0, 0, fault)
    frame = bytes((2, len(payload))) + payload + struct.pack(">HB", binascii.crc_hqx(payload, 0), 3)
    return {"ms": ms, "target_erpm": target, "frame_hex": frame.hex()}


class VescReplayTests(unittest.TestCase):
    def replay(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "trace.json"
            source.write_text(json.dumps(rows))
            return subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("vesc_replay.py")),
                                   str(source)], capture_output=True, text=True)

    def test_report_uses_signed_units_and_fault_byte(self):
        result = self.replay([record(0, -1000, -980, 0), record(100, 0, -300, 3)])
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["samples"][0]["input_current_a"], -0.5)
        self.assertEqual(report["samples"][0]["tracking_error_erpm"], 20)
        self.assertEqual(report["faults"], [{"ms": 100, "fault_code": 3}])

    def test_crc_error_is_rejected(self):
        invalid = record(0, 0, 0, 0)
        invalid["frame_hex"] = invalid["frame_hex"][:-6] + "000003"
        result = self.replay([invalid])
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("CRC", result.stderr)


if __name__ == "__main__":
    unittest.main()
