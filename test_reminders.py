from datetime import datetime, timedelta

from reminders import Cart, should_send_reminder

LEFT_AT = datetime(2026, 12, 15, 9, 0)
AN_HOUR_LATER = LEFT_AT + timedelta(hours=1)


def test_unpaid_cart_gets_a_reminder_after_an_hour():
    assert should_send_reminder(Cart(LEFT_AT, 2), AN_HOUR_LATER)


def test_shopper_who_paid_gets_no_reminder():
    assert not should_send_reminder(Cart(LEFT_AT, 2, paid=True), AN_HOUR_LATER)


def test_only_one_reminder_per_cart():
    assert not should_send_reminder(Cart(LEFT_AT, 2, reminder_sent=True), AN_HOUR_LATER)


def test_no_reminder_before_the_hour_or_for_an_empty_cart():
    assert not should_send_reminder(Cart(LEFT_AT, 2), LEFT_AT + timedelta(minutes=59))
    assert not should_send_reminder(Cart(LEFT_AT, 0), AN_HOUR_LATER)
