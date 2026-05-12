from __future__ import annotations

import argparse
import csv
import random
import sys

from .schema import INPUT_FIELDS


SEGMENTS = ["alpha", "beta", "gamma"]


def make_synthetic_rows(count: int, seed: int = 7) -> list[dict[str, object]]:
    rng = random.Random(seed)
    rows: list[dict[str, object]] = []
    for index in range(1, count + 1):
        planned_value = round(rng.uniform(20.0, 200.0), 2)
        drift = rng.uniform(-0.32, 0.32)
        if index % 11 == 0:
            drift = rng.uniform(0.45, 0.7)
        observed_value = round(max(0.0, planned_value * (1.0 + drift)), 2)
        rows.append(
            {
                "batch": f"batch-{(index - 1) // 10 + 1}",
                "item": f"item-{index}",
                "segment": rng.choice(SEGMENTS),
                "planned_value": planned_value,
                "observed_value": observed_value,
            }
        )
    return rows


def write_csv(rows: list[dict[str, object]]) -> None:
    writer = csv.DictWriter(sys.stdout, fieldnames=INPUT_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate synthetic neutral demo CSV rows.")
    parser.add_argument("--rows", type=int, default=25)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    write_csv(make_synthetic_rows(args.rows, args.seed))


if __name__ == "__main__":
    main()

