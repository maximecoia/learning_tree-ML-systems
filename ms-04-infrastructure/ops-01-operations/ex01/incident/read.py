"""Recount the figures of the post-mortem from restart.csv.

Usage: python3 read.py restart.csv
"""
import csv
import sys

with open(sys.argv[1], newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
ok = [int(row["succeeded"]) for row in rows]
failed = [int(row["failed"]) for row in rows]


def is_back(second: int) -> bool:
    """Ten seconds without a failure, and at least one success in them."""
    window = range(second, second + 10)
    return not any(failed[s] for s in window) and any(ok[s] for s in window)


down = next(s for s in range(len(rows)) if failed[s])
back = next(s for s in range(down + 1, len(rows) - 9) if is_back(s))
print(f"outage start: {down} s")
print(f"service restored: {back} s")
print(f"unavailability: {back - down} s")
print(f"failed requests: {sum(failed[down:back])}")
print(f"calm before: {down} s, after: {len(rows) - back} s, 30 needed", file=sys.stderr)
