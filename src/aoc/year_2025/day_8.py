# (c) 2025 Filip Tefr
# https://adventofcode.com/2025/day/8
from functools import cached_property
from itertools import combinations
from math import prod

from aocd.models import Puzzle


class AoC2025Day8:
    def __init__(self, data: str):
        self._points = [tuple(map(int, line.split(","))) for line in data.splitlines()]

    @cached_property
    def _connections(self):
        return sorted(
            (sum((a - b) ** 2 for a, b in zip(first, second)), i, j)
            for (i, first), (j, second) in combinations(enumerate(self._points), 2)
        )

    def _connect(self, num_connections: int | None = None):
        parents = list(range(len(self._points)))
        sizes = [1] * len(parents)

        def find(node):
            while parents[node] != node:
                parents[node] = parents[parents[node]]
                node = parents[node]
            return node

        last = None
        for index, (_, first, second) in enumerate(self._connections):
            if num_connections is not None and index >= num_connections:
                break
            a, b = find(first), find(second)
            if a == b:
                continue
            if sizes[a] < sizes[b]:
                a, b = b, a
            parents[b] = a
            sizes[a] += sizes[b]
            sizes[b] = 0
            last = (first, second)
            if sizes[a] == len(parents):
                break
        return sorted(sizes, reverse=True), last

    def get_circuit_size_product(self, num_connections: int = 1000) -> int:
        sizes, _ = self._connect(num_connections)
        return prod(sizes[:3])

    def get_last_connection_product(self) -> int:
        _, last = self._connect()
        if last is None:
            raise ValueError("At least two junction boxes are required")
        first, second = last
        return self._points[first][0] * self._points[second][0]


def main():
    puzzle = Puzzle(year=2025, day=8)
    solver = AoC2025Day8(data=puzzle.input_data)
    answer_a = solver.get_circuit_size_product()
    answer_b = solver.get_last_connection_product()
    print(f"PART 1: Circuit size product is {answer_a}")
    print(f"PART 2: Last connection coordinate product is {answer_b}")
    return answer_a, answer_b


if __name__ == "__main__":
    main()
