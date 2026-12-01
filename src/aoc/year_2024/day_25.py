# (c) 2024 Filip Tefr
# https://adventofcode.com/2024/day/25
from aocd.models import Puzzle


class AoC2024Day25:
    def __init__(self, data: str):
        self._locks: list[tuple[int, ...]] = []
        self._keys: list[tuple[int, ...]] = []
        self._height = 0
        for schematic in data.strip().split("\n\n"):
            rows = schematic.splitlines()
            if not rows:
                continue
            self._height = len(rows) - 2
            heights = tuple(column.count("#") - 1 for column in zip(*rows))
            if all(cell == "#" for cell in rows[0]):
                self._locks.append(heights)
            else:
                self._keys.append(heights)

    def count_fitting_pairs(self) -> int:
        return sum(
            all(pin + tooth <= self._height for pin, tooth in zip(lock, key))
            for lock in self._locks
            for key in self._keys
        )


def main():
    puzzle = Puzzle(year=2024, day=25)
    solver = AoC2024Day25(data=puzzle.input_data)
    print(f"PART 1: Number of fitting lock/key pairs is {solver.count_fitting_pairs()}")


if __name__ == "__main__":
    main()
