"""Delivery date estimates on Nuvola storefronts (fictional demo)."""
from datetime import date, datetime, time, timedelta

CUTOFF = time(18, 0)  # orders placed before 18:00 on a working day leave the warehouse that day


def next_working_day(day: date) -> date:
    """The next day from Monday to Friday."""
    day += timedelta(days=1)
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day


def dispatch_day(placed_at: datetime) -> date:
    """The working day the parcel leaves the warehouse."""
    day = placed_at.date()
    if day.weekday() >= 5 or placed_at.time() >= CUTOFF:
        return next_working_day(day)
    return day


def estimated_delivery(placed_at: datetime, transit_days: int) -> date:
    """The dispatch day plus the carrier's transit time, counted in working days."""
    day = dispatch_day(placed_at)
    for _ in range(transit_days):
        day = next_working_day(day)
    return day
