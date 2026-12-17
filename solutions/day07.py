"""Day 7: Lava Flows - follow location instructions to find the SHOVEL."""
import re
import sys
from functools import cache


def part1(text):
    rules = {}
    for line in text.strip().splitlines():
        name, rest = line.split(" is ", 1)
        rules[name] = rest

    @cache
    def locate(name):
        rule = rules[name]
        if m := re.fullmatch(r"at (-?\d+),(-?\d+)", rule):
            return int(m[1]), int(m[2])
        if m := re.fullmatch(r"([+-]\d+),([+-]\d+) from (\w+)", rule):
            x, y = locate(m[3])
            return x + int(m[1]), y + int(m[2])
        if m := re.fullmatch(r"between (\w+) and (\w+)", rule):
            (x1, y1), (x2, y2) = locate(m[1]), locate(m[2])
            return (x1 + x2) // 2, (y1 + y2) // 2
        raise ValueError(rule)

    x, y = locate("SHOVEL")
    return f"{x},{y}"


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day07.txt").read()))
