"""Day 2: Fulminating Farmland - robot following repeating coloured waypoints."""
import sys

COLORS = "roygbv"


def part1(text):
    pos, total = 0, 0  # start on a red waypoint
    for c in text.strip():
        step = (COLORS.index(c) - pos) % 6 or 6  # same colour means a full lap
        total += step
        pos = COLORS.index(c)
    return total


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day02.txt").read()))
