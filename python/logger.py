import csv
from datetime import datetime
from pathlib import Path
import time

import serial
from serial.tools import list_ports

BAUD_RATE = 9600
DATA_DIR = Path("data")


def find_arduino_port():
    for port in list_ports.comports():
        desc = (port.description or "").lower()
        dev = (port.device or "").lower()
        if "arduino" in desc or "usbmodem" in dev or "usbserial" in dev:
            return port.device
    return None


def main():
    port = find_arduino_port()
    if not port:
        print("No Arduino port found. Close PlatformIO Serial Monitor and plug in the Uno.")
        return

    DATA_DIR.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    csv_path = DATA_DIR / f"telemetry_{stamp}.csv"

    print(f"Connecting to {port} at {BAUD_RATE} baud...")
    with serial.Serial(port, BAUD_RATE, timeout=2) as ser:
        time.sleep(2)  # wait for the board to reset
        ser.reset_input_buffer()

        with csv_path.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "time_ms", "ldr", "temp_c", "humidity", "led"])
            print(f"Logging to {csv_path}. Press Ctrl+C to stop.")

            try:
                while True:
                    raw = ser.readline().decode("utf8", errors="ignore").strip()
                    if not raw or raw.startswith("time_ms"):
                        continue

                    parts = raw.split(",")
                    if len(parts) != 5:
                        continue

                    now_str = datetime.now().strftime("%Y/%m/%d %H:%M:%S")
                    writer.writerow([now_str] + parts)
                    f.flush()
                    print(
                        f"{now_str} | LDR: {parts[1]} | Temp: {parts[2]} C "
                        f"| Hum: {parts[3]}% | LED: {parts[4]}"
                    )
            except KeyboardInterrupt:
                print(f"\nStopped. Saved log to {csv_path}")


if __name__ == "__main__":
    main()
