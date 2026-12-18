#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores={False, -808.48})


def test_1():
    var_37 = calc_.gpa(scores={True})
    assert var_37 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_2():
    var_13 = calc_.scholarship(gpa_val=2, credits=2, has_violation=None)
    assert var_13 == 0
    var_76 = calc_.total_score(
        att=var_13, lab=var_13, quiz1=True, quiz2=var_13, exam=var_13
    )
    assert var_76 == 1
    var_79 = calc_.total_score(
        att=var_13, lab=var_76, quiz1=True, quiz2=var_76, exam=var_76
    )
    assert var_79 == 4
    var_81 = calc_.scholarship(gpa_val=var_79, credits=1304, has_violation=var_13)
    assert var_81 == 100


def test_3():
    var_33 = calc_.letter_grade(score=False)
    assert var_33 == "F"


def test_4():
    var_13 = calc_.scholarship(gpa_val=2, credits=2, has_violation=None)
    assert var_13 == 0
    var_69 = calc_.total_score(
        att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=var_13
    )
    assert var_69 == 0


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"~]\xda\xcej\x90\xa8\x85N\xf9\xe2g\xfa\xeb\xd4>{\xc6\xbf")


def test_7():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1548,
            lab=True,
            quiz1=hash,
            quiz2=lambda *args, **kwargs: ",3#\twxe\x0b'r_Pu>$\x0cF-",
            exam=abs,
        )


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"C\xe6N\xd7\xdfX2t\x1f)\xb4y\x93w")


@pytest.mark.xfail(strict=True)
def test_9():
    var_8 = calc_.letter_grade(score=90)
    assert var_8 == "A"
    var_12 = lambda *args, **kwargs: "W;R0]]m:Gxgjb'Y) @B"
    calc_.total_score(
        att=False,
        lab=var_12,
        quiz1=var_12,
        quiz2=None,
        exam=complex(-663.314364, -1423.3),
    )


def test_10():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=-2388,
            quiz1={-1594, "%}S\r&Ufp3WsKDKh", "?"},
            quiz2="",
            exam=b"V\xf4\xfa\xbaE.\x16O\x8a\x0f0]\x0e{\x97E\x855",
        )


def test_11():
    var_66 = calc_.scholarship(gpa_val=True, credits=900.5, has_violation=False)
    assert var_66 == 0


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=3017, credits=167.1, has_violation=b"\xd5\xde\x8e8\xb5{\xe6\x89\xbb"
        )


def test_13():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1356.7,
            lab=1022.45,
            quiz1=[-712, "u}m)~zBttcHG`I0x$"],
            quiz2=complex(-257.6, -510.109405),
            exam=lambda *args, **kwargs: 4091,
        )


def test_14():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3,
            lab=846,
            quiz1=b"\x8d\x8f\x9e:\xb0\xe4\x8d\xee\x86\x94\xe6_T\x0e+F=",
            quiz2=complex(309.408, -1504.7106102),
            exam=complex(103.4442, -2523.356279),
        )


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"3M6\x80\xef\xaf\x88\xc2\xf2EF\x95\xcf")


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"1W\xf0^\x9dW\xc5\xc7\xcax\xd5\x01\xdaU\xe3t\xf4\xd2f")


def test_17():
    var_13 = calc_.scholarship(gpa_val=False, credits=True, has_violation=True)
    assert var_13 == 0
    var_19 = calc_.scholarship(gpa_val=var_13, credits=var_13, has_violation=var_13)
    assert var_19 == 0


def test_18():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1723.63, credits=bool, has_violation=("TQJOWfr", False)
        )


def test_19():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=False, credits=-3808.39, has_violation=complex(-361.0, 266.985)
        )


def test_20():
    var_13 = calc_.scholarship(gpa_val=False, credits=True, has_violation=True)
    assert var_13 == 0
    var_35 = calc_.total_score
    var_43 = calc_.scholarship(gpa_val=True, credits=var_13, has_violation=var_13)
    assert var_43 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=2, lab=var_43, quiz1=-96.38, quiz2=-1229.77, exam=var_35)


def test_21():
    var_13 = calc_.scholarship(gpa_val=False, credits=True, has_violation=True)
    assert var_13 == 0
    var_43 = calc_.scholarship(gpa_val=True, credits=var_13, has_violation=var_13)
    assert var_43 == 0
    var_53 = calc_.total_score(
        att=var_43, lab=var_13, quiz1=True, quiz2=var_43, exam=var_43
    )
    assert var_53 == 1
    with pytest.raises(ValueError):
        calc_.total_score(att=var_53, lab=var_53, quiz1=36, quiz2=1437, exam=var_13)


def test_22():
    var_13 = calc_.scholarship(gpa_val=False, credits=True, has_violation=True)
    assert var_13 == 0
    var_43 = calc_.scholarship(gpa_val=True, credits=var_13, has_violation=var_13)
    assert var_43 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_43, lab=var_13, quiz1=True, quiz2=738.88, exam=var_43)


def test_23():
    var_13 = calc_.scholarship(gpa_val=2, credits=2, has_violation=None)
    assert var_13 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=-1686
        )


def test_24():
    var_13 = calc_.scholarship(gpa_val=2, credits=2, has_violation=None)
    assert var_13 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_13,
            lab=var_13,
            quiz1=var_13,
            quiz2=-138,
            exam=lambda *args, **kwargs: False,
        )


def test_25():
    var_13 = calc_.scholarship(gpa_val=3, credits=False, has_violation={})
    assert var_13 == 50


def test_26():
    var_93 = calc_.scholarship(gpa_val=3.4, credits=2829.9, has_violation=False)
    assert var_93 == 70


def test_27():
    var_13 = calc_.scholarship(gpa_val=2, credits=2, has_violation=None)
    assert var_13 == 0
    var_76 = calc_.total_score(
        att=var_13, lab=var_13, quiz1=True, quiz2=var_13, exam=var_13
    )
    assert var_76 == 1
    var_79 = calc_.total_score(
        att=var_13, lab=var_76, quiz1=True, quiz2=var_76, exam=var_76
    )
    assert var_79 == 4
    var_81 = calc_.scholarship(gpa_val=var_79, credits=True, has_violation=set())
    assert var_81 == 50


def test_28():
    var_13 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=3416.7
        )
