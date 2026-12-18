import pytest

import calc


@pytest.mark.parametrize(
    ("arguments", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
    ],
)
def test_total_score_known_points(arguments, expected):
    assert calc.total_score(*arguments) == expected


@pytest.mark.parametrize(
    "arguments",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        pytest.param(
            (0, 41, 0, 0, 0),
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "SPEC_MISMATCH_XFAIL: calc.py line 62 accepts lab=41; "
                    "the docstring requires ValueError above 40."
                ),
            ),
        ),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_rejects_each_component_outside_its_range(arguments):
    with pytest.raises(ValueError):
        calc.total_score(*arguments)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.8, 15, 100),
        (3.4, 12, 70),
        (3.0, 0, 50),
        (2.99, 30, 0),
        (4.0, 30, 100),
    ],
)
def test_scholarship_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize("scores", [[], [0], [100], [59, 60, 70, 80, 90]])
def test_gpa_accepts_non_empty_score_lists(scores):
    if scores:
        assert 0 <= calc.gpa(scores) <= 4
    else:
        with pytest.raises(ValueError):
            calc.gpa(scores)


@pytest.mark.parametrize(
    ("score", "expected"),
    [(59.9, "F"), (60, "D"), (69.9, "D"), (70, "C"), (89.9, "B"), (90, "A")],
)
def test_grade_cutoffs_are_inclusive(score, expected):
    assert calc.letter_grade(score) == expected


def test_scholarship_rejects_invalid_gpa_and_credit_values():
    with pytest.raises(ValueError):
        calc.scholarship(4.1, 15, False)
    with pytest.raises(ValueError):
        calc.scholarship(3.5, -1, False)
