"""Day 8: Word Pass - read a password out of a self-extending string.

The string can get astronomically long, so instead of building it we work
out which earlier letter each wanted position was copied from.
"""
import re
import sys
from bisect import bisect_right


def letter_at(seed, p, lengths):
    """0-based position p of the fully extended string."""
    while p >= len(seed):
        n = bisect_right(lengths, p)       # p was written on step n
        k = p - lengths[n - 1]             # k-th letter written on that step
        p = (n - 1) + (n - 1 - k)          # ...copied in reverse from here
    return seed[p]


def part1(text):
    seed = re.search(r"Seed: (\w+)", text)[1]
    start = int(re.search(r"start: (\d+)", text)[1])
    length = int(re.search(r"length: (\d+)", text)[1])
    last = start + length - 1  # 1-based index of the last letter we need
    lengths = [len(seed)]      # lengths[n] = length after step n
    while lengths[-1] < last:
        lengths.append(lengths[-1] + len(lengths))
    return "".join(letter_at(seed, p, lengths) for p in range(start - 1, last))


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day08.txt").read()))
