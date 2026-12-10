#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_60 = calc_.gpa(scores={15, True})
    assert var_60 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation={})
    assert var_0 == 0
    var_75 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_75 == 0


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Z\xc7")


def test_3():
    var_62 = hash
    with pytest.raises(ValueError):
        calc_.total_score(att=50, lab=[], quiz1=None, quiz2=var_62, exam=var_62)


def test_4():
    var_87 = calc_.scholarship(gpa_val=True, credits=True, has_violation={})
    assert var_87 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_87)


def test_5():
    var_0 = calc_.scholarship(gpa_val=3, credits=True, has_violation=True)
    assert var_0 == 0


def test_6():
    var_0 = calc_.scholarship(gpa_val=4, credits=2937.45, has_violation=set())
    assert var_0 == 100
    var_66 = calc_.letter_grade(score=var_0)
    assert var_66 == "A"


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"bJ^\t\xc0\x04\xbbc\xaf\xa2")


def test_8():
    with pytest.raises(ValueError):
        calc_.total_score(att=-2593, lab="", quiz1=None, quiz2=(), exam=None)


def test_9():
    var_3 = lambda *args, **kwargs: ['u7oF"r#h;IY\\\x0b^Sor', 3979.57]
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.8, lab=3690.46, quiz1=var_3, quiz2=calc_.scholarship, exam=var_3
        )


def test_10():
    var_0 = calc_.scholarship(gpa_val=3, credits=True, has_violation=True)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"=\x13r|\x8d\xaen\xef\xe4")


def test_11():
    var_76 = 5
    var_99 = calc_.total_score(
        att=var_76, lab=var_76, quiz1=var_76, quiz2=var_76, exam=var_76
    )
    assert var_99 == 25
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_76, credits=var_76, has_violation=())


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-3832.05,
            credits='Буруу оролтCDCИрц 0-10 хоорондC\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n',
            has_violation=None,
        )


def test_13():
    var_51 = calc_.gpa(scores=(False,))
    assert var_51 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=[-2189.66, 3.0, "h"])


def test_14():
    var_0 = tuple
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-2189.66, has_violation=var_0)


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"`\x00S\x07_m")


def test_16():
    var_0 = calc_.scholarship(gpa_val=3, credits=True, has_violation=True)
    assert var_0 == 0
    var_38 = bool
    with pytest.raises(ValueError):
        calc_.total_score(att=3.8, lab=-2333.16, quiz1=var_38, quiz2=var_38, exam=var_0)


def test_17():
    var_87 = calc_.scholarship(gpa_val=True, credits=True, has_violation={})
    assert var_87 == 0


def test_18():
    var_0 = calc_.scholarship(gpa_val=3, credits=True, has_violation=True)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=70, quiz2=var_0, exam=var_0)


def test_19():
    var_0 = calc_.scholarship(gpa_val=3, credits=True, has_violation=True)
    assert var_0 == 0
    var_60 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=var_0)
    assert var_60 == 0
    var_71 = float
    var_66 = calc_.scholarship(gpa_val=var_60, credits=var_0, has_violation=var_71)
    assert var_66 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60, lab=var_66, quiz1=var_0, quiz2=var_66, exam=-1267.52
        )


def test_20():
    var_0 = calc_.scholarship(gpa_val=3, credits=True, has_violation=True)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=-911, quiz2=var_0, exam=())


def test_21():
    var_0 = calc_.scholarship(gpa_val=3, credits=True, has_violation=True)
    assert var_0 == 0
    var_60 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=var_0)
    assert var_60 == 0
    var_66 = -26
    calc_.scholarship(gpa_val=True, credits=var_60, has_violation=var_60)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_60, quiz1=var_60, quiz2=var_66, exam=var_60
        )


def test_22():
    var_0 = calc_.scholarship(gpa_val=3, credits=True, has_violation=True)
    assert var_0 == 0
    var_60 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=var_0)
    assert var_60 == 0
    var_66 = 2161
    calc_.scholarship(gpa_val=True, credits=var_60, has_violation=var_60)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_60, quiz1=var_60, quiz2=var_66, exam=var_60
        )


def test_23():
    var_0 = calc_.scholarship(gpa_val=4, credits=2937.45, has_violation=set())
    assert var_0 == 100


def test_24():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation={})
    assert var_0 == 0
    var_65 = calc_.scholarship(gpa_val=3, credits=var_0, has_violation=var_0)
    assert var_65 == 50


def test_25():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation={})
    assert var_0 == 0
    var_65 = calc_.scholarship(gpa_val=3, credits=var_0, has_violation=var_0)
    assert var_65 == 50
    var_79 = 8
    var_90 = 10
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_79, lab=var_79, quiz1=var_90, quiz2=var_90, exam=var_65
        )


def test_26():
    var_76 = 4
    var_101 = calc_.scholarship(gpa_val=var_76, credits=var_76, has_violation={})
    assert var_101 == 50
