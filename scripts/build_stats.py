#!/usr/bin/env python3
"""Summarize which Advent of Code days have solutions in this repo.

Writes aoc.json, which jlaurendi.github.io reads to draw its star calendar.
Only tracked files count (git ls-files), so local scratch files are ignored.
"""
import json
import re
import subprocess
from pathlib import PurePosixPath

LANGS = {".py": "python", ".rb": "ruby", ".rs": "rust"}
SKIP_STEMS = {"template", "main", "fetch_input"}
REPO = "jlaurendi/advent-of-code"


def days_in(year):
    # AoC went from 25 puzzles to 12 starting in 2025.
    return 12 if year >= 2025 else 25


def day_of(parts):
    """Day number from e.g. 2015/07/1.py or 2024/rust/src/bin/7.rs."""
    for part in parts[1:-1]:
        if part.isdigit():
            return int(part)
    m = re.fullmatch(r"(\d{1,2})", PurePosixPath(parts[-1]).stem)
    return int(m.group(1)) if m else None


def main():
    files = subprocess.run(
        ["git", "ls-files"], capture_output=True, text=True, check=True
    ).stdout.split()
    years = {}
    for f in files:
        p = PurePosixPath(f)
        if not re.fullmatch(r"\d{4}", p.parts[0]) or p.suffix not in LANGS:
            continue
        if p.stem in SKIP_STEMS:
            continue
        year, day = int(p.parts[0]), day_of(p.parts)
        if day is None or not 1 <= day <= days_in(year):
            continue
        entry = years.setdefault(year, {}).setdefault(
            day, {"day": day, "langs": set(), "path": str(p.parent)}
        )
        entry["langs"].add(LANGS[p.suffix])
        if p.parent.name == "bin":
            entry["path"] = str(p)  # Rust bins share one folder; link the file.

    out = {
        "repo": REPO,
        "branch": "main",
        "years": [
            {
                "year": y,
                "days": days_in(y),
                "solved": [
                    {**d, "langs": sorted(d["langs"])}
                    for _, d in sorted(years[y].items())
                ],
            }
            for y in sorted(years)
        ],
    }
    with open("aoc.json", "w") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")


if __name__ == "__main__":
    main()
