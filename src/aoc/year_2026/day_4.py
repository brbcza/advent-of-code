# (c) 2026 Filip Tefr
# https://adventofcode.com/2026/day/3
from typing import Optional

from aocd.models import Puzzle


class AoC2026Day4:
    def __init__(self, data: Optional[str] = None):
        self._input = data.splitlines()

    @staticmethod
    def _barcode_cmp(pattern: list[str], code: str) -> bool:
        for i, (expected, observed) in enumerate(zip(pattern, code)):
            if observed == "?":
                continue
            if expected not in ("?", observed):
                return False
            pattern[i] = observed
        return True

    @staticmethod
    def _is_valid(inst: str, code: str):
        step = len(inst)
        for start in range(0, len(code), step):
            code_part = code[start : start + step]
            if not AoC2026Day4._barcode_cmp(inst, code_part):
                return False
        return True

    def _get_instruction_cnt(self, data: list[str]):
        cnt = 0
        for code in data:
            for i in range(1, len(code) + 1, 1):
                if self._is_valid(list(code[:i]), code):
                    cnt += i
                    break
        return cnt

    def get_instruction_cnt(self):
        return self._get_instruction_cnt(self._input)

    def get_instruction_flat(self):
        return self._get_instruction_cnt(["".join(self._input)])


def main():
    puzzle = Puzzle(year=2026, day=4)
    solver = AoC2026Day4(data=puzzle.input_data)
    instruction_cnt = solver.get_instruction_cnt()
    instruction_cnt_flat = solver.get_instruction_flat()

    print(f"PART 1: Minimum number of instruction is {instruction_cnt}")
    print(
        f"PART 2: Minimum number of instruction (while flattening input) is {instruction_cnt_flat}"
    )

    return instruction_cnt, instruction_cnt_flat


if __name__ == "__main__":
    main()
