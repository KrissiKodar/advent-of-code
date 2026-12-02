# Advent of Code 2026 - Day 2
# https://adventofcode.com/2026/day/2

from aoc import lines, run


def parse(raw: str):
    return lines(raw)


def part1(data):
    waypoints = "roygbv"
    instructions = list(data[0])

    distances = {}
    for i, v in enumerate(waypoints):
        for j, w in enumerate(waypoints):
            d = j - i
            d = d if d > 0 else d + 6
            distances[f"{v}{w}"] = d

    current_waypoint = "r"

    sum = 0
    for i in instructions:
        next_pair = current_waypoint + i
        sum += distances[next_pair]
        current_waypoint = i

    return sum


def part2(data):
    waypoints = "roygbv"
    instructions = list(data[0])

    score_for_pair = {}
    num_waypoints = {}

    for i, v in enumerate(waypoints):
        num_waypoints[v] = instructions.count(v)
        for j, w in enumerate(waypoints):
            d = j - i
            d = d if d > 0 else d + 6
            if d not in score_for_pair.keys():
                score_for_pair[d] = set()
            score_for_pair[d].add(f"{v}{w}")

    score_for_pair = sorted(score_for_pair.items(), reverse=True)
    current_waypoint = "r"
    rearranged_program = ""

    sum = 0
    while instructions:
        done = False
        for score, pairset in score_for_pair:
            if done:
                break
            for pair in pairset:
                if pair[0] == current_waypoint:
                    to = pair[1]
                    if num_waypoints[to] > 0:
                        num_waypoints[to] -= 1

                        sum += score
                        rearranged_program += to
                        current_waypoint = to
                        instructions.remove(to)
                        done = True
                        break
    # print(rearranged_program)
    return sum


if __name__ == "__main__":
    run(__file__, parse, part1, part2)
