# Advent of Code 2026 - Day 3
# https://adventofcode.com/2026/day/3

from aoc import ints, lines, run

import numpy as np
import scipy.signal as sp


def parse(raw: str):
    return lines(raw)


def part1(data):
    grid_size_len = len(data)
    grid = np.zeros(shape=(grid_size_len, grid_size_len))

    for i in range(grid_size_len):
        for j in range(grid_size_len):
            grid[i, j] = 1 if data[i][j] == "#" else 0

    num_rectangles = 0
    for sq_size in range(2, grid_size_len + 1):
        filter = np.eye(sq_size) + np.fliplr(np.eye(sq_size))
        filter[1:sq_size, 1 : (sq_size - 1)] = 0
        out = sp.convolve(grid, filter, mode="same")
        out = np.where(np.isclose(out, 4), out, 0)
        num_rectangles += np.count_nonzero(out)

    return num_rectangles


def part2(data):
    grid_size_len = len(data)
    grid = np.zeros(shape=(grid_size_len, grid_size_len))

    for i in range(grid_size_len):
        for j in range(grid_size_len):
            grid[i, j] = 1 if data[i][j] == "#" else 0

    num_rectangles = 0
    for sq_size in range(2, grid_size_len + 1):
        filter = np.eye(sq_size) + np.fliplr(np.eye(sq_size))
        filter[1:sq_size, 1 : (sq_size - 1)] = 0
        out = sp.convolve(grid, filter, mode="same")
        out = np.where(np.isclose(out, 4), out, 0)
        num_rectangles += np.count_nonzero(out)

        # after normal run use rotated filters
        temp = np.eye(sq_size)
        avail_sides = temp[1 : sq_size - 1]
        for value in range(len(avail_sides[:, 0])):
            row = avail_sides[value, :]
            filter[:, 0] = row
            filter[sq_size - 1, :] = row
            filter[:, sq_size - 1] = row[::-1]
            filter[0, :] = row[::-1]

            out = sp.convolve(grid, filter, mode="same")
            out = np.where(np.isclose(out, 4), out, 0)
            num_rectangles += np.count_nonzero(out)

    return num_rectangles


if __name__ == "__main__":
    run(__file__, parse, part1, part2)
