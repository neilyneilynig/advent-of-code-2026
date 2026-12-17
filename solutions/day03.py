"""Day 3: Foggy Forest - count axis-aligned squares with trees on all 4 corners."""
import sys


def part1(text):
    grid = text.split()
    trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}
    count = 0
    for r, row in enumerate(grid):
        cols = [c for c, ch in enumerate(row) if ch == "#"]
        # every pair of trees in a row is a possible top edge of a square
        for i, c1 in enumerate(cols):
            for c2 in cols[i + 1:]:
                k = c2 - c1
                if (r + k, c1) in trees and (r + k, c2) in trees:
                    count += 1
    return count


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day03.txt").read()))
