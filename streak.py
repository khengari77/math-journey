#!/usr/bin/env python3
"""Recompute the study streak from STUDY_LOG.md's dated headers.

Run this after adding a new STUDY_LOG.md entry, then paste the printed
numbers into the "Study Streak" section of README.md by hand — no
auto-write, so a bad regex match can't silently corrupt the README.
"""
import re
from datetime import date, timedelta
from pathlib import Path

LOG = Path(__file__).parent / "STUDY_LOG.md"


def study_days() -> list[date]:
    text = LOG.read_text()
    found = re.findall(r"^### (\d{4}-\d{2}-\d{2})", text, re.MULTILINE)
    return sorted({date.fromisoformat(d) for d in found})


def longest_run(days: list[date]) -> tuple[int, date, date]:
    best_len, best_start, best_end = 1, days[0], days[0]
    run_len, run_start = 1, days[0]
    for prev, curr in zip(days, days[1:]):
        if curr - prev == timedelta(days=1):
            run_len += 1
        else:
            run_len, run_start = 1, curr
        if run_len > best_len:
            best_len, best_start, best_end = run_len, run_start, curr
    return best_len, best_start, best_end


def current_run(days: list[date]) -> int:
    today = date.today()
    if (today - days[-1]).days > 1:
        return 0  # streak already broken as of today
    run_len = 1
    for prev, curr in zip(reversed(days), list(reversed(days))[1:]):
        if prev - curr == timedelta(days=1):
            run_len += 1
        else:
            break
    return run_len


def main() -> None:
    days = study_days()
    if not days:
        print("No dated entries found in STUDY_LOG.md yet.")
        return

    longest_len, longest_start, longest_end = longest_run(days)
    current_len = current_run(days)

    print(f"Total study days logged: {len(days)}")
    print(f"Last studied: {days[-1].isoformat()}")
    if current_len:
        print(f"Current streak: {current_len} day(s), through {days[-1].isoformat()}")
    else:
        gap = (date.today() - days[-1]).days
        print(f"Current streak: 0 (broken --- {gap} day(s) since last entry, {days[-1].isoformat()})")
    print(
        f"Longest streak: {longest_len} day(s) "
        f"({longest_start.isoformat()} to {longest_end.isoformat()})"
    )


if __name__ == "__main__":
    main()
