#!/usr/bin/env python3
"""Download an Advent of Code input and scaffold a solution file.

Usage: python3 fetch_input.py            (asks which day)
       python3 fetch_input.py DAY [YEAR]
Uses AOC_SESSION_COOKIE if set, then the cookie saved in ~/.config/aoc/session,
otherwise asks for it once and saves it there (outside the repo, mode 600).
"""
import getpass
import os
import shutil
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
COOKIE_FILE = Path.home() / ".config" / "aoc" / "session"


def get_session_cookie() -> str:
    cookie = os.environ.get("AOC_SESSION_COOKIE")
    if cookie:
        return cookie.strip()
    if COOKIE_FILE.exists():
        cookie = COOKIE_FILE.read_text().strip()
        if cookie:
            return cookie
    cookie = getpass.getpass("AOC session cookie (input hidden): ").strip()
    if not cookie:
        raise SystemExit("No session cookie given.")
    COOKIE_FILE.parent.mkdir(parents=True, exist_ok=True)
    COOKIE_FILE.touch(mode=0o600)
    COOKIE_FILE.chmod(0o600)
    COOKIE_FILE.write_text(cookie + "\n")
    print(f"Saved cookie to {COOKIE_FILE}")
    return cookie


def fetch_input(year: int, day: int, session_cookie: str) -> str:
    if not 2000 < year < 9999:
        raise ValueError("Year must be a 4-digit integer greater than 2000")
    if not 1 <= day <= 25:
        raise ValueError("Day must be an integer between 1 and 25")

    req = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={
            "Cookie": f"session={session_cookie}",
            "User-Agent": "github.com/jlaurendi/advent-of-code fetch_input.py",
        },
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.read().decode().strip()
    except urllib.error.HTTPError as e:
        if e.code in (400, 401) and COOKIE_FILE.exists() and not os.environ.get("AOC_SESSION_COOKIE"):
            COOKIE_FILE.unlink()
            raise SystemExit(
                f"Failed to fetch input: {e.code} {e.reason}. The saved cookie looks expired; "
                "removed it, so run again to enter a new one."
            )
        raise SystemExit(f"Failed to fetch input: {e.code} {e.reason}")


def ask_day(year: int) -> int:
    today = date.today()
    default = today.day if (today.year == year and today.month == 12 and today.day <= 25) else None
    prompt = f"Which day? [{default}] " if default else "Which day? "
    while True:
        answer = input(prompt).strip()
        if not answer and default:
            return default
        if answer.isdigit() and 1 <= int(answer) <= 25:
            return int(answer)
        print("Please enter a number from 1 to 25.")


def main() -> None:
    year = int(sys.argv[2]) if len(sys.argv) > 2 else int(HERE.name)
    day = int(sys.argv[1]) if len(sys.argv) > 1 else ask_day(year)

    session_cookie = get_session_cookie()

    day_dir = HERE / f"{day:02d}"
    input_file = day_dir / "input.txt"
    if input_file.exists():
        if input(f"{day_dir.name}/input.txt already exists. Re-download? [y/N] ").strip().lower() != "y":
            raise SystemExit("Left it as is.")

    day_dir.mkdir(exist_ok=True)
    input_file.write_text(fetch_input(year, day, session_cookie))

    solution = day_dir / "solution.py"
    if not solution.exists():
        shutil.copy(HERE / "template.py", solution)

    print(f"Wrote {day_dir.name}/input.txt")
    print(f"Run it with: python3 {day_dir.name}/solution.py")


if __name__ == "__main__":
    main()
