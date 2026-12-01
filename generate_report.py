from pathlib import Path
from src.grades import build_report_html

grades = [5, 4, 3, 2, 5, 4, 3]
html = build_report_html(grades)
out = Path("public")
out.mkdir(exist_ok=True)
(out / "index.html").write_text(html, encoding="utf-8")
print("Report written to public/index.html")