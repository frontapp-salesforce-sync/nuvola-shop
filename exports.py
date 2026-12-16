"""Order export helpers."""

from datetime import date, datetime


def format_order_date(value):
    """Return an order date as day/month/year, for example 03/12/2026."""
    if value is None:
        return ""
    if isinstance(value, datetime):
        value = value.date()
    if not isinstance(value, date):
        raise TypeError("value must be a date or a datetime")
    return value.strftime("%d/%m/%Y")


def export_row(order):
    """Build one CSV row for an order dictionary."""
    return [
        order["number"],
        format_order_date(order.get("placed_at")),
        f'{order["total"]:.2f}',
    ]
