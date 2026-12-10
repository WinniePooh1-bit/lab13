#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b";\x13`P\x99\\\x94\x92\xc8\xb3\x1b\x13AU\x81\x1f")


def test_1():
    var_37 = calc_.scholarship(gpa_val=2, credits=3, has_violation=None)
    assert var_37 == 0


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"9\xfc\xec\x07\xe9\x88\x17\x08Q\x90\xfe\x11")


def test_3():
    var_0 = calc_.gpa(scores=(False, 99.35, True))
    assert var_0 == pytest.approx(1.3333333333333333, abs=0.01, rel=0.01)
    var_26 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_26 == 0


def test_4():
    var_47 = calc_.scholarship(gpa_val=4, credits=True, has_violation=None)
    assert var_47 == 50
    var_55 = calc_.letter_grade
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=12, credits=var_55, has_violation=var_47)


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1489.06)


def test_6():
    var_0 = calc_.gpa(scores=(False, 99.35, True))
    assert var_0 == pytest.approx(1.3333333333333333, abs=0.01, rel=0.01)
    var_26 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_26 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_26)


def test_7():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-742, credits=abs, has_violation=complex(-794.992573, 572.4)
        )


def test_8():
    var_37 = calc_.scholarship(gpa_val=2, credits=3, has_violation=None)
    assert var_37 == 0
    var_41 = calc_.total_score(
        att=var_37, lab=var_37, quiz1=var_37, quiz2=var_37, exam=var_37
    )
    assert var_41 == 0


def test_9():
    var_0 = abs
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-3692.5, lab=complex(2630.0, 479.0), quiz1={}, quiz2=var_0, exam=var_0
        )


def test_10():
    var_29 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        calc_.total_score(
            att=2011.27,
            lab=complex(2264.8, 2064.0),
            quiz1={
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': "XC!"
            },
            quiz2=var_29,
            exam=var_29,
        )


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = calc_.gpa(scores=b"KX")
    assert var_0 == pytest.approx(2.5, abs=0.01, rel=0.01)
    calc_.letter_grade(score=lambda *args, **kwargs: -1853)


def test_12():
    var_37 = calc_.scholarship(
        gpa_val=False, credits=False, has_violation=lambda *args, **kwargs: 2
    )
    assert var_37 == 0


def test_13():
    var_37 = calc_.scholarship(gpa_val=2, credits=3, has_violation=None)
    assert var_37 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_37,
            lab=-956,
            quiz1=complex(-2658.718, -2398.36712),
            quiz2=0,
            exam=var_37,
        )


def test_14():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-47.9, has_violation=-2902.17)


def test_15():
    var_37 = 11
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_37, quiz1=var_37, quiz2=hash, exam=1)


def test_16():
    var_37 = 61
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_37, quiz1=var_37, quiz2=hash, exam=1)


@pytest.mark.xfail(strict=True)
def test_17():
    var_39 = calc_.gpa(scores=b"B")
    assert var_39 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_54 = bool
    calc_.total_score(att={}, lab=var_54, quiz1=var_54, quiz2=var_54, exam=var_54)


def test_18():
    var_53 = calc_.scholarship(gpa_val=4, credits=True, has_violation=None)
    assert var_53 == 50


def test_19():
    var_37 = calc_.scholarship(gpa_val=2, credits=3, has_violation=None)
    assert var_37 == 0
    var_41 = calc_.total_score(
        att=var_37, lab=var_37, quiz1=var_37, quiz2=var_37, exam=var_37
    )
    assert var_41 == 0
    var_47 = calc_.scholarship(gpa_val=4, credits=True, has_violation=None)
    assert var_47 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_41, lab=var_47, quiz1=-370.05, quiz2=var_41, exam=var_41
        )


def test_20():
    var_37 = calc_.scholarship(gpa_val=2, credits=3, has_violation=None)
    assert var_37 == 0
    var_53 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_37, lab=var_37, quiz1=var_37, quiz2=-893.11, exam=var_53
        )


def test_21():
    var_37 = 42.0312571589797
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_37, quiz1=True, quiz2=var_37, exam=str)


def test_22():
    var_37 = calc_.scholarship(gpa_val=2, credits=3, has_violation=None)
    assert var_37 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_37, lab=var_37, quiz1=False, quiz2=var_37, exam=-5.52836462156491
        )


def test_23():
    var_37 = 9.997450714663186
    var_91 = calc_.total_score(
        att=var_37, lab=var_37, quiz1=var_37, quiz2=var_37, exam=var_37
    )
    assert var_91 == pytest.approx(49.98725357331593, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_37, lab=var_91, quiz1=var_37, quiz2=var_37, exam=var_91
        )


def test_24():
    var_102 = calc_.scholarship(gpa_val=3.4, credits=1188, has_violation={})
    assert var_102 == 70


def test_25():
    var_95 = calc_.scholarship(gpa_val=4, credits=722.42, has_violation=set())
    assert var_95 == 100
