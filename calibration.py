"""Summarize binary probability calibration from a labeled CSV export."""
import argparse
import csv
import json
from fractions import Fraction
from decimal import Decimal, InvalidOperation


def summarize(stream, bins=10):
    if not 1 <= bins <= 100:
        raise ValueError("bins must be between 1 and 100")
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != ["probability", "outcome"]:
        raise ValueError("expected header probability,outcome")
    counts = [0] * bins
    positives = [0] * bins
    sums = [0.0] * bins
    squared_error = 0.0
    for row in reader:
        try:
            raw, label = (item.strip() for item in row)
            value = Decimal(raw)
            if not value.is_finite() or not 0 <= value <= 1 or label not in ("0", "1"):
                raise ValueError
            # Extremely small probabilities always belong to bin zero.
            bucket = 0 if value < Decimal("0.001") else min(int(Fraction(value) * bins), bins - 1)
        except (ValueError, InvalidOperation) as exc:
            raise ValueError(f"invalid probability or outcome at line {reader.line_num}") from exc
        p, y = float(value), int(label)
        counts[bucket] += 1
        positives[bucket] += y
        sums[bucket] += p
        squared_error += (p - y) ** 2
    total = sum(counts)
    if not total:
        raise ValueError("no observations")
    rows = []
    gap = 0.0
    for index, count in enumerate(counts):
        if count:
            rows.append(dict(bin=index, count=count, mean_probability=sums[index] / count,
                             event_rate=positives[index] / count))
            gap += abs(sums[index] - positives[index])
    return dict(observations=total, bins=bins, brier=squared_error / total,
                expected_calibration_error=gap / total, reliability=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("--bins", type=int, default=10)
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
            report = summarize(stream, args.bins)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"calibration: {exc}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
