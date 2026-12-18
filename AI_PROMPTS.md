# AI тест үүсгэх prompt болон гаралтын бүртгэл

Энэ лабораторийн AI тестийн эцсийн хувилбарт ChatGPT болон Microsoft Copilot гэсэн хоёр өөр туслахын бодит гаралтыг ашиглав. Copilot-ийн model нэр болон огноог хэрэглэгч Copilot-ийн бодит харилцан ярианаас дамжуулсан; дотоод build ID-г таамаглан зохиогоогүй.

## AI 1 — ChatGPT

- AI туслах: ChatGPT
- Загвар: GPT-6
- Prompt-ийн бүртгэсэн огноо: 2026-12-18
- Файлууд: `tests_ai1/test_calc_ai1.py`, `tests_ai1/test_coverage_iteration.py`
- Prompt-ийн дэлгэрэнгүй: `prompts/ai1-chatgpt.md`

### Ашигласан prompt

```text
calc.py файлыг бүтнээр нь унш. Docstring дахь спецификаци нь oracle бөгөөд кодод санаатай суулгасан алдаа байж болно. Функц бүрт pytest тест бич: энгийн зөв оролт, доод/дээд зааг, заагаас нэг алхам давсан оролт, алдааны гэрээ. total_score-ийн lab оноо 0–40 байх ёстой гэдгийг тусад нь шалгаж, хүчингүй мужийг -5..60 хүрээнд бодож үз. Кодыг өөрөө засахгүй; тестийн хүлээлтийг docstring-той нийцүүл.
```

Coverage-ийн дараагийн давталтын prompt нь `prompts/coverage-feedback-chatgpt.md` файлд байна. Үүний үр дүнд нэмсэн тестүүд `tests_ai1/test_coverage_iteration.py`-д хадгалагдсан.

## AI 2 — Microsoft Copilot

- AI туслах: Microsoft Copilot.
- Загвар: **GPT-6 reasoning** (хэрэглэгчийн мэдээлснээр Copilot өөрөө загварын нэрийг мэдээлсэн).
- Version: GPT-6 reasoning; тусдаа build/version дугаар тодорхойгүй.
- Огноо: **2026-12-18**.
- Copilot-ийн заасан output path: `tests_ai2/test_calc.py`.
- Өөрчлөлтгүй гаралт: `tests_ai2/copilot_original.py`.
- Ажиллуулах хувилбар: `tests_ai2/test_calc_copilot.py`.
- Гаралтын баталгаа: эх файлын docstring-д Microsoft Copilot-generated pytest tests гэж бичсэн.

### Copilot-д өгсөн prompt ба код

Хэрэглэгчийн дамжуулсан мессеж болон `calc.py` эх кодыг `prompts/ai2-copilot.md` файлд үгчлэн хадгалсан. Уг prompt нь өмнөх ChatGPT-ийн тайлбар, хоёр дахь AI туслах шаардлагатай тухай контекст, GitHub репозиторын холбоосыг агуулж байсан. Үүний дараа Copilot `calc.py`-г хүсэж, хэрэглэгч эх модулийг бүтнээр нь өгсөн. Хэрэглэгчийн мэдээлснээр Copilot-ийн харилцан ярианд model нэрийг **GPT-6 reasoning** гэж Copilot өөрөө мэдээлсэн. Тусдаа Microsoft build ID эсвэл deployment version тодорхойгүй.

## Гарал үүслийн тайлбар

Өмнөх хувилбарт хоёр дахь prompt-оор ChatGPT-ээс үүсгэсэн тест байв. Багшийн шаардлагад хоёр өөр туслах хэрэгтэй тул хэрэглэгчийн дараа өгсөн Microsoft Copilot-ийн бодит гаралтыг `tests_ai2/`-д оруулж, өмнөх ChatGPT-ийн хоёр дахь багцыг идэвхтэй AI 2 тестээс сольсон. Copilot-ийн бодит prompt, түүнд өгсөн эх код, model нэрийн талаарх хэрэглэгчийн дамжуулсан Copilot-ийн мэдэгдлийг бүртгэсэн. GPT-6 reasoning гэх нэр нь Copilot-ийн өөрийн мэдээлэл гэдгийг тодорхой тэмдэглэсэн; Microsoft-ийн тусдаа build ID баталгаажаагүй.
