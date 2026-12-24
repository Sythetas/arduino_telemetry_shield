import csv
from datetime import datetime
from pathlib import Path
import sys

import matplotlib.pyplot as plt

PLOTS_DIR = Path("plots")


def load_csv(path):
    times, ldrs, temps, hums, leds = [], [], [], [], []
    with Path(path).open("r", newline="") as f:
        for row in csv.DictReader(f):
            if row["temp_c"] == "ERR" or row["humidity"] == "ERR":
                continue
            times.append(datetime.strptime(row["timestamp"], "%Y/%m/%d %H:%M:%S"))
            ldrs.append(int(row["ldr"]))
            temps.append(float(row["temp_c"]))
            hums.append(float(row["humidity"]))
            leds.append(int(row["led"]))
    return times, ldrs, temps, hums, leds


def main():
    if len(sys.argv) < 2:
        csv_files = sorted(Path("data").glob("telemetry_*.csv"), reverse=True)
        if not csv_files:
            print("No CSV files found in data/. Run logger.py first.")
            return
        csv_path = csv_files[0]
    else:
        csv_path = Path(sys.argv[1])

    times, ldrs, temps, hums, leds = load_csv(csv_path)
    if not times:
        print("No valid rows to plot.")
        return

    PLOTS_DIR.mkdir(exist_ok=True)
    out_path = PLOTS_DIR / f"{csv_path.stem}.png"

    fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)

    axes[0].plot(times, ldrs, color="goldenrod", label="LDR Raw (0 to 1023)")
    axes[0].fill_between(
        times,
        0,
        max(ldrs) * 1.1 if max(ldrs) > 0 else 1023,
        where=[led == 1 for led in leds],
        color="crimson",
        alpha=0.15,
        label="LED ON",
    )
    axes[0].set_ylabel("Light (ADC)")
    axes[0].legend(loc="upper right")
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(times, temps, color="tomato")
    axes[1].set_ylabel("Temp (C)")
    axes[1].grid(True, alpha=0.3)

    axes[2].plot(times, hums, color="steelblue")
    axes[2].set_ylabel("Humidity (%)")
    axes[2].set_xlabel("Time")
    axes[2].grid(True, alpha=0.3)

    fig.suptitle("Arduino Telemetry Shield Readings")
    fig.autofmt_xdate()
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    print(f"Saved chart to {out_path}")


if __name__ == "__main__":
    main()
