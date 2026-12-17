"""Day 11: Sprawling Warehouse - run a one-register program."""
import re
import sys

LINE = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")


def parse(text):
    return [LINE.fullmatch(line.strip()).groups() for line in text.strip().splitlines()]


def run(program, acc):
    for add, sub, op, limit in program:
        if op == "<" and not acc < int(limit):
            continue
        if op == ">" and not acc > int(limit):
            continue
        acc = acc + int(add) if add is not None else int(sub) - acc
    return acc


def part1(text):
    return run(parse(text), 2026)


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day11.txt").read()))
