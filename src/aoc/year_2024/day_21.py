# (c) 2024 Filip Tefr
# https://adventofcode.com/2024/day/21
from functools import cache
from itertools import pairwise

from aocd.models import Puzzle


class AoC2024Day21:
    def __init__(self, data: str):
        self._codes = data.split()
        self._keypads = {}
        for name, rows in (
            ("numeric", ("789", "456", "123", " 0A")),
            ("directional", (" ^A", "<v>")),
        ):
            self._keypads[name] = {
                key: (r, c)
                for r, row in enumerate(rows)
                for c, key in enumerate(row)
                if key != " "
            }

    @cache
    def _get_paths(self, keypad: str, start: str, end: str) -> tuple[str, ...]:
        positions = self._keypads[keypad]
        valid_positions = set(positions.values())
        target_r, target_c = positions[end]
        paths = []

        def walk(r: int, c: int, path: str):
            if (r, c) == (target_r, target_c):
                paths.append(path + "A")
                return
            distance = abs(target_r - r) + abs(target_c - c)
            for key, dr, dc in (("^", -1, 0), ("v", 1, 0), ("<", 0, -1), (">", 0, 1)):
                nr, nc = r + dr, c + dc
                if (nr, nc) in valid_positions and abs(target_r - nr) + abs(
                    target_c - nc
                ) == distance - 1:
                    walk(nr, nc, path + key)

        walk(*positions[start], "")
        return tuple(paths)

    @cache
    def _get_transition_cost(
        self, keypad: str, start: str, end: str, num_robots: int
    ) -> int:
        paths = self._get_paths(keypad, start, end)
        if num_robots == 0:
            return min(map(len, paths))
        # Each path ends with A, so the controlling keypad starts the next at A.
        return min(
            sum(
                self._get_transition_cost("directional", first, second, num_robots - 1)
                for first, second in pairwise("A" + path)
            )
            for path in paths
        )

    def get_code_length(self, code: str, num_robots: int = 2) -> int:
        if num_robots < 0:
            raise ValueError("Number of robots must be non-negative")
        return sum(
            self._get_transition_cost("numeric", first, second, num_robots)
            for first, second in pairwise("A" + code)
        )

    def get_complexity_sum(self, num_robots: int = 2) -> int:
        return sum(
            int(code[:-1]) * self.get_code_length(code, num_robots)
            for code in self._codes
        )


def main():
    puzzle = Puzzle(year=2024, day=21)
    solver = AoC2024Day21(data=puzzle.input_data)
    print(f"PART 1: Complexity sum is {solver.get_complexity_sum(2)}")
    print(f"PART 2: Complexity sum is {solver.get_complexity_sum(25)}")


if __name__ == "__main__":
    main()
