"""LSL-to-Serial Bridge for Closed-Loop Biofeedback & Neurofeedback Actuation.

Continuously reads a normalized [0.0, 1.0] control stream from LSL (e.g.,
`NeurofeedbackControl` or `BiofeedbackControl`) and forwards mapped commands
to an Arduino over USB Serial at a rate-limited pace so the serial buffer never
overflows.

Examples:
    python lsl_to_serial.py --port COM5
    python lsl_to_serial.py --port COM5 --stream BiofeedbackControl --mode servo
    python lsl_to_serial.py --port /dev/cu.usbserial-1410 --mode stepper --rate 10

Requirements:
    pip install pylsl pyserial
"""

from __future__ import annotations

import argparse
import time
import serial
import serial.tools.list_ports
from pylsl import StreamInlet, resolve_byprop


def find_arduino_port() -> str:
    """Auto-detect an Arduino / CH340 / FTDI serial port."""
    candidates = []
    for p in serial.tools.list_ports.comports():
        desc = (p.description or "").lower()
        hwid = (p.hwid or "").upper()
        if "bluetooth" in desc:
            continue
        score = 0
        if "1A86" in hwid or "2341" in hwid or "2A03" in hwid:
            score += 10
        if any(k in desc for k in ("arduino", "ch340", "usb serial", "usb-serial")):
            score += 5
        candidates.append((score, p.device, p.description))
    candidates.sort(reverse=True)
    if not candidates:
        raise RuntimeError("No serial ports found. Plug in your Arduino and close Serial Monitor.")
    return candidates[0][1]


def map_control_value(val: float, mode: str) -> str:
    """Map normalized [0.0, 1.0] control signal to an Arduino serial command."""
    clamped = max(0.0, min(1.0, float(val)))
    if mode == "servo":
        angle = int(round(clamped * 180.0))
        return f"{angle}\n"
    if mode == "stepper":
        angle = round(clamped * 360.0, 1)
        return f"GOTO:{angle}\n"
    return f"{clamped:.3f}\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Bridge LSL control output to Arduino Serial.")
    parser.add_argument("--port", default="", help="Serial port (auto-detected if omitted).")
    parser.add_argument("--baud", type=int, default=115200, help="Baud rate (default: 115200).")
    parser.add_argument("--stream", default="NeurofeedbackControl", help="LSL stream name.")
    parser.add_argument("--mode", choices=["float", "servo", "stepper"], default="servo",
                        help="Output format: 'servo' (0-180), 'stepper' (GOTO:<deg>), or 'float' (0.000-1.000).")
    parser.add_argument("--rate", type=float, default=15.0, help="Max serial send rate in Hz (default: 15).")
    args = parser.parse_args()

    port = args.port or find_arduino_port()
    print(f"Resolving LSL stream '{args.stream}'...")
    streams = resolve_byprop("name", args.stream, timeout=10.0)
    if not streams:
        raise RuntimeError(f"Could not find LSL stream '{args.stream}'. Start the studio first.")

    inlet = StreamInlet(streams[0])
    print(f"Connected to LSL stream '{args.stream}'. Opening {port} @ {args.baud} baud...")

    min_period = 1.0 / max(1.0, args.rate)
    last_send = 0.0
    with serial.Serial(port, args.baud, timeout=0.1) as ser:
        time.sleep(2.0)  # Allow Arduino Uno bootloader reset
        print("Streaming control commands (Ctrl+C to stop)...")
        while True:
            sample, _ = inlet.pull_sample(timeout=0.5)
            if sample is None:
                continue
            now = time.monotonic()
            if (now - last_send) < min_period:
                continue
            cmd = map_control_value(sample[0], args.mode)
            ser.write(cmd.encode("utf-8"))
            last_send = now
            print(f"\rControl={sample[0]:.3f} -> {cmd.strip()}   ", end="", flush=True)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nStopped.")
        raise SystemExit(0)
