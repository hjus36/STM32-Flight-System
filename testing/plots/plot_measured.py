"""Recreate the two measured telemetry figures from the public CSV projections."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

TESTING = Path(__file__).resolve().parents[1]
COLOR = ("#136C77", "#B44D27", "#63539C", "#4D6479")


def read_capture(name):
    with (TESTING / "sensor-data" / name).open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    return {key: np.asarray([float(row[key] or "nan") for row in rows]) for key in rows[0]}


def panels(title):
    figure, axes = plt.subplots(2, 1, figsize=(9, 4.7), sharex=True, layout="constrained")
    figure.suptitle(title, x=0.08, ha="left", fontsize=15, fontweight="bold")
    for ax in axes:
        ax.grid(axis="y", color="#D6DCE1", linewidth=0.6)
        ax.spines[["top", "right"]].set_visible(False)
        ax.margins(x=0)
    axes[1].set_xlabel("Elapsed from start of CSV (s)")
    return figure, axes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=TESTING.parent / ".local" / "measured-plots")
    dest = parser.parse_args().out
    dest.mkdir(parents=True, exist_ok=True)
    r6 = read_capture("r6-manual.csv")
    time = r6["elapsed_s"]
    figure, axes = panels("R6  |  Barometric telemetry in manual mode")
    for ax, key, label, color in zip(axes, ("relative_alt_m", "vertical_speed_mps"),
                                     ("Relative height (m)", "Vertical speed (m/s)"), COLOR):
        ax.plot(time, np.where(r6["alt_available"] == 1, r6[key], np.nan), color=color, lw=0.95)
        ax.set_ylabel(label)
    figure.savefig(dest / "r6-altitude.png", dpi=150)
    plt.close(figure)

    r16 = read_capture("r16-manual.csv")
    selected = (r16["elapsed_s"] >= 250) & (r16["elapsed_s"] <= 310)
    time = r16["elapsed_s"][selected]
    figure, axes = panels("R16  |  Measured attitude and motor commands")
    for index, key in enumerate(("roll_deg", "pitch_deg")):
        axes[0].plot(time, r16[key][selected], label=key.split("_")[0].title(),
                     color=COLOR[index], lw=1.05)
    for index in range(4):
        motor = f"M{index + 1}"
        axes[1].plot(time, r16[motor.lower() + "_ccr"][selected], label=motor,
                     color=COLOR[index], lw=0.95)
    axes[0].set_ylabel("Attitude (deg)")
    axes[1].set_ylabel("Timer command (ticks)")
    for ax in axes:
        ax.legend(loc="upper left", ncol=4, framealpha=0.9)
    figure.savefig(dest / "r16-attitude-commands.png", dpi=150)
    plt.close(figure)


if __name__ == "__main__":
    main()
