"""Day 12: Unfathomable Workshop - shortest path across a fractal map.

After 8 recursive expansions the map is ~10 million cells wide, far too big
to search directly. Instead we work with "ports": the doorways on the edge
of a block of rooms. Every room has one doorway per wall, so a block that is
5^k rooms wide has 5^k ports along each side.

exits(room, k, port) answers: "if I walk into a level-k block of this room
type through this port, which ports on its edge can I reach, and how far?"
 - level 0 is a single mundane room: just BFS inside its 5x5 picture.
 - level k is a 5x5 grid of level k-1 blocks (the room's recursive
   template), so we run Dijkstra over the ports of those sub-blocks,
   asking exits(...) of each sub-block recursively.
Answers are cached, so each (room, level, port) is only worked out once,
and only ports that are actually reachable are ever looked at.
"""
import heapq
import re
import sys
from collections import deque
from functools import lru_cache

SIDES = "NESW"
STEP = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
FACING = {"N": "S", "S": "N", "E": "W", "W": "E"}


def parse(text):
    rooms = {}
    for name, body in re.findall(r'Room "(.)":\n(.*?)(?=\nRoom "|\Z)', text, re.S):
        rows = body.split()
        rooms[name] = (rows[:5], rows[5:10])  # (recursive template, mundane picture)
    return rooms


def mundane_doors(picture):
    """Doorway positions and walking distances between doorways of one room."""
    n = len(picture)
    doors = {}
    for i in range(1, n - 1):
        if picture[0][i] == ".": doors["N"] = (0, i)
        if picture[n - 1][i] == ".": doors["S"] = (n - 1, i)
        if picture[i][0] == ".": doors["W"] = (i, 0)
        if picture[i][n - 1] == ".": doors["E"] = (i, n - 1)
    dist = {}
    for side, start in doors.items():
        seen = {start: 0}
        q = deque([start])
        while q:
            r, c = q.popleft()
            for dr, dc in STEP.values():
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and picture[nr][nc] == "." and (nr, nc) not in seen:
                    seen[nr, nc] = seen[r, c] + 1
                    q.append((nr, nc))
        dist[side] = {s: seen[p] for s, p in doors.items() if s != side and p in seen}
    # where along its wall each doorway sits (neighbouring doorways must line up)
    offset = {s: (p[1] if s in "NS" else p[0]) for s, p in doors.items()}
    return dist, offset


class Workshop:
    def __init__(self, text):
        self.rooms = parse(text)
        self.mundane = {name: mundane_doors(pic) for name, (_, pic) in self.rooms.items()}
        self.exits = lru_cache(maxsize=None)(self._exits)

    def child(self, room, k, side, i):
        """Which sub-block (row, col) and sub-port a level-k port belongs to."""
        size = 5 ** (k - 1)
        j, sub = divmod(i, size)
        rc = {"N": (0, j), "S": (4, j), "W": (j, 0), "E": (j, 4)}[side]
        return rc, sub

    def door_offset(self, room, k, side, i):
        """Position of the actual doorway cell under a level-k port (None = no door)."""
        while k > 0:
            (r, c), i = self.child(room, k, side, i)
            room = self.rooms[room][0][r][c]
            k -= 1
        return self.mundane[room][1].get(side)

    def _exits(self, room, k, side, i):
        if k == 0:
            return {(s, 0): d for s, d in self.mundane[room][0].get(side, {}).items()}
        template = self.rooms[room][0]
        size = 5 ** (k - 1)
        (r, c), sub = self.child(room, k, side, i)
        best = {(r, c, side, sub): 0}
        heap = [(0, r, c, side, sub)]
        found = {}
        while heap:
            d, r, c, s, p = heapq.heappop(heap)
            if d > best[(r, c, s, p)]:
                continue
            # walk through this sub-block to its other ports...
            for (s2, p2), extra in self.exits(template[r][c], k - 1, s, p).items():
                # ...then step through that doorway into the next sub-block
                dr, dc = STEP[s2]
                nr, nc = r + dr, c + dc
                outer_index = (r if s2 in "WE" else c) * size + p2
                if not (0 <= nr < 5 and 0 <= nc < 5):
                    key = (s2, outer_index)
                    if key != (side, i) and d + extra < found.get(key, float("inf")):
                        found[key] = d + extra
                    continue
                into = FACING[s2]
                here = self.door_offset(template[r][c], k - 1, s2, p2)
                there = self.door_offset(template[nr][nc], k - 1, into, p2)
                if here is None or here != there:
                    continue
                nd = d + extra + 1
                key = (nr, nc, into, p2)
                if nd < best.get(key, float("inf")):
                    best[key] = nd
                    heapq.heappush(heap, (nd, nr, nc, into, p2))
        return found

    def crossing(self, room, k):
        """Fewest steps from any doorway on the left edge to any on the right edge."""
        best = float("inf")
        for i in range(5 ** k):
            for (s, _), d in self.exits(room, k, "W", i).items():
                if s == "E":
                    best = min(best, d)
        return best


def part1(text, expansions=8):
    return Workshop(text).crossing("T", expansions + 1)


if __name__ == "__main__":
    print(part1(open(sys.argv[1] if len(sys.argv) > 1 else "inputs/day12.txt").read()))
