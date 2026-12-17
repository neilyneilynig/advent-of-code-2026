"""Day 6: Obscured Airfield - find the middle light of a tangled square grid.

In an N x N grid graph the distance between two lights is their Manhattan
distance, so the middle light is the only one exactly N-1 steps from all
four corners (the corners are the lights with just two wires).
"""
import sys
from collections import defaultdict, deque
from math import isqrt


def parse(text):
    graph = defaultdict(set)
    for line in text.split():
        a, rest = line.split("-")
        for b in rest.split(","):
            graph[a].add(b)
            graph[b].add(a)
    return graph


def bfs(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def part1(text):
    graph = parse(text)
    n = isqrt(len(graph))
    corners = [v for v in graph if len(graph[v]) == 2]
    dists = [bfs(graph, c) for c in corners]
    (middle,) = [v for v in graph if all(d[v] == n - 1 for d in dists)]
    return int(middle)


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day06.txt").read()))
