"""Abandoned-cart reminders for Nuvola shops (fictional demo)."""
from dataclasses import dataclass
from datetime import datetime, timedelta

REMINDER_DELAY = timedelta(hours=1)


@dataclass
class Cart:
    updated_at: datetime
    item_count: int
    paid: bool = False
    reminder_sent: bool = False


def should_send_reminder(cart: Cart, now: datetime) -> bool:
    """Remind a shopper once, an hour after they left products in a cart they haven't paid for."""
    return (
        not cart.paid
        and not cart.reminder_sent
        and cart.item_count > 0
        and now - cart.updated_at >= REMINDER_DELAY
    )
