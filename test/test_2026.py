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
def test_day_2(test_input: AoCTestInputInteraface):
    if test_input.input_data.endswith("..."):
        return
    solver = AoC2026Day2(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_robot_distance() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.find_longest_distance() == int(test_input.answer_b)


@parametrize_aoc_test(2026, 3)
def test_day_3(test_input: AoCTestInputInteraface):
    if test_input.is_example:
        return
    solver = AoC2026Day3(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_square_cnt() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_square_cnt_w_rot() == int(test_input.answer_b)


@parametrize_aoc_test(2026, 4)
def test_day_4(test_input: AoCTestInputInteraface):
    if test_input.is_example:
        return
    solver = AoC2026Day4(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_instruction_cnt() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_instruction_flat() == int(test_input.answer_b)


@parametrize_aoc_test(2026, 5)
def test_day_4(test_input: AoCTestInputInteraface):
    if test_input.is_example:
        return
    solver = AoC2026Day5(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.reacheable_in_sum(max_ops=3) == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.reacheable_in_sum(max_ops=2**32) == int(test_input.answer_b)


@parametrize_aoc_test(2026, 6)
def test_day_6(test_input: AoCTestInputInteraface):
    if test_input.is_example:
        return
    solver = AoC2026Day6(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_center_point() == test_input.answer_a
    if test_input.answer_b:
        real = solver.find_real_coordinates([(47, 30), (29, 59), (56, 35)], "2026")
        assert f"{real[0]},{real[1]}" == test_input.answer_b
