import pytest
from aoc.year_2026 import *

from . import AoCTestInputInteraface
from . import parametrize_aoc_test


@parametrize_aoc_test(2026, 1)
def test_day_1(test_input: AoCTestInputInteraface):
    solver = AoC2026Day1(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_most_common_ids() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_least_common_ids() == int(test_input.answer_b)


@parametrize_aoc_test(2026, 2)
def test_day_1(test_input: AoCTestInputInteraface):
    solver = AoC2026Day2(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_robot_distance() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.find_longest_distance() == int(test_input.answer_b)
