import pytest
from src.grades import average, median_grade, fail_ratio, build_report_html


def test_average():
    assert average([5, 4, 3]) == 4


def test_median_odd_even():
    assert median_grade([5, 3, 4]) == 4
    assert median_grade([2, 4]) == 3


def test_fail_ratio():
    assert fail_ratio([2, 5, 3, 2], fail_below=3) == 0.5


def test_empty_raises():
    with pytest.raises(ValueError):
        average([])


def test_report_html_contains_values():
    html = build_report_html([5, 2, 4])
    assert "Среднее" in html
    assert "Медиана" in html