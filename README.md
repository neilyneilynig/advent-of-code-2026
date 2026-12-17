# Advent of Code 2026 🎄

Python solutions for [Advent of Code 2026](https://adventofcode.com/2026) (12 days this year).
Plain Python 3, no libraries needed.

## Running

```bash
# put your own puzzle input in inputs/day01.txt, inputs/day02.txt, ...
python3 run.py          # every day
python3 run.py 5 12     # just some days
python3 solutions/day07.py path/to/input.txt

python3 -m unittest discover -s tests   # checks against the puzzles' worked examples
```

Puzzle inputs and puzzle text aren't included, because Advent of Code asks
people not to republish them. Every solution is checked against the worked examples on its puzzle page.

## Solutions

| Day | Puzzle | Idea |
|----:|--------|------|
| 1 | [Dusty Shed](https://adventofcode.com/2026/day/1) | `Counter.most_common(3)` and multiply |
| 2 | [Fulminating Farmland](https://adventofcode.com/2026/day/2) | Distance to the next colour is `(target - here) % 6`, or 6 for the same colour |
| 3 | [Foggy Forest](https://adventofcode.com/2026/day/3) | Every pair of trees in a row is a possible top edge, so check the two bottom corners |
| 4 | [Perilous Pier](https://adventofcode.com/2026/day/4) | Smallest period `p` where every known colour agrees with the others at the same `i % p` |
| 5 | [Rhythmic Factory](https://adventofcode.com/2026/day/5) | Turn each button into a function, then do 3 rounds of "press every button" over a set |
| 6 | [Obscured Airfield](https://adventofcode.com/2026/day/6) | Corners have 2 wires. The middle light is the only one exactly N−1 steps (BFS) from all 4 corners |
| 7 | [Lava Flows](https://adventofcode.com/2026/day/7) | Cached recursion that only works out the locations it needs |
| 8 | [Word Pass](https://adventofcode.com/2026/day/8) | Never builds the string. Follows each letter back to the earlier position it was copied from |
| 9 | [Peaceful Parlor](https://adventofcode.com/2026/day/9) | Constraint propagation: rule out trace shapes whose connections can't match a neighbour |
| 10 | [Icy Expanse](https://adventofcode.com/2026/day/10) | BFS distances from robots to shelters, then the cheapest pairing (Hungarian algorithm) |
| 11 | [Sprawling Warehouse](https://adventofcode.com/2026/day/11) | Straight simulation of the one-register machine |
| 12 | [Unfathomable Workshop](https://adventofcode.com/2026/day/12) | The map is ~10⁷ × 10⁷ cells, so it uses recursive "ports" with cached Dijkstra instead (explained in the file) |

### Day 12 in a bit more detail

Each room has one doorway per wall, so a block of rooms 5ᵏ wide has 5ᵏ doorways ("ports") along each side.
`exits(room, k, port)` gives every edge port you can reach after entering a level-k block through `port`, and how far each one is.
A level-k block is a 5×5 grid of level-(k−1) blocks, so the answer comes from a Dijkstra over the sub-blocks' ports, using their own (cached) `exits`.
It was checked against a brute-force BFS over the fully built map at 0–3 expansions (up to 3125×3125), and it gets the example's 19,472,200 in about 7 seconds.
