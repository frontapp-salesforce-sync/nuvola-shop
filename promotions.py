"""Promo codes for Nuvola's online-shop platform (fictional demo)."""
from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal


@dataclass
class PromoCode:
    code: str
    percent_off: int
    valid_from: date
    valid_until: date  # last day the code can be used
    min_order: Decimal = Decimal("0")


def is_valid(promo: PromoCode, on: date) -> bool:
    """A code works from its first day to its last day, both included."""
    return promo.valid_from <= on <= promo.valid_until


def apply_code(promo: PromoCode, order_total: Decimal, on: date) -> Decimal:
    """Return the order total after the discount, or raise ValueError if the code can't be used."""
    if not is_valid(promo, on):
        raise ValueError(f"Code {promo.code} is not valid on {on.isoformat()}")
    if order_total < promo.min_order:
        raise ValueError(f"Code {promo.code} needs an order of at least {promo.min_order}")
    discount = (order_total * promo.percent_off / Decimal(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return order_total - discount
