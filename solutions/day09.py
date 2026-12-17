"""Day 9: Peaceful Parlor - deduce damaged circuit-board traces.

Every trace connects in exactly two directions, and connections must match
up with the neighbour on the other side. We keep a set of possible shapes
for each damaged tile and keep crossing off shapes that can't work until
nothing changes (constraint propagation).
"""
import sys

N, S, E, W = (-1, 0), (1, 0), (0, 1), (0, -1)
OPPOSITE = {N: S, S: N, E: W, W: E}
SHAPES = {"|": {N, S}, "-": {E, W}, "F": {S, E}, "7": {S, W}, "L": {N, E}, "J": {N, W}}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def deduce(grid):
    rows, cols = len(grid), len(grid[0])
    options = {}
    for r in range(rows):
        for c in range(cols):
            ch = grid[r][c]
            if ch == ".":
                options[r, c] = set(SHAPES)
            elif ch in SHAPES:
                options[r, c] = {ch}

    def fits(r, c, shape):
        for d in (N, S, E, W):
            nb = options.get((r + d[0], c + d[1]))  # None = wall or off-board
            if d in SHAPES[shape]:
                if not nb or not any(OPPOSITE[d] in SHAPES[s] for s in nb):
                    return False
            elif nb and all(OPPOSITE[d] in SHAPES[s] for s in nb):
                return False
        return True

    changed = True
    while changed:
        changed = False
        for (r, c), opts in options.items():
            if len(opts) > 1:
                keep = {s for s in opts if fits(r, c, s)}
                if keep != opts:
                    options[r, c] = keep
                    changed = True
    return options


def part1(text):
    grid = text.split()
    total = 0
    for (r, c), opts in deduce(grid).items():
        if len(opts) == 1:
            (shape,) = opts
            total += COST[shape] * (1 + r + 1000 * c)
    return total


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day09.txt").read()))
