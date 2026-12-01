import pytest
from aoc.year_2025 import *

from . import AoCTestInputInteraface
from . import parametrize_aoc_test


@parametrize_aoc_test(2025, 1)
def test_day_1(test_input: AoCTestInputInteraface):
    solver = AoC2025Day1(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_door_password() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_door_password_method_0x434C49434B() == int(
            test_input.answer_b
        )


@parametrize_aoc_test(2025, 2)
def test_day_2(test_input: AoCTestInputInteraface):
    solver = AoC2025Day2(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_invalid_id_sum() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_invalid_id_sum_advanced() == int(test_input.answer_b)


@parametrize_aoc_test(2025, 3)
def test_day_3(test_input: AoCTestInputInteraface):
    solver = AoC2025Day3(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_largest_joltage_sum(number_len=2) == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_largest_joltage_sum(number_len=12) == int(test_input.answer_b)


@parametrize_aoc_test(2025, 4)
def test_day_4(test_input: AoCTestInputInteraface):
    solver = AoC2025Day4(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.can_be_accessed_by_forklift() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.can_be_accessed_by_forklift_recursive() == int(
            test_input.answer_b
        )


@parametrize_aoc_test(2025, 5)
def test_day_5(test_input: AoCTestInputInteraface):
    solver = AoC2025Day5(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_fresh_ingredients_cnt() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_all_fresh_ingredients_cnt() == int(test_input.answer_b)


@parametrize_aoc_test(2025, 6)
def test_day_6(test_input: AoCTestInputInteraface):
    solver = AoC2025Day6(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_problem_sum() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_advanced_problem_sum() == int(test_input.answer_b)


@parametrize_aoc_test(2025, 7)
def test_day_7(test_input: AoCTestInputInteraface):
    solver = AoC2025Day7(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.count_splits() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.count_timelines() == int(test_input.answer_b)


@parametrize_aoc_test(2025, 8)
def test_day_8(test_input: AoCTestInputInteraface):
    solver = AoC2025Day8(data=test_input.input_data)
    num_connections = 10 if test_input.is_example else 1000
    if test_input.answer_a:
        assert solver.get_circuit_size_product(num_connections) == int(
            test_input.answer_a
        )
    if test_input.answer_b:
        assert solver.get_last_connection_product() == int(test_input.answer_b)


@parametrize_aoc_test(2025, 9)
def test_day_9(test_input: AoCTestInputInteraface):
    solver = AoC2025Day9(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_largest_rectangle() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_largest_contained_rectangle() == int(test_input.answer_b)


@parametrize_aoc_test(2025, 10)
def test_day_10(test_input: AoCTestInputInteraface):
    solver = AoC2025Day10(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.get_minimum_light_presses() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.get_minimum_joltage_presses() == int(test_input.answer_b)


@parametrize_aoc_test(2025, 11)
def test_day_11(test_input: AoCTestInputInteraface):
    solver = AoC2025Day11(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.count_paths() == int(test_input.answer_a)
    if test_input.answer_b:
        assert solver.count_server_paths() == int(test_input.answer_b)


@parametrize_aoc_test(2025, 12)
def test_day_12(test_input: AoCTestInputInteraface):
    solver = AoC2025Day12(data=test_input.input_data)
    if test_input.answer_a:
        assert solver.count_fitting_regions() == int(test_input.answer_a)
