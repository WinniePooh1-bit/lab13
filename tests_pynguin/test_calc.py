#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_12 = calc_.gpa(scores=[False])
    assert var_12 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=False)


def test_2():
    var_0 = complex
    with pytest.raises(ValueError):
        calc_.total_score(att=50, lab={}, quiz1={True}, quiz2=var_0, exam=var_0)


def test_3():
    var_55 = calc_.scholarship(gpa_val=3, credits=True, has_violation=False)
    assert var_55 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_55, quiz1=var_55, quiz2=2010.75, exam=var_55
        )


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(True, 3083.52))


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-565)


def test_6():
    var_55 = calc_.scholarship(gpa_val=3, credits=True, has_violation=False)
    assert var_55 == 50


def test_7():
    var_0 = bool
    with pytest.raises(ValueError):
        calc_.total_score(att=-1150.75, lab=var_0, quiz1=var_0, quiz2=var_0, exam={})


def test_8():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1, credits=-107.77, has_violation=527.01)


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=755, credits=bytes, has_violation=1)


def test_10():
    var_13 = False
    var_18 = calc_.scholarship(gpa_val=var_13, credits=var_13, has_violation=1185)
    assert var_18 == 0


def test_11():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1983, credits={"", 12}, has_violation=())


def test_12():
    var_13 = True
    var_18 = calc_.scholarship(gpa_val=var_13, credits=var_13, has_violation=())
    assert var_18 == 0


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"`\xb9\x1a\x80y5")


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"2C\xaf")


def test_15():
    var_13 = False
    var_42 = 0
    var_43 = calc_.total_score(
        att=var_13, lab=var_42, quiz1=var_42, quiz2=var_13, exam=True
    )
    assert var_43 == 1


def test_16():
    var_13 = True
    var_45 = -15
    with pytest.raises(ValueError):
        calc_.total_score(att=var_13, lab=var_45, quiz1=var_45, quiz2=var_13, exam=True)


def test_17():
    var_13 = True
    var_45 = 0
    var_46 = calc_.total_score(
        att=var_13, lab=var_45, quiz1=var_45, quiz2=var_13, exam=True
    )
    assert var_46 == 3
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_46,
            lab=1429.02,
            quiz1=True,
            quiz2={
                "Дүнгүй голч бодох боломжгүй": "Ирц 0-10 хоорондDB",
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': var_46,
            },
            exam=var_13,
        )


def test_18():
    var_13 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_13, quiz1=var_13, quiz2=var_13, exam=1242)


def test_19():
    var_13 = False
    var_52 = 0
    var_53 = calc_.total_score(
        att=var_13, lab=var_52, quiz1=var_52, quiz2=var_13, exam=True
    )
    assert var_53 == 1
    with pytest.raises(ValueError):
        calc_.total_score(att=var_53, lab=var_52, quiz1=var_52, quiz2=-1317.91, exam=[])


def test_20():
    var_55 = calc_.scholarship(gpa_val=3, credits=True, has_violation=False)
    assert var_55 == 50
    var_58 = lambda *args, **kwargs: -3293
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_55, quiz1=-2370, quiz2=var_58, exam=[])


def test_21():
    var_54 = calc_.gpa(scores={80})
    assert var_54 == pytest.approx(3.0, abs=0.01, rel=0.01)


@pytest.mark.xfail(strict=True)
def test_22():
    var_55 = calc_.scholarship(gpa_val=3, credits=True, has_violation=False)
    assert var_55 == 50
    var_58 = lambda *args, **kwargs: -3293
    var_62 = calc_.letter_grade(score=70)
    assert var_62 == "C"
    calc_.total_score(
        att=[
            3270,
            "Ирц 0-10 хооронд,Дүнгүй голч бодох боломжгүй,Ирц 0-10 хооронд",
            2743.49,
        ],
        lab=None,
        quiz1=complex(2412.1, 2828.0),
        quiz2=var_58,
        exam="=d(TQ<K?|1k3i \\K#",
    )


def test_23():
    var_13 = True
    var_64 = 21
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_13, lab=var_64, quiz1=var_13, quiz2=var_64, exam=var_64
        )


def test_24():
    var_13 = True
    var_64 = 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_13, lab=var_64, quiz1=var_64, quiz2=var_64, exam=-1166.1
        )


def test_25():
    var_55 = calc_.scholarship(gpa_val=3.8, credits=False, has_violation=0)
    assert var_55 == 50


@pytest.mark.xfail(strict=True)
def test_26():
    var_55 = calc_.scholarship(gpa_val=3.4, credits=2003.06, has_violation=False)
    assert var_55 == 70
    calc_.letter_grade(score=[1, var_55, var_55])
