# Advent of Code (Python)

## Layout

```shell
aoc/                 shared helpers (importable from any solution)
  utils.py           lines(), ints(), run()
<year>/dayNN/
  solution.py        parse / part1 / part2
  example.txt        example input from the puzzle text
  input.txt          your puzzle input (git-ignored)
new_day.py           scaffolds a new day
```

## Usage

```sh
uv sync                              # once: creates .venv and installs `aoc`
uv run new_day.py 1                  # creates 2026/day01/ (year defaults to current)
uv run 2026/day01/solution.py        # runs on input.txt
uv run 2026/day01/solution.py example.txt
```

### Auto-downloading inputs (optional)

Put your adventofcode.com `session` cookie in `.aoc_session` (git-ignored) or
export it as `AOC_SESSION`, and `new_day.py` will fetch your input.

Puzzle inputs are git-ignored, as the AoC author asks people not to share them.
