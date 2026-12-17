"""Day 4: Perilous Pier - shortest repeating instruction list that prints each barcode."""
import sys


def min_period(code):
    for p in range(1, len(code) + 1):
        seen = {}
        ok = True
        for i, ch in enumerate(code):
            if ch == "?":
                continue
            if seen.setdefault(i % p, ch) != ch:
                ok = False
                break
        if ok:
            return p
    return 1  # empty barcode


def part1(text):
    return sum(min_period(line) for line in text.split())


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day04.txt").read()))
