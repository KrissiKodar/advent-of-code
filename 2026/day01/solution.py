# Advent of Code 2026 - Day 1
# https://adventofcode.com/2026/day/1

from aoc import ints, lines, run

import numpy as np


def parse(raw: str):
    return lines(raw)


def part1(data):
    data = np.array(data, np.int64)
    c = np.unique(data, return_counts=True)
    nums = c[0]
    counts = c[1]
    s = np.argsort(counts)
    top_three = nums[s][-3:]
    return np.prod(top_three)


def part2(data):
    data = np.array(data, np.int64)
    c = np.unique(data, return_counts=True)
    nums = c[0]
    counts = c[1]
    s = np.argsort(counts)
    bottom_three = nums[s][:3]
    return np.prod(bottom_three)


if __name__ == "__main__":
    run(__file__, parse, part1, part2)
