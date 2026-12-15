from decimal import Decimal

from invoices import InvoiceLine, invoice_totals

MUGS = InvoiceLine("Mug", 2, Decimal("12.50"), Decimal("20"))
COOKBOOK = InvoiceLine("Cookbook", 1, Decimal("15.00"), Decimal("5.5"))


def test_gross_total_includes_vat():
    totals = invoice_totals([MUGS])
    assert totals == {"net": Decimal("25.00"), "vat": Decimal("5.00"), "gross": Decimal("30.00")}


def test_each_line_uses_its_own_vat_rate():
    totals = invoice_totals([MUGS, COOKBOOK])
    assert totals["vat"] == Decimal("5.83")  # 5.00 + 0.83 (0.825 rounded half up)
    assert totals["gross"] == Decimal("45.83")


def test_an_empty_invoice_is_zero():
    assert invoice_totals([]) == {"net": Decimal("0.00"), "vat": Decimal("0.00"), "gross": Decimal("0.00")}
