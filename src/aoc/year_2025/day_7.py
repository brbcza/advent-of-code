# (c) 2025 Filip Tefr
# https://adventofcode.com/2025/day/7
from collections import Counter
from functools import cache

from aocd.models import Puzzle


class AoC2025Day7:
    def __init__(self, data: str):
        self._map = data.splitlines()

    @cache
    def simulate(self) -> tuple[int, int]:
        start_row, start_col = next(
            (r, row.index("S")) for r, row in enumerate(self._map) if "S" in row
        )
        beams = Counter({start_col: 1})
        splits = 0
        exited = 0
        for row in self._map[start_row + 1 :]:
            following = Counter()
            for col, timelines in beams.items():
                if row[col] == "^":
                    splits += 1
                    for next_col in (col - 1, col + 1):
                        if 0 <= next_col < len(row):
                            following[next_col] += timelines
                        else:
                            exited += timelines
                else:
                    following[col] += timelines
            beams = following
        return splits, exited + sum(beams.values())

    def count_splits(self) -> int:
        return self.simulate()[0]

    def count_timelines(self) -> int:
        return self.simulate()[1]


def main():
    puzzle = Puzzle(year=2025, day=7)
    solver = AoC2025Day7(data=puzzle.input_data)
    answer_a = solver.count_splits()
    answer_b = solver.count_timelines()
    print(f"PART 1: Number of splits is {answer_a}")
    print(f"PART 2: Number of timelines is {answer_b}")
    return answer_a, answer_b


if __name__ == "__main__":
    main()
