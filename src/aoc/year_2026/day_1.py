# (c) 2026 Filip Tefr
# https://adventofcode.com/2026/day/1
from typing import DefaultDict
from typing import Optional

from aocd.models import Puzzle


class AoC2026Day1:
    def __init__(self, data: Optional[str] = None):
        self._map: dict[int, int] = DefaultDict(int)
        self._load_data(data)

    def _load_data(self, data: Optional[str] = None):
        for line in data.splitlines():
            number = int(line.strip())
            self._map[number] += 1

    def get_most_common_ids(self):
        asc = sorted(self._map.items(), key=lambda x: x[1], reverse=True)
        return asc[0][0] * asc[1][0] * asc[2][0]

    def get_least_common_ids(self):
        asc = sorted(self._map.items(), key=lambda x: x[1])
        return asc[0][0] * asc[1][0] * asc[2][0]


def main():
    puzzle = Puzzle(year=2026, day=1)
    solver = AoC2026Day1(data=puzzle.input_data)
    most_common_ids = solver.get_most_common_ids()
    least_common_ids = solver.get_least_common_ids()

    print(f"PART 1: Multiplication of most common IDs is {most_common_ids}")
    print(f"PART 2: Multiplication of least common IDs is {least_common_ids}")

    return most_common_ids, least_common_ids


if __name__ == "__main__":
    main()
