# (c) 2024 Filip Tefr
# https://adventofcode.com/2024/day/23
from collections import defaultdict

from aocd.models import Puzzle


class AoC2024Day23:
    def __init__(self, data: str):
        self._connections: dict[str, set[str]] = defaultdict(set)
        for connection in data.split():
            first, second = connection.split("-")
            self._connections[first].add(second)
            self._connections[second].add(first)

    def count_connected_triples(self) -> int:
        count = 0
        for first, neighbors in self._connections.items():
            for second in neighbors:
                if first >= second:
                    continue
                for third in neighbors & self._connections[second]:
                    if second < third and any(
                        computer.startswith("t") for computer in (first, second, third)
                    ):
                        count += 1
        return count

    def get_lan_party_password(self) -> str:
        largest: set[str] = set()

        def find_clique(clique: set[str], candidates: set[str], excluded: set[str]):
            nonlocal largest
            if len(clique) + len(candidates) <= len(largest):
                return
            if not candidates and not excluded:
                largest = clique
                return

            pivot = max(
                candidates | excluded,
                key=lambda computer: len(candidates & self._connections[computer]),
            )
            for computer in sorted(candidates - self._connections[pivot]):
                neighbors = self._connections[computer]
                find_clique(
                    clique | {computer}, candidates & neighbors, excluded & neighbors
                )
                candidates.remove(computer)
                excluded.add(computer)
                if len(clique) + len(candidates) <= len(largest):
                    break

        find_clique(set(), set(self._connections), set())
        return ",".join(sorted(largest))


def main():
    puzzle = Puzzle(year=2024, day=23)
    solver = AoC2024Day23(data=puzzle.input_data)
    connected_triples = solver.count_connected_triples()
    password = solver.get_lan_party_password()

    print(f"PART 1: Number of connected triples is {connected_triples}")
    print(f"PART 2: LAN party password is {password}")


if __name__ == "__main__":
    main()
