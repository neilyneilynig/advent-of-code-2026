"""Checks every solution against the worked examples from the puzzle pages.

The examples aren't committed (Advent of Code asks people not to republish
puzzle text or inputs). Save them as examples/dayNN.txt to run these.
"""
import importlib
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "solutions"))

CASES = [
    ("01", "day01", 186276), ("02", "day02", 16),
    ("03", "day03a", 1), ("03", "day03e", 2), ("03", "day03i", 5), ("03", "day03j", 30),
    ("04", "day04", 16), ("05", "day05", 4268), ("06", "day06", 6),
    ("07", "day07", "10185,13797"), ("08", "day08", "dceacbed"),
    ("09", "day09a", 290521), ("09", "day09b", 50104), ("09", "day09c", 1853455),
    ("10", "day10", 48384), ("11", "day11", 3545), ("12", "day12", 19472200),
]


class Examples(unittest.TestCase):
    def test_part1(self):
        for day, example, expected in CASES:
            path = os.path.join(ROOT, "examples", example + ".txt")
            with self.subTest(example=example):
                if not os.path.exists(path):
                    self.skipTest(f"{path} not saved")
                module = importlib.import_module("day" + day)
                self.assertEqual(module.part1(open(path).read()), expected)

    def test_day12_small(self):
        path = os.path.join(ROOT, "examples", "day12.txt")
        if not os.path.exists(path):
            self.skipTest("example not saved")
        from day12 import part1
        self.assertEqual(part1(open(path).read(), expansions=0), 40)


if __name__ == "__main__":
    unittest.main()
