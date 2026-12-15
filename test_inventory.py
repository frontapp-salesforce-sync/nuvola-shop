import pytest

from inventory import record_order


def test_stock_goes_down_after_an_order():
    stock = {"MUG-01": 10, "TOTE-03": 3}
    assert record_order(stock, {"MUG-01": 2, "TOTE-03": 3}) == {"MUG-01": 8, "TOTE-03": 0}


def test_two_orders_in_a_row_both_count():
    stock = record_order({"MUG-01": 10}, {"MUG-01": 2})
    assert record_order(stock, {"MUG-01": 5}) == {"MUG-01": 3}


def test_an_order_for_more_than_the_stock_is_refused_and_changes_nothing():
    stock = {"MUG-01": 1}
    with pytest.raises(ValueError):
        record_order(stock, {"MUG-01": 2})
    assert stock == {"MUG-01": 1}


def test_an_order_for_a_product_that_is_not_stocked_is_refused():
    with pytest.raises(ValueError):
        record_order({"MUG-01": 1}, {"CAP-09": 1})
