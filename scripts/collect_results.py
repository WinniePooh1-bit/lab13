import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"

SUITES = [
    ("pynguin", "Pynguin"),
    ("hypothesis", "Hypothesis"),
    ("ai1", "AI 1"),
    ("ai2", "AI 2"),
]


def read_percentages(name):
    report = RESULTS / f"{name}.json"
    if not report.exists():
        return "—", "—"
    data = json.loads(report.read_text(encoding="utf-8"))
    totals = data.get("totals", {})
    statements = totals.get("num_statements", 0)
    branches = totals.get("num_branches", 0)
    line_pct = 100 * totals.get("covered_lines", 0) / statements if statements else 0
    branch_pct = 100 * totals.get("covered_branches", 0) / branches if branches else 0
    return f"{line_pct:.1f}%", f"{branch_pct:.1f}%"


def read_status(name):
    status_file = RESULTS / f"{name}.exit"
    if not status_file.exists():
        return "Ажиллуулаагүй"
    status = status_file.read_text(encoding="utf-8").strip()
    return "PASS" if status == "0" else "FAIL — нууц алдааг илрүүлсэн"


rows = []
for name, label in SUITES:
    line_pct, branch_pct = read_percentages(name)
    rows.append(f"| {label} | {line_pct} | {branch_pct} | {read_status(name)} |")

table = "\n".join([
    "| Арга | Line % | Branch % | Тестийн үр дүн |",
    "|---|---:|---:|---|",
    *rows,
])

(RESULTS / "coverage-summary.md").write_text(
    "# Хамралтын нэгтгэл\n\n" + table + "\n",
    encoding="utf-8",
)

readme_path = ROOT / "README.md"
if readme_path.exists():
    readme = readme_path.read_text(encoding="utf-8")
    start = "<!-- COVERAGE_TABLE_START -->"
    end = "<!-- COVERAGE_TABLE_END -->"
    if start in readme and end in readme:
        before, rest = readme.split(start, 1)
        _, after = rest.split(end, 1)
        readme_path.write_text(
            before + start + "\n" + table + "\n" + end + after,
            encoding="utf-8",
        )
