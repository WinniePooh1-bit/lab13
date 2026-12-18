#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_24 = calc_.gpa(scores={True, 100})
    assert var_24 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_68 = calc_.scholarship(gpa_val=var_24, credits=1681.67, has_violation=[])
    assert var_68 == 0


def test_1():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-128.45,
            lab=b"\xb3",
            quiz1=-607.32,
            quiz2=2,
            exam=("5iHz}\rI\r\t", 2831.64, -3656.85),
        )


def test_2():
    var_24 = calc_.gpa(scores={True, 100})
    assert var_24 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=[])


def test_3():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.total_score(
        att=var_24, lab=var_24, quiz1=var_24, quiz2=var_24, exam=var_24
    )
    assert var_48 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_4():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-128.45)


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(
            scores=b"\x00\xb0\xbf\xc2\r\x1d\xa6\x8e>\x1c\xea\x15\xef3\x99\x01\xe3O"
        )


def test_6():
    var_59 = float
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-5643.64, credits=var_59, has_violation=set())


def test_7():
    var_24 = calc_.gpa(scores={True, 100})
    assert var_24 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_24,
            lab=4735,
            quiz1=var_24,
            quiz2=(527.1,),
            exam=b"\xc5D\xc0Fn\x95\x1fz\xe8\xdb",
        )


@pytest.mark.xfail(strict=True)
def test_8():
    var_24 = calc_.gpa(scores={True, 100})
    assert var_24 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_65 = calc_.letter_grade(score=80)
    assert var_65 == "B"
    calc_.letter_grade(score="Шалгалт 0-30 хооронд")


def test_9():
    var_24 = calc_.gpa(scores={True, 100})
    assert var_24 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1370.32, lab=list, quiz1=var_24, quiz2=complex, exam=var_24
        )


def test_10():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x0eG\x0co")


def test_11():
    var_24 = calc_.gpa(scores={True, 100})
    assert var_24 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_74 = calc_.total_score(
        att=var_24, lab=var_24, quiz1=var_24, quiz2=var_24, exam=var_24
    )
    assert var_74 == pytest.approx(10.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_74, credits={}, has_violation=var_24)


def test_12():
    var_41 = -1042.06
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=0, credits=var_41, has_violation=1152)


def test_13():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.total_score(
        att=var_24, lab=var_24, quiz1=var_24, quiz2=var_24, exam=var_24
    )
    assert var_48 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_51 = calc_.scholarship(gpa_val=4, credits=var_48, has_violation=var_48)
    assert var_51 == 50
    var_52 = tuple
    var_53 = calc_.scholarship(gpa_val=var_24, credits=var_51, has_violation=var_52)
    assert var_53 == 0


def test_14():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_24, lab=var_24, quiz1=-1408, quiz2=var_24, exam=set())


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"6>\xb9T*\xbf|\xcb\x0e\x1d\xf3 g/3")


def test_16():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_24, lab=-1202.25, quiz1=var_24, quiz2=(), exam=var_24)


def test_17():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.total_score(
        att=var_24, lab=var_24, quiz1=var_24, quiz2=var_24, exam=var_24
    )
    assert var_48 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_51 = calc_.scholarship(gpa_val=4, credits=var_48, has_violation=var_48)
    assert var_51 == 50


def test_18():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.total_score(
        att=var_24, lab=var_24, quiz1=var_24, quiz2=var_24, exam=var_24
    )
    assert var_48 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_51 = calc_.scholarship(gpa_val=4, credits=var_48, has_violation=var_48)
    assert var_51 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_48, lab=var_51, quiz1=var_51, quiz2=var_48, exam=var_48
        )


def test_19():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_24, lab=False, quiz1=var_24, quiz2=-4196.95, exam=set()
        )


def test_20():
    var_24 = calc_.gpa(scores={True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_24, lab=var_24, quiz1=var_24, quiz2=1630.25, exam=calc_.total_score
        )


def test_21():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_24, lab=var_24, quiz1=var_24, quiz2=var_24, exam=1105.99
        )


@pytest.mark.xfail(strict=True)
def test_22():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.total_score(
        att=var_24, lab=var_24, quiz1=var_24, quiz2=var_24, exam=var_24
    )
    assert var_48 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_51 = calc_.scholarship(gpa_val=4, credits=var_48, has_violation=var_48)
    assert var_51 == 50
    var_65 = calc_.scholarship(gpa_val=3.4, credits=var_51, has_violation=False)
    assert var_65 == 70
    var_62 = lambda *args, **kwargs: []
    calc_.letter_grade(score=var_62)


def test_23():
    var_24 = calc_.gpa(scores={True, True})
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_24, lab=True, quiz1=var_24, quiz2=var_24, exam=-1646)
