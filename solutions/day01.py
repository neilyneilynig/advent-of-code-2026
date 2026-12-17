"""Day 1: Dusty Shed - multiply the three most common IDs."""
import sys
from collections import Counter
from math import prod


def part1(text):
    counts = Counter(int(x) for x in text.split())
    return prod(id_ for id_, _ in counts.most_common(3))


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day01.txt").read()))
