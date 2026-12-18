import pytest
from hypothesis import given, settings, strategies as st

import calc


@settings(max_examples=150, deadline=None)
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
def test_letter_grade_is_always_in_the_documented_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(score=st.integers(min_value=-100, max_value=200))
def test_letter_grade_rejects_scores_outside_the_range(score):
    if 0 <= score <= 100:
        return
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@settings(max_examples=100, deadline=None)
@given(scores=st.lists(
    st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False),
    min_size=1,
    max_size=12,
))
def test_gpa_stays_between_zero_and_four(scores):
    result = calc.gpa(scores)
    assert 0 <= result <= 4


@given(gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
       credits=st.integers(min_value=0, max_value=40),
       has_violation=st.booleans())
def test_scholarship_uses_only_documented_award_values(gpa_val, credits, has_violation):
    assert calc.scholarship(gpa_val, credits, has_violation) in {0, 50, 70, 100}


@given(gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
       credits=st.integers(min_value=0, max_value=40))
def test_a_disciplinary_violation_always_blocks_scholarship(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@given(att=st.integers(min_value=0, max_value=10),
       lab=st.integers(min_value=0, max_value=40),
       quiz1=st.integers(min_value=0, max_value=10),
       quiz2=st.integers(min_value=0, max_value=10),
       exam=st.integers(min_value=0, max_value=30))
def test_total_score_matches_the_sum_of_valid_components(att, lab, quiz1, quiz2, exam):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == att + lab + quiz1 + quiz2 + exam


@pytest.mark.xfail(
    strict=True,
    reason=(
        "SPEC_MISMATCH_XFAIL: calc.py line 62 accepts lab scores 41..50; "
        "the docstring requires ValueError above 40."
    ),
)
@given(lab=st.integers(min_value=-5, max_value=60))
def test_total_score_rejects_lab_values_outside_the_documented_range(lab):
    if 0 <= lab <= 40:
        return
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)


@given(att=st.integers(min_value=0, max_value=9),
       increase=st.integers(min_value=1, max_value=10),
       lab=st.integers(min_value=0, max_value=40),
       quiz1=st.integers(min_value=0, max_value=10),
       quiz2=st.integers(min_value=0, max_value=10),
       exam=st.integers(min_value=0, max_value=30))
def test_total_score_is_metamorphic_when_attendance_increases(
    att, increase, lab, quiz1, quiz2, exam
):
    if att + increase > 10:
        return
    before = calc.total_score(att, lab, quiz1, quiz2, exam)
    after = calc.total_score(att + increase, lab, quiz1, quiz2, exam)
    assert after - before == increase


def test_gpa_rejects_an_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(gpa_val=st.floats(min_value=-5, max_value=9, allow_nan=False, allow_infinity=False),
       credits=st.integers(min_value=-5, max_value=30))
def test_scholarship_rejects_invalid_gpa_or_credit_values(gpa_val, credits):
    if 0 <= gpa_val <= 4 and credits >= 0:
        return
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)
