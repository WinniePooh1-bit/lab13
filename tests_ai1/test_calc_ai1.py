import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (80, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_uses_the_letter_grade_points():
    assert calc.gpa([95, 85, 75, 65, 55]) == 2.0


def test_scholarship_awards_the_top_tier():
    assert calc.scholarship(3.8, 15, False) == 100


def test_scholarship_checks_disciplinary_violations_first():
    assert calc.scholarship(4.0, 20, True) == 0


def test_total_score_accepts_the_documented_maximum():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.xfail(
    strict=True,
    reason=(
        "SPEC_MISMATCH_XFAIL: calc.py line 62 accepts lab scores 41..50; "
        "the docstring requires ValueError above 40."
    ),
)
@pytest.mark.parametrize("lab_score", [41, 45, 50])
def test_total_score_rejects_lab_above_forty(lab_score):
    with pytest.raises(ValueError):
        calc.total_score(0, lab_score, 0, 0, 0)
