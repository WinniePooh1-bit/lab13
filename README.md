# Лабораторийн ажил №13 — Автомат тест үүсгэлт

**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест  
**Оюутан:** М.Наранбат  
**Оюутны код:** B242270801  
**Бай модуль:** `calc.py` — тэтгэлэг болон хичээлийн онооны тооцоолол

## Ажлын зорилго

Энэ лабораторид нэг модулийг Pynguin, Hypothesis болон хоёр өөр AI туслахын pytest тестээр шалгасан. `calc.py`-ийн docstring-ийг зөв зан төлөвийн эх сурвалж болгосон. Кодод санаатай суулгасан зөрүү бий: docstring лабораторийн оноог 0–40 гэж заасан боловч `calc.py:62` дээр хэрэгжүүлэлт 0–50 хүртэл зөвшөөрдөг.

## Орчин ба ажиллуулах заавар

Эхний `calc.py` болон `requirements.txt` хувилбар `starter/` хавтаст хадгалагдсан. Локал орчинд:

```bash
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux бол:
# source .venv/bin/activate

pip install -r requirements.txt
```

Pynguin кодыг бодитоор ажиллуулдаг тул генерацийн өмнө `PYNGUIN_DANGER_AWARE=1` тохируулсан. GitHub Actions нь тест бүрийн лог болон coverage JSON-ийг `results/` дотор хадгалдаг.

## A. Pynguin — хайлтад суурилсан үүсгэлт

Ашигласан команд:

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 120
pytest tests_pynguin -q --cov=calc --cov-branch
```

Энэ ажиллуулалтын Pynguin багц өндөр line/branch coverage хүрсэн ч нууц алдааг илрүүлээгүй. Coverage нь мөр, салаа ажилласныг харуулдаг болохоос тестийн хүлээлт спецификацитай зөв эсэхийг баталдаггүй.

### Үүсгэсэн тестүүдээс хийсэн ажиглалт

1. `tests_pynguin/test_calc.py::test_1` нь `scholarship(gpa_val=2, credits=3, has_violation=None)` гэж дуудаж, 0 гарахыг шалгадаг. Бага GPA, кредитийн үед тэтгэлэг олгохгүй гэдгийг баталж байгаа боловч `None` нь docstring-д заасан boolean оролтын жишээ биш.
2. `test_8` нь ижил scholarship үр дүнг шалгасны дараа `total_score(0, 0, 0, 0, 0) == 0` гэдгийг баталдаг. Энэ нь доод хязгаарын энгийн тохиолдол; lab=40 ба lab=41-ийн заагийг шалгадаггүй.
3. `test_23` нь нэг дуудлагаар бүх оноог ойролцоогоор 9.997 өгч, нийлбэр 49.987 орчим болохыг assert хийдэг. Дараагийн дуудлагад `exam=49.987` өгсөн тул `ValueError` нь шалгалтын 30 онооны хязгаараас үүсэж болно. Иймээс энэ тест lab онооны 40/41 заагийг тусгаарлан шалгахгүй.

Эдгээр жишээнээс харахад Pynguin одоогийн кодын зан төлөвийг сайн хамарсан боловч docstring дахь шаардлагатай харьцуулсан boundary тест үүсгээгүй. Тиймээс 100 хувийн хамралттай байх нь нууц алдааг заавал олно гэсэн үг биш.

## B. Hypothesis — шинж чанарт суурилсан тест

`tests_hypothesis/test_properties.py`-д мужийн шалгалт, гаралтын инвариант, алдааны гэрээ, метаморф шинж болон сахилгын зөрчлийн нөхцөл зэрэг зургаагаас олон property бий. Lab онооны property нь docstring-ийн 0–40 мужаас гадуурх утгуудыг шалгадаг. Hypothesis анхны ажиллуулалтад `lab=41` гэсэн эсрэг жишээг shrink хийж олсон.

Тестийг устгаагүй. Одоогоор `pytest.mark.xfail(strict=True)`-ээр тэмдэглэж, шалтгаанд `SPEC_MISMATCH_XFAIL` маркер оруулсан. `strict=True` тул хэрэгжүүлэлтийг хожим засахад тест PASS болбол XPASS гэж алдаа гаргана. Ингэснээр кодын зөрүү арилсан эсэхийг CI илрүүлнэ.

## C. LLM — хоёр өөр AI туслахын тест

### AI 1 — ChatGPT

- Туслах: ChatGPT
- Загвар: GPT-6
- Бүртгэсэн prompt-ийн огноо: 2026-12-18
- Prompt ба гаралтын тэмдэглэл: `AI_PROMPTS.md`, `prompts/ai1-chatgpt.md`
- Тестүүд: `tests_ai1/test_calc_ai1.py`, `tests_ai1/test_coverage_iteration.py`

ChatGPT-ийн эхний тестийн багцад lab=41, 45, 50 гэсэн утгуудыг хүлээн зөвшөөрөхгүй байх ёстой гэж шалгасан. Эдгээр нь хэрэгжүүлэлтийн зөрүүг илрүүлсэн тул устгалгүй `xfail(strict=True)` болгож хадгалсан.

### AI 2 — Microsoft Copilot

- Туслах: Microsoft Copilot.
- Model: **GPT-6 reasoning** (хэрэглэгчийн мэдээлснээр Copilot өөрөө model нэрийг мэдээлсэн).
- Version: GPT-6 reasoning; тусдаа build/version дугаар тодорхойгүй.
- Огноо: 2026-12-18.
- Copilot-ийн анхны output нэр: `tests_ai2/test_calc.py`.
- Өөрчлөлтгүй эх хувь: `tests_ai2/copilot_original.py`.
- CI-д ажиллуулах хувилбар: `tests_ai2/test_calc_copilot.py`.
- Prompt болон `calc.py` эх код: `prompts/ai2-copilot.md` файлд хадгалсан.

Copilot-ийн өгсөн тестүүд функцүүдийн boundary болон алдааны нөхцөлийг хамарсан. `total_score` хэсэгт lab=40.01, 41, 50 тохиолдол ValueError өгөх ёстой гэж шалгасан. Мөн `lab=41` үед нийт 101 оноо гарах тул 100-аас хэтрэхгүй байх шалгалт алдааг барьсан. Эдгээр дөрвөн тохиолдлыг `xfail(strict=True)` болгон хадгалсан; харин анхны Copilot гаралтыг `copilot_original.py` файлд өөрчлөлтгүй тусад нь хадгалсан.

Ингэснээр ChatGPT болон Microsoft Copilot гэсэн хоёр өөр AI туслахын бодит гаралт репозиторт байна. Copilot-ийн model нь хэрэглэгчийн мэдээлснээр GPT-6 reasoning бөгөөд энэ нэрийг Copilot өөрөө харилцан яриандаа мэдээлсэн. Тусдаа дотоод build ID эсвэл deployment version баталгаажаагүй тул Version талбарт энэ хязгаарлалтыг тэмдэглэв.

## Унасан тестүүдийн шийдвэрийн хүснэгт

Анхны улаан үр дүнгүүд нэг үндсэн шалтгаантай: `calc.py:62` дээр lab-ийн дээд хязгаарыг 50 гэж шалгасан боловч docstring 40 гэж заасан. Copilot-ийн багцад lab=40.01, 41, 50 утгууд болон lab=41 үед нийт оноо 100-аас хэтрэх тохиолдол нэмэгдсэн.

| Тест | Алдааны мөр | AI буруу юу, код буруу юу? | Авсан арга хэмжээ |
|---|---|---|---|
| Hypothesis: `test_total_score_rejects_lab_values_outside_the_documented_range`, shrink `lab=41` | `calc.py:62` | Код буруу | Устгаагүй, `xfail(strict=True)` болгосон. |
| ChatGPT: `test_total_score_rejects_lab_above_forty[41]` | `calc.py:62` | Код буруу | Устгаагүй, `xfail(strict=True)` болгосон. |
| ChatGPT: `test_total_score_rejects_lab_above_forty[45]` | `calc.py:62` | Код буруу | Устгаагүй, `xfail(strict=True)` болгосон. |
| ChatGPT: `test_total_score_rejects_lab_above_forty[50]` | `calc.py:62` | Код буруу | Устгаагүй, `xfail(strict=True)` болгосон. |
| Copilot: `test_total_score_invalid_components[(0, 40.01, 0, 0, 0)]` | `calc.py:62` | Код буруу | `xfail(strict=True)` болгосон. |
| Copilot: `test_total_score_invalid_components[(0, 41, 0, 0, 0)]` | `calc.py:62` | Код буруу | `xfail(strict=True)` болгосон. |
| Copilot: `test_total_score_invalid_components[(0, 50, 0, 0, 0)]` | `calc.py:62` | Код буруу | `xfail(strict=True)` болгосон. |
| Copilot: `test_total_score_never_exceeds_100` | `calc.py:62` | Код буруу | `xfail(strict=True)` болгосон. |

`calc.py`-г зориуд засаж алдааг арилгаагүй. Энэ лабораторид зорилго нь автомат аргуудын илрүүлэлтийг харуулах учраас тестүүдийг хэвээр хадгалсан.

## Аргуудын хамралт ба үр дүн

Доорх хүснэгтийг `scripts/collect_results.py` нь GitHub Actions run-ийн JSON болон pytest логуудаас автоматаар шинэчилнэ. `SPEC_MISMATCH_XFAIL` маркер нь нууц зөрүүг олсон тестийг ялгаж харуулдаг; Pynguin-ийн энэ алдаатай холбоогүй xfail-уудыг нууц алдаа олсон гэж тооцохгүй.

<!-- COVERAGE_TABLE_START -->
| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? | Тестийн үр дүн |
|---|---:|---:|---|---|
| Pynguin | 100.0% | 100.0% | Үгүй | 28 passed, 1 xfailed in 0.73s |
| Hypothesis | 92.3% | 90.0% | Тийм | 9 passed, 1 xfailed in 1.75s |
| AI 1 — ChatGPT | 100.0% | 100.0% | Тийм | 35 passed, 3 xfailed in 0.22s |
| AI 2 — Microsoft Copilot | 100.0% | 100.0% | Тийм | 38 passed, 4 xfailed in 0.23s |
<!-- COVERAGE_TABLE_END -->

## Дүгнэлт

Pynguin нь олон замыг автоматаар ажиллуулж coverage-ийг өсгөсөн боловч шаардлагын дагуу зөв assert хийхгүй бол нууц алдааг олохгүй байж болно. Hypothesis өргөн муж шалгаж `lab=41` гэсэн жижиг эсрэг жишээг олсон. ChatGPT болон Copilot-ийн тестүүд ч docstring-ийг oracle болгосноор lab-ийн зөвшөөрөгдөх хязгаараас давсан утгуудыг барьсан. Харин `xfail(strict=True)` нь кодыг зассан гэсэн үг биш; одоогийн зөрүүг CI-д ил тод хадгалж байгаа арга юм. Coverage, property-based тест, LLM-ийн тест болон хүний шаардлагын хяналтыг хамтад нь ашиглах нь илүү найдвартай.

## Commit түүхийн тухай

Эхний ажлын commit түүхийг өөрчилж, цагийн мэдээллийг хуурамчаар дахин бичээгүй. Өмнө нь олон commit богино хугацаанд үүссэн түүх репозиторт хэвээр байгаа; энэ засвар нь бодит Copilot гаралтыг нэмсэн тусдаа commit байна.

## Дахин ажиллуулах

```bash
export PYNGUIN_DANGER_AWARE=1
pytest tests_pynguin -q --cov=calc --cov-branch
pytest tests_hypothesis -q --cov=calc --cov-branch
pytest tests_ai1 -q --cov=calc --cov-branch
pytest tests_ai2 -q --cov=calc --cov-branch
```

Ажиллуулалтын бүтэн лог болон coverage JSON файлууд `results/` хавтаст хадгалагдана.
