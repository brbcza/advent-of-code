# (c) 2026 Filip Tefr
# https://adventofcode.com/2026/day/3
from typing import Optional

from aocd.models import Puzzle


class AoC2026Day3:
    def __init__(self, data: Optional[str] = None):
        self._input: list[list[tuple[int, int]]] = []
        self._tree_set: set[tuple[int, int]] = set()
        for x, line in enumerate(data.splitlines()):
            self._input.append([])
            for y, c in enumerate(line):
                if c == "#":
                    self._input[-1].append((x, y))
                    self._tree_set.add((x, y))

    def get_square_cnt(self):
        cnt = 0
        for row in self._input[:-1]:
            for i, p1 in enumerate(row[:-1]):
                for p2 in row[i + 1 :]:
                    p3 = (p1[0] + (p2[1] - p1[1]), p1[1])
                    p4 = (p1[0] + (p2[1] - p1[1]), p2[1])
                    if p3 in self._tree_set and p4 in self._tree_set:
                        cnt += 1
        return cnt

    def get_square_cnt_w_rot(self):
        cnt = 0
        for row in self._input[:-1]:
            for p1 in row:
                for p2 in (p for r in self._input[p1[0] :] for p in r if p[1] > p1[1]):
                    dx = p2[0] - p1[0]
                    dy = p2[1] - p1[1]
                    p3 = (p1[0] + dy, p1[1] - dx)
                    p4 = (p2[0] + dy, p2[1] - dx)
                    if p3 in self._tree_set and p4 in self._tree_set:
                        cnt += 1
        return cnt


def main():
    puzzle = Puzzle(year=2026, day=3)
    solver = AoC2026Day3(data=puzzle.input_data)
    square_cnt = solver.get_square_cnt()
    square_cnt_rot = solver.get_square_cnt_w_rot()

    print(f"PART 1: Number of squares is {square_cnt}")
    print(f"PART 2: Number of squares with rorations is {square_cnt_rot}")

    return square_cnt, square_cnt_rot


if __name__ == "__main__":
    main()
