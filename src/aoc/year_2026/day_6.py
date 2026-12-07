# (c) 2026 Filip Tefr
# https://adventofcode.com/2026/day/6
from collections import defaultdict
from collections import deque
from typing import Optional

import numpy as np
from aocd.models import Puzzle


class AoC2026Day6:
    def __init__(self, data: Optional[str] = None):
        self._graph: defaultdict[str, set[str]] = defaultdict(set)
        for line in data.splitlines():
            u, v = line.split("-")
            v = v.split(",")
            for w in v:
                self._graph[u].add(w)
                self._graph[w].add(u)
        self._corners = tuple(
            key for key, value in self._graph.items() if len(value) == 2
        )
        self._grid, self._size = self._create_grid()

    def _create_grid(self):
        start_corner = self._corners[0]
        p_down, p_right = self._graph[start_corner]
        grid: dict[tuple[int, int], str] = {
            (0, 0): self._corners[0],
            (1, 0): p_down,
            (0, 1): p_right,
        }
        used: set[str] = set(value for _, value in grid.items())
        queue = deque(((0, 0),))
        while queue:
            edges_to_extend = []
            r, c = queue.popleft()

            if (r, c + 1) in grid and (r + 1, c) in grid:
                p1 = grid[(r, c + 1)]
                p2 = grid[(r + 1, c)]
                points = self._graph[p1] & self._graph[p2] - used
                if len(points) == 1:
                    p = next(iter(points))
                    grid[(r + 1, c + 1)] = p
                    used.add(p)
                    queue.extend([(r, c + 1), (r + 1, c)])

            if r == 0:
                edges_to_extend.append(((0, c + 1), (0, c + 2)))
            if c == 0:
                edges_to_extend.append(((r + 1, 0), (r + 2, 0)))

            for curr_pos, next_pos in edges_to_extend:
                if curr_pos in grid:
                    points = self._graph[grid[curr_pos]] - used
                    if len(points) == 1:
                        point = next(iter(points))
                        grid[next_pos] = point
                        used.add(point)
        return grid, (r, c + 1)

    def get_center_point(self):
        return self._grid[(self._size[0] // 2, self._size[1] // 2)]

    def _find_trans(
        self, src: list[tuple[int, int]], dst: list[tuple[int, int]]
    ) -> tuple[np.ndarray, np.ndarray]:
        X = np.hstack([np.array(src, dtype=float), np.ones((len(src), 1))])
        Y = np.array(dst, dtype=float)
        M, _, _, _ = np.linalg.lstsq(X, Y, rcond=None)
        M_int = np.rint(M).astype(int)
        R = M_int[:2, :].T
        t = M_int[2, :]
        return R, t

    def find_real_coordinates(self, dst: list[(int, int)], target: str):
        rel_pos = {node_id: pos for pos, node_id in self._grid.items()}
        R, t = self._find_trans([rel_pos["1"], rel_pos["2"], rel_pos["3"]], dst)
        transformed = R @ np.array(rel_pos[target]) + t
        return int(transformed[0]), int(transformed[1])


def main():
    puzzle = Puzzle(year=2026, day=6)
    solver = AoC2026Day6(data=puzzle.input_data)

    center_point = solver.get_center_point()
    real_coordinates = solver.find_real_coordinates(
        [(47, 30), (29, 59), (56, 35)], "2026"
    )

    print(f"PART 1: Center point is {center_point}")
    print(
        f"PART 1: Real coordinates of point '2026' is [{real_coordinates[0]},{real_coordinates[1]}]"
    )

    return center_point, real_coordinates


if __name__ == "__main__":
    main()
