from types import SimpleNamespace

import pytest
from aoc import cli


def test_submit_answers_in_order(monkeypatch):
    puzzle = SimpleNamespace()
    submitted = []
    monkeypatch.setattr(cli, "Puzzle", lambda **kwargs: puzzle)

    def submit(value, **kwargs):
        submitted.append((value, kwargs))
        setattr(puzzle, "answer_" + kwargs["part"], value)

    monkeypatch.setattr(cli, "submit", submit)
    cli.submit_answer(2025, 7, (0, 42))
    assert submitted == [
        ("0", dict(part="a", year=2025, day=7, reopen=False)),
        ("42", dict(part="b", year=2025, day=7, reopen=False)),
    ]


def test_skip_accepted_answers(monkeypatch):
    puzzle = SimpleNamespace(answer_a="21", answer_b="40")
    monkeypatch.setattr(cli, "Puzzle", lambda **kwargs: puzzle)
    monkeypatch.setattr(
        cli, "submit", lambda *args, **kwargs: pytest.fail("Already solved")
    )
    cli.submit_answer(2025, 7, (21, 40))


def test_reject_different_accepted_answer(monkeypatch):
    monkeypatch.setattr(cli, "Puzzle", lambda **kwargs: SimpleNamespace(answer_a="21"))
    monkeypatch.setattr(
        cli, "submit", lambda *args, **kwargs: pytest.fail("Wrong answer")
    )
    with pytest.raises(ValueError, match="differs"):
        cli.submit_answer(2025, 7, (22, 40))


def test_stop_after_unaccepted_answer(monkeypatch):
    monkeypatch.setattr(cli, "Puzzle", lambda **kwargs: SimpleNamespace())
    submitted = []
    monkeypatch.setattr(
        cli, "submit", lambda *args, **kwargs: submitted.append(kwargs["part"])
    )
    with pytest.raises(RuntimeError, match="not accepted"):
        cli.submit_answer(2025, 7, (21, 40))
    assert submitted == ["a"]


def test_no_answers_to_submit(monkeypatch):
    monkeypatch.setattr(cli, "Puzzle", lambda **kwargs: pytest.fail("No answers"))
    cli.submit_answer(2025, 7, None)


@pytest.mark.parametrize("initial_stars", [22, 23, 24])
def test_final_star(monkeypatch, initial_stars):
    stars = initial_stars
    submitted = []

    def get_stats(year):
        return {
            f"{year}/{day:02}": {
                part: {}
                for index, part in enumerate(("a", "b"))
                if 2 * day - 1 + index <= stars
            }
            for day in range(1, 13)
        }

    puzzle = SimpleNamespace(answer_a="403", user=SimpleNamespace(get_stats=get_stats))
    monkeypatch.setattr(cli, "Puzzle", lambda **kwargs: puzzle)

    def submit(value, **kwargs):
        nonlocal stars
        submitted.append((value, kwargs))
        stars += 1

    monkeypatch.setattr(cli, "submit", submit)
    cli.submit_answer(2025, 12, (403, None))
    if initial_stars == 23:
        assert submitted == [("done", dict(part="b", year=2025, day=12, reopen=False))]
        assert stars == 24
    else:
        assert submitted == []
