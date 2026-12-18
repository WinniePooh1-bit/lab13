# Унасан тестүүдийн шийдвэрийн бүртгэл

Тестүүдийг анхны нөхцөлд ажиллуулахад `calc.py:62`-той холбоотой lab онооны дээд хязгаарын зөрүү илэрсэн. Docstring lab=0–40 гэж заасан боловч код `lab > 50` гэж шалгадаг. Иймээс 40.01–50 мужийн утгууд `ValueError` үүсгэхгүй.

| Тест | Алдааны мөр | Ангилал | Хийсэн зүйл |
|---|---|---|---|
| Hypothesis: `test_total_score_rejects_lab_values_outside_the_documented_range`, shrink=`lab=41` | `calc.py:62` | Кодын алдаа | Тестийг хадгалж `xfail(strict=True)` болгосон. |
| ChatGPT: `test_total_score_rejects_lab_above_forty[41]` | `calc.py:62` | Кодын алдаа | Устгаагүй, `xfail(strict=True)` болгосон. |
| ChatGPT: `test_total_score_rejects_lab_above_forty[45]` | `calc.py:62` | Кодын алдаа | Устгаагүй, `xfail(strict=True)` болгосон. |
| ChatGPT: `test_total_score_rejects_lab_above_forty[50]` | `calc.py:62` | Кодын алдаа | Устгаагүй, `xfail(strict=True)` болгосон. |
| Copilot: `test_total_score_invalid_components[(0, 40.01, 0, 0, 0)]` | `calc.py:62` | Кодын алдаа | `xfail(strict=True)` болгосон. |
| Copilot: `test_total_score_invalid_components[(0, 41, 0, 0, 0)]` | `calc.py:62` | Кодын алдаа | `xfail(strict=True)` болгосон. |
| Copilot: `test_total_score_invalid_components[(0, 50, 0, 0, 0)]` | `calc.py:62` | Кодын алдаа | `xfail(strict=True)` болгосон. |
| Copilot: `test_total_score_never_exceeds_100` | `calc.py:62` | Кодын алдаа | `lab=41` үед функц 101 буцаадаг тул `xfail(strict=True)` болгосон. |

Эдгээр унасан тестүүдийг устгаагүй. `calc.py`-г зориуд зассангүй, учир нь зорилго нь автомат тест үүсгэх аргууд нууц зөрүүг олж чадаж байгаа эсэхийг үзүүлэх юм.

## AI-ийн буруу хүлээлтийн түүхэн жишээ

Өмнөх, одоо идэвхтэй AI 2 багцаас сольсон ChatGPT-ийн ноорогт `scholarship(4.0, 30, False)`-ийн үр дүнг 0 гэж буруу таамагласан. Docstring-ийн дагуу GPA >= 3.8 болон credits >= 15 тул зөв үр дүн 100. Энэ нь кодын алдаа биш, AI-аас үүссэн тестийн буруу хүлээлт байсан. Одоогийн Copilot багцад энэ тест байхгүй бөгөөд энэ түүхэн тэмдэглэл нь `results/ai-review-notes.md`-д мөн хадгалагдсан.

`xfail(strict=True)` нь согогийг зассан гэсэн үг биш. Хэрэв `calc.py`-ийн шалгалтыг хожим засаж, эдгээр тест PASS болбол XPASS нь гэнэтийн төлөв өөрчлөлтийг CI-д илрүүлнэ.
