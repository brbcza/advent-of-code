# (c) 2025 Filip Tefr
# https://adventofcode.com/2025/day/10
import re
from collections import defaultdict
from functools import cache
from math import inf

from aocd.models import Puzzle


class AoC2025Day10:
    def __init__(self, data: str):
        self._machines = []
        for line in data.splitlines():
            diagram = re.search(r"\[([.#]+)\]", line).group(1)
            buttons = [
                tuple(map(int, button.split(",")))
                for button in re.findall(r"\(([^)]+)\)", line)
            ]
            joltage = tuple(
                map(int, re.search(r"\{([^}]+)\}", line).group(1).split(","))
            )
            target = sum(1 << i for i, light in enumerate(diagram) if light == "#")
            self._machines.append((target, buttons, joltage))

    def get_minimum_light_presses(self) -> int:
        total = 0
        for target, buttons, _ in self._machines:
            costs = {0: 0}
            for button in buttons:
                mask = sum(1 << i for i in button)
                following = costs.copy()
                for state, cost in costs.items():
                    following[state ^ mask] = min(
                        following.get(state ^ mask, inf), cost + 1
                    )
                costs = following
            if target not in costs:
                raise ValueError("Indicator lights cannot be configured")
            total += costs[target]
        return total

    def get_minimum_joltage_presses(self) -> int:
        total = 0
        for _, buttons, target in self._machines:
            subsets = [(tuple(0 for _ in target), 0)]
            for button in buttons:
                affected = set(button)
                subsets += [
                    (
                        tuple(
                            value + (i in affected) for i, value in enumerate(values)
                        ),
                        cost + 1,
                    )
                    for values, cost in subsets
                ]
            by_parity = defaultdict(list)
            for values, cost in subsets:
                parity = sum((value & 1) << i for i, value in enumerate(values))
                by_parity[parity].append((values, cost))

            @cache
            def solve(remaining):
                if not any(remaining):
                    return 0
                parity = sum((value & 1) << i for i, value in enumerate(remaining))
                best = inf
                options = []
                for values, cost in by_parity[parity]:
                    if all(a <= b for a, b in zip(values, remaining)):
                        residual = tuple(
                            (b - a) // 2 for a, b in zip(values, remaining)
                        )
                        options.append((cost + 2 * max(residual), cost, residual))
                for bound, cost, residual in sorted(options):
                    if bound >= best:
                        continue
                    # x = parity + 2*y reduces the integer system to a smaller one.
                    best = min(best, cost + 2 * solve(residual))
                return best

            cost = solve(target)
            if cost == inf:
                raise ValueError("Joltage requirements cannot be reached")
            total += cost
        return total


def main():
    puzzle = Puzzle(year=2025, day=10)
    solver = AoC2025Day10(data=puzzle.input_data)
    answer_a = solver.get_minimum_light_presses()
    answer_b = solver.get_minimum_joltage_presses()
    print(f"PART 1: Minimum light button presses is {answer_a}")
    print(f"PART 2: Minimum joltage button presses is {answer_b}")
    return answer_a, answer_b


if __name__ == "__main__":
    main()
