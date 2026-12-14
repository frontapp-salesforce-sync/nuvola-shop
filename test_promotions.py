from datetime import date
from decimal import Decimal

import pytest

from promotions import PromoCode, apply_code, is_valid

NOEL25 = PromoCode("NOEL25", 25, date(2026, 12, 1), date(2026, 12, 16), Decimal("50"))


def test_code_works_during_the_campaign():
    assert is_valid(NOEL25, date(2026, 12, 10))


def test_code_does_not_work_before_the_campaign():
    assert not is_valid(NOEL25, date(2026, 11, 30))


def test_discount_is_applied():
    assert apply_code(NOEL25, Decimal("80.00"), date(2026, 12, 10)) == Decimal("60.00")


def test_minimum_order_is_required():
    with pytest.raises(ValueError):
        apply_code(NOEL25, Decimal("40.00"), date(2026, 12, 10))
