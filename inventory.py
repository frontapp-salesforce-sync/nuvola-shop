"""Stock levels for Nuvola shops (fictional demo)."""


def record_order(stock: dict[str, int], order: dict[str, int]) -> dict[str, int]:
    """Return the stock levels after an order: each product goes down by the quantity ordered.

    Raise ValueError, and change nothing, if a product isn't stocked or there isn't enough of it.
    """
    for sku, quantity in order.items():
        if quantity <= 0:
            raise ValueError(f"Quantity for {sku} must be at least 1")
        if stock.get(sku, 0) < quantity:
            raise ValueError(f"Not enough {sku} in stock: {stock.get(sku, 0)} left, {quantity} ordered")
    updated = dict(stock)
    for sku, quantity in order.items():
        updated[sku] -= quantity
    return updated
