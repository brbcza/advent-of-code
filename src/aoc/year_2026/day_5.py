# (c) 2026 Filip Tefr
# https://adventofcode.com/2026/day/5
import re
from collections import deque
from functools import partial
from typing import Callable
from typing import Optional

from aocd.models import Puzzle


def append(value: int, op: int) -> int:
    return value * 10 + op


def mult(value: int, op: int) -> int:
    return value * op


def div(value: int, op: int) -> int:
    return int(value / op)


def replace(value: int, src: int, trg: int) -> int:
    return int(str(value).replace(str(src), str(trg)))


def to_oct(value: int) -> int:
    return int(oct(value)[2:])


def bksp(value: int) -> int:
    return value // 10


class AoC2026Day5:
    def __init__(self, data: Optional[str] = None):
        self._operations: list[Callable[[int], int]] = []
        for m in re.findall(r"\[([^\]]+)\]", data):
            match m:
                case "oct":
                    self._operations.append(to_oct)
                case "bksp":
                    self._operations.append(bksp)
                case _ if m.startswith("*"):
                    self._operations.append(partial(mult, op=int(m[1:])))
                case _ if m.startswith("/"):
                    self._operations.append(partial(div, op=int(m[1:])))
                case _ if "->" in m:
                    src, trg = map(int, m.split("->"))
                    self._operations.append(partial(replace, src=src, trg=trg))
                case _:
                    self._operations.append(partial(append, op=int(m)))

    def _reacheable_in(self, max_ops: int = 3):
        queue = deque([(0, 0)])
        states: set[int] = set()
        while queue:
            state, iter = queue.popleft()
            states.add(state)
            if iter == max_ops:
                continue
            for op in self._operations:
                new_state = op(state)
                if new_state > 9999:
                    continue
                if new_state not in states:
                    queue.append((new_state, iter + 1))
        return states

    def reacheable_in_sum(self, max_ops: int = 3):
        states = self._reacheable_in(max_ops)
        return sum(states)


def main():
    puzzle = Puzzle(year=2026, day=5)
    solver = AoC2026Day5(data=puzzle.input_data)
    reacheable_in_3_sum = solver.reacheable_in_sum(max_ops=3)
    reacheable_all_sum = solver.reacheable_in_sum(max_ops=2**32)

    print(
        f"PART 1: Sum of all reachable states in max 3 presses is {reacheable_in_3_sum}"
    )
    print(f"PART 1: Sum of all reachable states is {reacheable_all_sum}")

    return reacheable_in_3_sum, reacheable_all_sum


if __name__ == "__main__":
    main()
