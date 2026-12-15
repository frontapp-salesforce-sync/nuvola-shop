from datetime import date, datetime

from delivery import dispatch_day, estimated_delivery

# Monday 14 December 2026 to Tuesday 22 December 2026


def test_morning_order_ships_the_same_day():
    assert estimated_delivery(datetime(2026, 12, 14, 10, 0), 2) == date(2026, 12, 16)


def test_evening_order_is_only_one_day_later():
    assert dispatch_day(datetime(2026, 12, 14, 19, 0)) == date(2026, 12, 15)
    assert estimated_delivery(datetime(2026, 12, 14, 19, 0), 2) == date(2026, 12, 17)


def test_the_cutoff_itself_counts_as_evening():
    assert dispatch_day(datetime(2026, 12, 14, 18, 0)) == date(2026, 12, 15)


def test_friday_evening_and_weekend_orders_ship_on_monday():
    assert dispatch_day(datetime(2026, 12, 18, 19, 0)) == date(2026, 12, 21)
    assert dispatch_day(datetime(2026, 12, 19, 10, 0)) == date(2026, 12, 21)
    assert estimated_delivery(datetime(2026, 12, 19, 10, 0), 1) == date(2026, 12, 22)
