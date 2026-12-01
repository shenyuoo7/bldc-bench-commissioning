# VESC motor telemetry replay

This host tool decodes short UART frames carrying a `COMM_GET_VALUES` reply. It reads packet length, payload CRC-16 and end marker before using the firmware's big-endian signed telemetry prefix. It reports electrical RPM, absolute tracking error against a supplied target, duty cycle, input voltage, motor/input current and nonzero fault codes.

Each JSON record is one timestamped complete frame in hex and a target from the test trace. The bundled trace is synthetic and finishes with fault code 3. It demonstrates a signed current and a nonzero fault result. CRC corruption is exercised by the regression tests. Only short frames and the full values reply are accepted.

The upstream boundary is [comm/packet.c](../comm/packet.c), [comm/commands.c](../comm/commands.c) and [datatypes.h](../datatypes.h). This replay sends no commands and has no motor or firmware deployment dependency.

## Replay

```text
python -B portfolio/vesc_replay.py portfolio/demo.json
```

## Regression checks

```text
python -B -m unittest discover -s portfolio -v
```

Requires Python 3.10 or newer and its standard library. Run from the repository root. Exit codes are 0 for accepted evidence, 1 for a reported issue, and 2 for invalid or incomplete input.
