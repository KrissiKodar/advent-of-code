# Small, generic helpers used across days.

import re
import sys
import time
from collections.abc import Callable
from pathlib import Path


# Split text into lines, dropping a trailing newline.
def lines(text: str) -> list[str]:
    return text.strip("\n").splitlines()


# Extract every (possibly negative) integer from a string.
def ints(text: str) -> list[int]:
    return [int(x) for x in re.findall(r"-?\d+", text)]


# Load an input file next to the solution, then run and time both parts.
# Usage from a solution:  python solution.py [input.txt | example.txt | path]
def run(
    solution_file: str,
    parse: Callable[[str], object],
    part1: Callable[[object], object],
    part2: Callable[[object], object],
) -> None:
    day_dir = Path(solution_file).parent
    name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    path = Path(name) if Path(name).is_absolute() else day_dir / name
    if not path.exists():
        sys.exit(f"Input file not found: {path}")

    raw = path.read_text()
    print(f"Using {path.name}")
    for label, fn in (("Part 1", part1), ("Part 2", part2)):
        start = time.perf_counter()
        answer = fn(parse(raw))
        elapsed = (time.perf_counter() - start) * 1000
        print(f"{label}: {answer}  ({elapsed:.1f} ms)")
