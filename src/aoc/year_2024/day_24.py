# (c) 2024 Filip Tefr
# https://adventofcode.com/2024/day/24
from operator import and_
from operator import or_
from operator import xor

from aocd.models import Puzzle


class AoC2024Day24:
    def __init__(self, data: str):
        initial, gates = data.strip().split("\n\n")
        self._initial = {
            wire: int(value)
            for wire, value in (line.split(": ") for line in initial.splitlines())
        }
        self._gates: dict[str, tuple[str, str, str]] = {}
        for line in gates.splitlines():
            first, operation, second, _, output = line.split()
            self._gates[output] = (operation, *sorted((first, second)))

    def get_output(self) -> int:
        values = self._initial.copy()
        pending = self._gates.copy()
        operations = {"AND": and_, "OR": or_, "XOR": xor}
        while pending:
            resolved = []
            for output, (operation, first, second) in pending.items():
                if first in values and second in values:
                    values[output] = operations[operation](
                        values[first], values[second]
                    )
                    resolved.append(output)
            if not resolved:
                raise ValueError("Circuit contains a cycle or an undefined input")
            for output in resolved:
                del pending[output]
        return sum(
            value << int(wire[1:])
            for wire, value in values.items()
            if wire.startswith("z")
        )

    def find_swapped_wires(self, num_pairs: int = 4) -> str:
        """Restore the ripple-carry adder by swapping disjoint pairs of outputs."""
        gates = self._gates.copy()
        num_bits = sum(wire.startswith("x") for wire in self._initial)

        def check_adder():
            outputs = {gate: output for output, gate in gates.items()}

            def find(operation, first, second):
                return outputs.get((operation, *sorted((first, second))))

            def align_inputs(operation, first, second):
                repairs = []
                for gate_operation, left, right in outputs:
                    if gate_operation != operation:
                        continue
                    if operation == "XOR" and ("AND", left, right) not in outputs:
                        continue
                    for a, b in ((left, right), (right, left)):
                        swaps = tuple(
                            (old, new)
                            for old, new in ((first, a), (second, b))
                            if old != new
                        )
                        wires = [wire for pair in swaps for wire in pair]
                        if (
                            swaps
                            and len(wires) == len(set(wires))
                            and all(wire in gates for wire in wires)
                        ):
                            repairs.append(swaps)
                return sorted(repairs, key=len)

            carry = find("AND", "x00", "y00")
            first_sum = find("XOR", "x00", "y00")
            if carry is None or first_sum is None:
                raise ValueError("Circuit is not a ripple-carry adder")
            if first_sum != "z00":
                return [((first_sum, "z00"),)]
            for bit in range(1, num_bits):
                # z = (x XOR y) XOR carry; next carry = (x AND y) OR transfer.
                propagate = find("XOR", f"x{bit:02}", f"y{bit:02}")
                generate = find("AND", f"x{bit:02}", f"y{bit:02}")
                if propagate is None or generate is None:
                    raise ValueError("Circuit is not a ripple-carry adder")
                result = find("XOR", propagate, carry)
                transfer = find("AND", propagate, carry)
                if result is None or transfer is None:
                    return align_inputs("XOR", propagate, carry)
                if result != f"z{bit:02}":
                    return [((result, f"z{bit:02}"),)]
                next_carry = find("OR", generate, transfer)
                if next_carry is None:
                    return align_inputs("OR", generate, transfer)
                carry = next_carry
            if carry != f"z{num_bits:02}":
                return [((carry, f"z{num_bits:02}"),)]
            return None

        def repair(swapped: set[str]):
            # Recheck from the first bit after each proposed repair.
            proposals = check_adder()
            if proposals is None:
                return swapped if len(swapped) == 2 * num_pairs else None
            for pairs in proposals:
                wires = {wire for pair in pairs for wire in pair}
                if (
                    wires & swapped
                    or len(swapped | wires) > 2 * num_pairs
                    or not wires <= gates.keys()
                ):
                    continue
                for first, second in pairs:
                    gates[first], gates[second] = gates[second], gates[first]
                result = repair(swapped | wires)
                for first, second in reversed(pairs):
                    gates[first], gates[second] = gates[second], gates[first]
                if result is not None:
                    return result
            return None

        swapped = repair(set())
        if swapped is None:
            raise ValueError(
                "Cannot repair the adder with the requested number of swaps"
            )
        return ",".join(sorted(swapped))


def main():
    puzzle = Puzzle(year=2024, day=24)
    solver = AoC2024Day24(data=puzzle.input_data)
    print(f"PART 1: Output number is {solver.get_output()}")
    print(f"PART 2: Swapped wires are {solver.find_swapped_wires()}")


if __name__ == "__main__":
    main()
