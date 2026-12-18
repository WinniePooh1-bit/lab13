"""Microsoft Copilot-generated pytest tests for Lab 13 calc.py.

Run: python -m pytest -q tests_ai2/test_calc_copilot.py
Tests assert the supplied specification, not the current buggy behavior.
"""
import pytest
from calc import letter_grade, gpa, scholarship, total_score


@pytest.mark.parametrize("score,expected", [
    (0, "F"), (59.99, "F"), (60, "D"), (69.99, "D"),
    (70, "C"), (79.99, "C"), (80, "B"), (89.99, "B"),
    (90, "A"), (100, "A"),
])
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        letter_grade(score)


def test_gpa_average():
    assert gpa([95, 85, 75, 65, 55]) == pytest.approx(2.0)
    assert gpa([90, 100]) == pytest.approx(4.0)


def test_gpa_empty():
    with pytest.raises(ValueError):
        gpa([])


def test_gpa_rejects_invalid_score():
    with pytest.raises(ValueError):
        gpa([90, 101])


@pytest.mark.parametrize("average,credits,violation,expected", [
    (3.8, 15, False, 100),
    (3.8, 14, False, 70),
    (3.4, 12, False, 70),
    (3.4, 11, False, 50),
    (3.0, 0, False, 50),
    (2.99, 30, False, 0),
    (4.0, 30, True, 0),
    (0.0, 0, False, 0),
])
def test_scholarship_rules(average, credits, violation, expected):
    assert scholarship(average, credits, violation) == expected


@pytest.mark.parametrize("average,credits", [
    (-0.01, 12), (4.01, 12), (3.5, -1),
])
def test_scholarship_invalid(average, credits):
    with pytest.raises(ValueError):
        scholarship(average, credits, False)


def test_total_score_minimum_and_maximum():
    assert total_score(0, 0, 0, 0, 0) == 0
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize("values", [
    (-1, 0, 0, 0, 0), (11, 0, 0, 0, 0),
    (0, -1, 0, 0, 0),
    pytest.param((0, 40.01, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason="SPEC_MISMATCH_XFAIL: calc.py line 62 accepts lab values above 40; the docstring requires ValueError for lab > 40.")),
    pytest.param((0, 41, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason="SPEC_MISMATCH_XFAIL: calc.py line 62 accepts lab values above 40; the docstring requires ValueError for lab > 40.")),
    pytest.param((0, 50, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason="SPEC_MISMATCH_XFAIL: calc.py line 62 accepts lab values above 40; the docstring requires ValueError for lab > 40.")),
    (0, 0, -1, 0, 0), (0, 0, 11, 0, 0),
    (0, 0, 0, -1, 0), (0, 0, 0, 11, 0),
    (0, 0, 0, 0, -1), (0, 0, 0, 0, 31),
])
def test_total_score_invalid_components(values):
    with pytest.raises(ValueError):
        total_score(*values)


@pytest.mark.xfail(strict=True, reason="SPEC_MISMATCH_XFAIL: lab=41 is accepted at calc.py:62, so this input returns 101 instead of raising ValueError.")
def test_total_score_never_exceeds_100():
    with pytest.raises(ValueError):
        total_score(10, 41, 10, 10, 30)

