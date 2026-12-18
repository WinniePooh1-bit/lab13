#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_89 = calc_.letter_grade(score=82)
    assert var_89 == "B"


def test_1():
    var_35 = calc_.scholarship(
        gpa_val=False,
        credits=True,
        has_violation={"Дүнгүй голч бодох боломжгүй": "8ycg"},
    )
    assert var_35 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=())


def test_2():
    var_35 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_35 == 0
    var_52 = calc_.gpa(scores=[False])
    assert var_52 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_3():
    var_0 = lambda *args, **kwargs: [-2742]
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1388.96, credits=var_0, has_violation=None)


def test_4():
    var_0 = 2
    var_88 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_88 == 10


def test_5():
    var_35 = calc_.scholarship(
        gpa_val=False,
        credits=True,
        has_violation={"Дүнгүй голч бодох боломжгүй": "8ycg"},
    )
    assert var_35 == 0


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x17?J\xe6\x0cGY{1O \xa5\x86\xf6")


def test_7():
    var_0 = False
    var_90 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_90 == 0
    var_98 = calc_.letter_grade(score=var_90)
    assert var_98 == "F"


def test_8():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1984)


def test_9():
    var_0 = complex
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2718.63, lab="n\x0cM[iSt\x0b,#", quiz1=var_0, quiz2=(), exam=var_0
        )


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=1102,
            credits=(),
            has_violation=b'\xcb\xc1t"\xbe\xf8\xc2\x98&\x11\r\xbeab\xa5',
        )


def test_11():
    var_35 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=())
    assert var_35 == 50
    var_53 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.total_score(att=var_35, lab=hash, quiz1=var_53, quiz2=var_35, exam=var_53)


def test_12():
    var_35 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_35 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_35, lab=var_35, quiz1=var_35, quiz2=735.13, exam=-496)


def test_13():
    var_35 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_35 == 0


def test_14():
    var_0 = 120
    with pytest.raises(ValueError):
        calc_.total_score(att=3.0, lab=True, quiz1=var_0, quiz2=var_0, exam=892.39)


def test_15():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=True, credits=-250.68, has_violation=complex(2324.0, 1199.52281)
        )


def test_16():
    var_35 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_35 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"+[A\x8b\xc7fI0\xc8$")


def test_17():
    var_0 = 83
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_0, quiz1=[var_0, 30], quiz2=None, exam=False
        )


def test_18():
    var_0 = 2
    with pytest.raises(ValueError):
        calc_.total_score(att=3.0, lab=True, quiz1=var_0, quiz2=var_0, exam=892.39)


def test_19():
    var_0 = -1273
    with pytest.raises(ValueError):
        calc_.total_score(att=3.0, lab=True, quiz1=var_0, quiz2=var_0, exam=892.39)


def test_20():
    var_0 = 2
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=-2418.74,
            quiz1=None,
            quiz2=set(),
            exam=lambda *args, **kwargs: "Kod8 `jD)fVdp`;9<mv",
        )


def test_21():
    var_35 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=())
    assert var_35 == 50


def test_22():
    var_35 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_35 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_35, lab=var_35, quiz1=var_35, quiz2=False, exam=-1)


def test_23():
    var_35 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_35 == 0
    var_44 = calc_.total_score(
        att=var_35, lab=var_35, quiz1=var_35, quiz2=var_35, exam=var_35
    )
    assert var_44 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_35, lab=var_35, quiz1=var_44, quiz2=-741.18, exam=var_35
        )


def test_24():
    var_35 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=())
    assert var_35 == 50
    var_76 = calc_.scholarship(gpa_val=3.4, credits=var_35, has_violation=[])
    assert var_76 == 70


def test_25():
    var_35 = calc_.scholarship(gpa_val=3.8, credits=428, has_violation=())
    assert var_35 == 100
