"""Run every day on your own puzzle input: python3 run.py [day ...]"""
import importlib
import os
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "solutions"))

days = [int(d) for d in sys.argv[1:]] or range(1, 13)
for day in days:
    path = os.path.join(ROOT, "inputs", f"day{day:02d}.txt")
    if not os.path.exists(path):
        print(f"Day {day:2}: (no input saved at inputs/day{day:02d}.txt)")
        continue
    module = importlib.import_module(f"day{day:02d}")
    text = open(path).read()
    for part in ("part1", "part2"):
        if hasattr(module, part):
            start = time.time()
            answer = getattr(module, part)(text)
            print(f"Day {day:2} {part}: {answer}  ({time.time() - start:.2f}s)")
