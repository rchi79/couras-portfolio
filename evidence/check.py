"""Summarize archived test counts and recalculate the examples from local CSVs."""

import csv
from decimal import Decimal, ROUND_CEILING
from math import ceil
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent


def rows(filename, build):
    with (HERE / filename).open(encoding="utf-8", newline="") as stream:
        return [row for row in csv.DictReader(stream) if row["build"] == build]


def quote(price, freight):
    """Return contribution and the lowest whole-cent price covering listed costs."""
    units = 950
    cost = Decimal(1000 + freight + 100 + 190)
    contribution = units * Decimal(price) - cost
    minimum = (cost / units).quantize(Decimal("0.01"), rounding=ROUND_CEILING)
    return contribution, minimum


def measures(build):
    samples = rows("requests.csv", build)
    hits = sum({"1", "2"} <= set(r["history_turns"].split()) for r in samples)
    window = rows("history.csv", build)
    first_miss = min(
        int(row["unrelated_turns"]) for row in window
        if row["correction_included"] == "0"
    )
    desktop = sorted(float(r["visible_ms"]) for r in rows("desktop.csv", build))
    processing = [float(r["processing_ms"]) for r in rows("processing.csv", build)]
    print(f"{build.title()}  |  both messages in {hits}/{len(samples)} requests")
    print(f"  First missing correction after {first_miss} unrelated turns")
    print(f"  Desktop ({len(desktop)} turns)    median {median(desktop):.1f} ms"
          f"    p95 {desktop[ceil(0.95 * len(desktop)) - 1]:.1f} ms")
    print(f"  Queue bypassed ({len(processing)} samples)    median {median(processing):.2f} ms")


if __name__ == "__main__":
    with (HERE / "test-results.csv").open(encoding="utf-8", newline="") as stream:
        results = list(csv.DictReader(stream))
    print("Archived test counts (private application tests are not run here)")
    for layer in ("API", "Web"):
        selected = [row for row in results if row["layer"] == layer]
        for kind in ("passed", "failed", "skipped"):
            print(f"  {layer} {kind}  {sum(int(row[kind]) for row in selected)}")
    for name, price, freight in [("Initial", "3.00", 200), ("Revised", "1.20", 400)]:
        amount, minimum = quote(price, freight)
        print(f"{name}  |  contribution {amount:+,.2f} USD    minimum {minimum:.2f} USD")
    for version in ("original", "patch"):
        measures(version)
