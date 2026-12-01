from statistics import mean, median
from typing import List


def average(grades: List[float]) -> float:
    if not grades:
        raise ValueError("grades must not be empty")
    return mean(grades)


def median_grade(grades: List[float]) -> float:
    if not grades:
        raise ValueError("grades must not be empty")
    return float(median(grades))


def fail_ratio(grades: List[float], fail_below: float = 3.0) -> float:
    if not grades:
        raise ValueError("grades must not be empty")
    fails = sum(1 for g in grades if g < fail_below)
    return fails / len(grades)


def build_report_html(grades: List[float], fail_below: float = 3.0) -> str:
    avg = average(grades)
    med = median_grade(grades)
    ratio = fail_ratio(grades, fail_below)
    return f"""<!doctype html>
<html lang="ru"><meta charset="utf-8">
<title>Отчёт по оценкам</title>
<body>
<h1>Статистика оценок группы</h1>
<p>Среднее: {avg:.2f}</p>
<p>Медиана: {med:.2f}</p>
<p>Доля неудов (&lt; {fail_below}): {ratio:.0%}</p>
</body></html>
"""