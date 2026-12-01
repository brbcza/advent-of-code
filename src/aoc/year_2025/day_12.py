# (c) 2025 Filip Tefr
# https://adventofcode.com/2025/day/12
from functools import cache

from aocd.models import Puzzle


class AoC2025Day12:
    def __init__(self, data: str):
        self._shapes = []
        self._regions = []
        for block in data.strip().split("\n\n"):
            lines = block.splitlines()
            if lines[0].endswith(":"):
                self._shapes.append(
                    {
                        (x, y)
                        for y, row in enumerate(lines[1:])
                        for x, cell in enumerate(row)
                        if cell == "#"
                    }
                )
            else:
                for line in lines:
                    dimensions, counts = line.split(":")
                    width, height = map(int, dimensions.split("x"))
                    self._regions.append(
                        (width, height, tuple(map(int, counts.split())))
                    )

    def _get_orientations(self, shape):
        orientations = set()
        for flipped in (False, True):
            points = {(x if not flipped else -x, y) for x, y in shape}
            for _ in range(4):
                min_x = min(x for x, _ in points)
                min_y = min(y for _, y in points)
                orientations.add(
                    tuple(sorted((x - min_x, y - min_y) for x, y in points))
                )
                points = {(-y, x) for x, y in points}
        return orientations

    def _can_fit(self, width: int, height: int, counts: tuple[int, ...]) -> bool:
        areas = tuple(map(len, self._shapes))
        needed = sum(area * count for area, count in zip(areas, counts))
        if needed > width * height:
            return False
        cell_size = max(max(max(x, y) for x, y in shape) + 1 for shape in self._shapes)
        if (width // cell_size) * (height // cell_size) >= sum(counts):
            return True

        # Exact packing for cases not decided by area or disjoint bounding boxes.
        covering = [[[] for _ in range(width * height)] for _ in self._shapes]
        for index, shape in enumerate(self._shapes):
            placements = set()
            for points in self._get_orientations(shape):
                shape_width = max(x for x, _ in points) + 1
                shape_height = max(y for _, y in points) + 1
                for dy in range(height - shape_height + 1):
                    for dx in range(width - shape_width + 1):
                        cells = [(y + dy) * width + x + dx for x, y in points]
                        placements.add(sum(1 << cell for cell in cells))
            for placement in sorted(placements):
                cells = placement
                while cells:
                    bit = cells & -cells
                    covering[index][bit.bit_length() - 1].append(placement)
                    cells ^= bit

        @cache
        def pack(available, remaining):
            needed = sum(area * count for area, count in zip(areas, remaining))
            if not needed:
                return True
            if available.bit_count() < needed:
                return False
            bit = available & -available
            cell = bit.bit_length() - 1
            for index, count in enumerate(remaining):
                if not count:
                    continue
                for placement in covering[index][cell]:
                    if available & placement == placement:
                        following = list(remaining)
                        following[index] -= 1
                        if pack(available ^ placement, tuple(following)):
                            return True
            return pack(available ^ bit, remaining)

        return pack((1 << (width * height)) - 1, counts)

    def count_fitting_regions(self) -> int:
        return sum(self._can_fit(*region) for region in self._regions)


def main():
    puzzle = Puzzle(year=2025, day=12)
    solver = AoC2025Day12(data=puzzle.input_data)
    answer_a = solver.count_fitting_regions()
    print(f"PART 1: Number of fitting regions is {answer_a}")
    return answer_a, None


if __name__ == "__main__":
    main()
