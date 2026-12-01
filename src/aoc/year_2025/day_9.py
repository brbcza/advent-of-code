# (c) 2025 Filip Tefr
# https://adventofcode.com/2025/day/9
from itertools import combinations
from itertools import pairwise

import numpy as np
from aocd.models import Puzzle


class AoC2025Day9:
    def __init__(self, data: str):
        self._points = [tuple(map(int, line.split(","))) for line in data.splitlines()]

    def _get_rectangles(self):
        for (x1, y1), (x2, y2) in combinations(self._points, 2):
            yield (
                (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1),
                min(x1, x2),
                min(y1, y2),
                max(x1, x2),
                max(y1, y2),
            )

    def get_largest_rectangle(self) -> int:
        return max((rectangle[0] for rectangle in self._get_rectangles()), default=0)

    def get_largest_contained_rectangle(self) -> int:
        # Keep representatives of boundary coordinates and the gaps between them.
        xs = sorted({x + delta for x, _ in self._points for delta in (-1, 0, 1)})
        ys = sorted({y + delta for _, y in self._points for delta in (-1, 0, 1)})
        x_index = {x: i for i, x in enumerate(xs)}
        y_index = {y: i for i, y in enumerate(ys)}
        edges = list(pairwise(self._points + self._points[:1]))
        inside = np.zeros((len(ys), len(xs)), dtype=bool)
        for row, y in enumerate(ys):
            crossings = sorted(
                x1
                for (x1, y1), (x2, y2) in edges
                if x1 == x2 and min(y1, y2) <= y < max(y1, y2)
            )
            for left, right in zip(crossings[::2], crossings[1::2]):
                inside[row, x_index[left] : x_index[right] + 1] = True
        for (x1, y1), (x2, y2) in edges:
            if y1 == y2:
                left, right = sorted((x1, x2))
                inside[y_index[y1], x_index[left] : x_index[right] + 1] = True
            elif x1 == x2:
                top, bottom = sorted((y1, y2))
                inside[y_index[top] : y_index[bottom] + 1, x_index[x1]] = True
            else:
                raise ValueError("Polygon edges must be horizontal or vertical")
        # A prefix sum answers whether a rectangle contains any outside tile.
        outside = np.pad((~inside).astype(np.int64), ((1, 0), (1, 0)))
        outside = outside.cumsum(axis=0).cumsum(axis=1)
        for area, x1, y1, x2, y2 in sorted(self._get_rectangles(), reverse=True):
            left, right = x_index[x1], x_index[x2] + 1
            top, bottom = y_index[y1], y_index[y2] + 1
            if (
                outside[bottom, right]
                - outside[top, right]
                - outside[bottom, left]
                + outside[top, left]
                == 0
            ):
                return area
        return 0


def main():
    puzzle = Puzzle(year=2025, day=9)
    solver = AoC2025Day9(data=puzzle.input_data)
    answer_a = solver.get_largest_rectangle()
    answer_b = solver.get_largest_contained_rectangle()
    print(f"PART 1: Largest rectangle area is {answer_a}")
    print(f"PART 2: Largest red/green rectangle area is {answer_b}")
    return answer_a, answer_b


if __name__ == "__main__":
    main()
