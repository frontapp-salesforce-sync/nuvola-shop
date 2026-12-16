from datetime import date, datetime

import pytest

from exports import export_row, format_order_date


def test_day_comes_first():
    assert format_order_date(date(2026, 12, 3)) == "03/12/2026"


def test_datetime_keeps_only_the_date():
    assert format_order_date(datetime(2026, 1, 9, 22, 45)) == "09/01/2026"


def test_missing_date_is_blank():
    assert format_order_date(None) == ""


def test_rejects_text():
    with pytest.raises(TypeError):
        format_order_date("2026-12-03")


def test_export_row():
    order = {"number": "NUV-1042", "placed_at": date(2026, 12, 3), "total": 59.9}
    assert export_row(order) == ["NUV-1042", "03/12/2026", "59.90"]
