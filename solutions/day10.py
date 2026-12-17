"""Day 10: Icy Expanse - fewest moves to get every robot into its own shelter.

Find each robot's walking distance to each shelter (BFS), then pick the
robot -> shelter pairing with the smallest total (the assignment problem,
solved with the Hungarian algorithm). Robots move one at a time, so a robot
blocking another's way can always just move first.
"""
import sys
from collections import deque
from math import prod

INF = float("inf")


def bfs(cells, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for nxt in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if cells.get(nxt, "#") != "#" and nxt not in dist:
                dist[nxt] = dist[r, c] + 1
                q.append(nxt)
    return dist


def hungarian(cost):
    """Min total of choosing one column per row (rows <= columns)."""
    n, m = len(cost), len(cost[0])
    u, v = [0] * (n + 1), [0] * (m + 1)
    match = [0] * (m + 1)  # match[col] = row (1-based), 0 = free
    for row in range(1, n + 1):
        match[0] = row
        col0, minv, used, way = 0, [INF] * (m + 1), [False] * (m + 1), [0] * (m + 1)
        while match[col0]:
            used[col0] = True
            r0, delta, col1 = match[col0], INF, 0
            for col in range(1, m + 1):
                if not used[col]:
                    cur = cost[r0 - 1][col - 1] - u[r0] - v[col]
                    if cur < minv[col]:
                        minv[col], way[col] = cur, col0
                    if minv[col] < delta:
                        delta, col1 = minv[col], col
            for col in range(m + 1):
                if used[col]:
                    u[match[col]] += delta
                    v[col] -= delta
                else:
                    minv[col] -= delta
            col0 = col1
        while col0:
            col1 = way[col0]
            match[col0] = match[col1]
            col0 = col1
    return sum(cost[match[c] - 1][c - 1] for c in range(1, m + 1) if match[c])


def solve_region(region):
    cells = {(r, c): ch for r, row in enumerate(region.splitlines()) for c, ch in enumerate(row)}
    robots = [p for p, ch in cells.items() if ch == "@"]
    shelters = [p for p, ch in cells.items() if ch == "S"]
    cost = []
    for robot in robots:
        dist = bfs(cells, robot)
        cost.append([dist.get(s, INF) for s in shelters])
    return hungarian(cost)


def part1(text):
    return prod(solve_region(region) for region in text.strip().split("\n\n"))


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day10.txt").read()))
