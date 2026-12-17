"""Day 5: Rhythmic Factory - every number a fancy microwave can show in <= 3 presses."""
import re
import sys


def make_button(label):
    if label == "oct":
        return lambda v: int(oct(v)[2:])
    if label == "bksp":
        return lambda v: v // 10
    if label.startswith("*"):
        a = int(label[1:])
        return lambda v: v * a
    if label.startswith("/"):
        a = int(label[1:])
        return lambda v: v // a
    if "->" in label:
        a, b = label.split("->")
        return lambda v: int(str(v).replace(a, b))
    return lambda v: int(label) if v == 0 else int(str(v) + label)


def reachable(buttons, presses=3):
    seen = frontier = {0}
    for _ in range(presses):
        frontier = {press(v) for v in frontier for press in buttons}
        seen = seen | frontier
    return seen


def part1(text):
    buttons = [make_button(b) for b in re.findall(r"\[([^\]]+)\]", text)]
    return sum(reachable(buttons))


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day05.txt").read()))
