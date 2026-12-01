import importlib
from argparse import ArgumentParser
from argparse import BooleanOptionalAction
from typing import Optional

from aocd import submit
from aocd.models import Puzzle


def run_day(year: int, day: int):
    print(f"Running day {day} of year {year}")
    try:
        solver = importlib.import_module(f"aoc.year_{year}.day_{day}")
    except ImportError:
        print(f"[ERROR] Day {day} of year {year} has not been implemented")
        return
    return solver.main()


def submit_answer(
    year: int,
    day: int,
    answer: Optional[tuple[Optional[str | int], Optional[str | int]]],
):
    if answer is None:
        print("No answers returned by the solver")
        return
    print(f"Submitting answer for day {day} of year {year}")
    puzzle = Puzzle(year=year, day=day)
    for part, value in zip(("a", "b"), answer):
        if value is None:
            continue
        value = str(value)
        previous = getattr(puzzle, f"answer_{part}", None)
        if previous is not None:
            if str(previous) != value:
                raise ValueError(f"Part {part} differs from the accepted answer")
            print(f"Part {part} already accepted: {value}")
            continue
        if part == "b" and getattr(puzzle, "answer_a", None) is None:
            raise RuntimeError("Part a must be accepted before submitting part b")
        submit(value, part=part, year=year, day=day, reopen=False)
        if str(getattr(puzzle, f"answer_{part}", None)) != value:
            raise RuntimeError(f"Part {part} was not accepted; stopping submissions")
    final_day = 12 if year >= 2025 else 25
    if day == final_day and getattr(puzzle, "answer_a", None) is not None:
        max_stars = 2 * final_day
        stars = sum(len(parts) for parts in puzzle.user.get_stats(year).values())
        if stars == max_stars - 1:
            submit("done", part="b", year=year, day=day, reopen=False)
            stars = sum(len(parts) for parts in puzzle.user.get_stats(year).values())
            if stars != max_stars:
                raise RuntimeError("The final star was not accepted")
            print("Final star accepted")
        elif stars < max_stars - 1:
            print(f"The final star requires {max_stars - 1 - stars} more stars")
        else:
            print("Final star already accepted")
    print("Done")


def main():
    parser = ArgumentParser(
        prog="aoc_runner",
        description="Run puzzle solutions from Advent of Code",
    )
    parser.add_argument(
        "year", type=int, help="The year of the Advent of Code challenge"
    )
    parser.add_argument("day", type=int, help="The day of the Advent of Code challenge")
    parser.add_argument(
        "--submit",
        action=BooleanOptionalAction,
        default=False,
        help="Submit the solution to the Advent of Code website",
    )
    args = parser.parse_args()

    answer = run_day(args.year, args.day)
    if args.submit:
        submit_answer(args.year, args.day, answer)


if __name__ == "__main__":
    main()
