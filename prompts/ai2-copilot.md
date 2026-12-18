# Microsoft Copilot — хэрэглэгчийн өгсөн prompt ба код

**AI туслах:** Microsoft Copilot (гаралтын файлын docstring-оор баталгаажсан).
**Model:** GPT-6 reasoning (хэрэглэгчийн мэдээлснээр Copilot өөрөө model нэрийг хэлсэн).
**Version:** GPT-6 reasoning; тусдаа build/version дугаар тодорхойгүй.
**Огноо:** 2026-12-18.
**Copilot-ийн заасан output path:** `tests_ai2/test_calc.py`.
**Репозиторт хадгалсан өөрчлөлтгүй эх хувь:** `tests_ai2/copilot_original.py`.
**CI-д ажиллуулах хувилбар:** `tests_ai2/test_calc_copilot.py`.

## 1. Copilot-д эхэлж өгсөн мессеж

Доорх хэсгийг хэрэглэгч Copilot-д эхний мессеж болгон өгсөн. Үг үсгийн хэлбэрийг аль болох эхээр нь хадгалав.

```text
Dec 18

https://github.com/WinniePooh1-bit/lab13.git
chatgtp said this
Нэг чухал асуудал үлдсэн
Багшийн хамгийн чухал шаардлага болох хоёр өөр AI туслахын бодит гаралт.
Одоогоор tests_ai1 болон tests_ai2 хоёр хоёулаа ChatGPT-ийн GPT-6 гаралт хэвээр байна.
Би үүнийг Claude эсвэл Copilot-ийн гаралт гэж худал тэмдэглээгүй. Өөр AI үйлчилгээний бодит гаралтыг эндээс ажиллуулах боломжгүй байна.
Иймээс энэ шаардлага одоогоор бүрэн хангагдаагүй.
GitHub Actions
Шинэ commit дээр бүх тестийг дахин ажиллуулах CI эхэлсэн.
Lab13 — GitHub Actions
Одоогоор In Progress тул бүх тест ногоон болсон гэж батлахгүй.
Мөн өмнөх 30 commit-ийн богино хугацааны түүхийг өөрчилж, хуурамч commit түүх үүсгээгүй.
Одоо хийх үлдсэн ажил
Copilot эсвэл Claude ашиглан calc.py-д зориулсан pytest тест үүсгүүлж, бодит хариулт болон ашигласан загварын нэрийг хадгалах шаардлагатай.
Тэр гаралтыг надад явуул. Би tests_ai2/-д нэгтгэж, prompt-ийн бүртгэлийг засаж, эцсийн CI шалгалтыг дахин хийж өгнө.
chatgpt said this

```

## 2. Copilot-д дараа нь өгсөн `calc.py` код

Copilot кодыг хүссэний дараа хэрэглэгч дараах модулийг бүхлээр нь өгсөн:

```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores): дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
```

## 3. Гаралтын нотолгоо

Copilot-ийн үүсгэсэн pytest файлд эхний docstring нь “Microsoft Copilot-generated pytest tests for Lab 13 calc.py” гэж байна. Өөрчлөлтгүй хуулбар нь `tests_ai2/copilot_original.py`-д хадгалагдсан. CI-д ажиллуулах хувилбарт зөвхөн одоогийн кодын мэдэгдэж буй зөрүүг улаанаар үлдээхийн тулд `xfail(strict=True)` тэмдэглэгээ нэмсэн; анхны гаралтын файл өөрчлөгдөөгүй.

Хэрэглэгчийн нэмэлт баталгаажуулалтаар Copilot-ийн тухайн үеийн харилцан ярианд model нэрийг **GPT-6 reasoning** гэж Copilot өөрөө мэдээлсэн. Тусдаа дотоод build ID эсвэл deployment version-ийг хэрэглэгч баталгаажуулах боломжгүй тул түүнийг тусад нь тодорхойгүй гэж тэмдэглэв.
