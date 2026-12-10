import pytest

import calc


def test_gpa_rejects_an_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_rejects_a_score_outside_the_grade_scale():
    with pytest.raises(ValueError):
        calc.gpa([101])


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.8, 15, 100),
        (3.4, 12, 70),
        (3.0, 0, 50),
        (2.99, 30, 0),
        (3.8, 14, 70),
        (3.4, 11, 50),
    ],
)
def test_scholarship_tiers_after_coverage_feedback(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.1, 15),
        (4.1, 15),
        (3.5, -1),
    ],
)
def test_scholarship_rejects_invalid_arguments(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "arguments",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 51, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_rejects_values_beyond_each_component_limit(arguments):
    with pytest.raises(ValueError):
        calc.total_score(*arguments)
