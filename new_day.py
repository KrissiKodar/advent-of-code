# Create the folder for a new Advent of Code day.
#
#   uv run new_day.py              # today's date (in December)
#   uv run new_day.py 5            # day 5 of the current year
#   uv run new_day.py 5 2024       # day 5 of 2024
#
# If an AoC session cookie is available (env var AOC_SESSION, or a file named
# .aoc_session in the repo root), your puzzle input is downloaded too.

import os
import sys
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent

TEMPLATE = '''# Advent of Code {year} - Day {day}
# https://adventofcode.com/{year}/day/{day}

from aoc import ints, lines, run


def parse(raw: str):
    return lines(raw)


def part1(data):
    return None


def part2(data):
    return None


if __name__ == "__main__":
    run(__file__, parse, part1, part2)
'''


def session_cookie() -> str | None:
    if token := os.environ.get("AOC_SESSION"):
        return token.strip()
    file = ROOT / ".aoc_session"
    return file.read_text().strip() if file.exists() else None


def download_input(year: int, day: int, dest: Path) -> None:
    token = session_cookie()
    if not token:
        print("No AOC_SESSION / .aoc_session found - paste your input into", dest)
        return
    req = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={
            "Cookie": f"session={token}",
            "User-Agent": os.environ.get("AOC_USER_AGENT", "personal aoc input fetcher (python urllib)"),
        },
    )
    try:
        with urllib.request.urlopen(req) as resp:
            dest.write_text(resp.read().decode())
        print("Downloaded input to", dest)
    except Exception as exc:  # puzzle not unlocked yet, bad cookie, etc.
        print(f"Could not download input ({exc}) - paste it into {dest}")


def main() -> None:
    today = date.today()
    day = int(sys.argv[1]) if len(sys.argv) > 1 else today.day
    year = int(sys.argv[2]) if len(sys.argv) > 2 else today.year

    day_dir = ROOT / str(year) / f"day{day:02d}"
    day_dir.mkdir(parents=True, exist_ok=True)

    solution = day_dir / "solution.py"
    if solution.exists():
        print(f"{solution} already exists, leaving it alone")
    else:
        solution.write_text(TEMPLATE.format(year=year, day=day))
        print("Created", solution)

    (day_dir / "example.txt").touch()

    input_file = day_dir / "input.txt"
    if not input_file.exists() or input_file.stat().st_size == 0:
        input_file.touch()
        download_input(year, day, input_file)


if __name__ == "__main__":
    main()
