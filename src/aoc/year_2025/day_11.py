# (c) 2025 Filip Tefr
# https://adventofcode.com/2025/day/11
from functools import cache

from aocd.models import Puzzle


class AoC2025Day11:
    def __init__(self, data: str):
        self._outputs = {}
        for line in data.splitlines():
            device, outputs = line.split(":")
            self._outputs[device] = outputs.split()

    def count_paths(self, start: str = "you", required: tuple[str, ...] = ()) -> int:
        required_bits = {device: 1 << i for i, device in enumerate(required)}
        complete = (1 << len(required)) - 1

        @cache
        def visit(device, seen):
            seen |= required_bits.get(device, 0)
            if device == "out":
                return int(seen == complete)
            return sum(visit(output, seen) for output in self._outputs.get(device, ()))

        return visit(start, 0)

    def count_server_paths(self) -> int:
        return self.count_paths("svr", ("dac", "fft"))


def main():
    puzzle = Puzzle(year=2025, day=11)
    solver = AoC2025Day11(data=puzzle.input_data)
    answer_a = solver.count_paths()
    answer_b = solver.count_server_paths()
    print(f"PART 1: Number of paths is {answer_a}")
    print(f"PART 2: Number of server paths through dac and fft is {answer_b}")
    return answer_a, answer_b


if __name__ == "__main__":
    main()
