# (c) 2026 Filip Tefr
# https://adventofcode.com/2026/day/2
from typing import Optional

from aocd.models import Puzzle


class AoC2026Day2:
    WAYPOINTS = "roygbv"
    WAYPOINT_MAP = {c: i for i, c in enumerate(WAYPOINTS)}
    WAYPOINTS_CNT = len(WAYPOINTS)

    def __init__(self, data: Optional[str] = None):
        self._input = data

    def _get_robot_distance(self, input: str):
        distance = 0
        p = "r"
        for c in input:
            distance += (
                self.WAYPOINT_MAP[c] - self.WAYPOINT_MAP[p]
            ) % self.WAYPOINTS_CNT or self.WAYPOINTS_CNT
            p = c
        return distance

    def get_robot_distance(self):
        return self._get_robot_distance(self._input)

    def find_longest_distance(self):
        updated_input = "".join(
            sorted(
                self._input, key=lambda x: (-self.WAYPOINT_MAP[x]) % self.WAYPOINTS_CNT
            )
        )
        return self._get_robot_distance(updated_input)


def main():
    puzzle = Puzzle(year=2026, day=2)
    solver = AoC2026Day2(data=puzzle.input_data)
    distance = solver.get_robot_distance()
    longest_distance = solver.find_longest_distance()

    print(f"PART 1: Robot travel distance is {distance}")
    print(f"PART 2: Longest robot travel distance is {longest_distance}")

    return distance, longest_distance


if __name__ == "__main__":
    main()
