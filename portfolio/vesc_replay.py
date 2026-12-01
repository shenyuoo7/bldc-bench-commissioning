"""Replay timestamped short UART COMM_GET_VALUES replies."""
import argparse
import binascii
import json
from pathlib import Path
import struct
import sys


VALUES_PREFIX = struct.Struct(">BhhiiiihihiiiiiiB")


def decode_frame(text):
    frame = bytes.fromhex(text)
    if len(frame) < 5 or frame[0] != 2 or frame[-1] != 3 or frame[1] != len(frame) - 5:
        raise ValueError("invalid short UART packet framing")
    payload = frame[2:-3]
    if binascii.crc_hqx(payload, 0) != int.from_bytes(frame[-3:-1], "big"):
        raise ValueError("CRC mismatch")
    if len(payload) < VALUES_PREFIX.size or payload[0] != 4:
        raise ValueError("expected a complete COMM_GET_VALUES reply prefix")
    fields = VALUES_PREFIX.unpack_from(payload)
    return {
        "motor_current_a": fields[3] / 100,
        "input_current_a": fields[4] / 100,
        "duty_cycle": fields[7] / 1000,
        "measured_erpm": fields[8],
        "input_voltage_v": fields[9] / 10,
        "fault_code": fields[16],
    }


def replay(records):
    if not isinstance(records, list) or not records:
        raise ValueError("expected a nonempty array of records")
    samples = []
    faults = []
    previous_ms = -1
    for index, record in enumerate(records, start=1):
        try:
            ms, target = record["ms"], record["target_erpm"]
            if type(ms) is not int or ms <= previous_ms or type(target) is not int:
                raise ValueError("expected increasing integer ms and integer target_erpm")
            sample = decode_frame(record["frame_hex"])
        except (ValueError, KeyError, TypeError) as error:
            raise ValueError(f"record {index}: {error}") from error
        sample.update(ms=ms, target_erpm=target,
                      tracking_error_erpm=abs(target - sample["measured_erpm"]))
        samples.append(sample)
        if sample["fault_code"]:
            faults.append({"ms": ms, "fault_code": sample["fault_code"]})
        previous_ms = ms
    return {"samples": samples, "faults": faults,
            "max_tracking_error_erpm": max(row["tracking_error_erpm"] for row in samples)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        report = replay(json.loads(args.trace.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(bool(report["faults"]))


if __name__ == "__main__":
    raise SystemExit(main())
