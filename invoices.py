"""Invoice totals for Nuvola merchants (fictional demo)."""
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


@dataclass
class InvoiceLine:
    description: str
    quantity: int
    unit_price: Decimal  # before VAT
    vat_rate: Decimal  # in percent, for example 20 or 5.5


def line_net(line: InvoiceLine) -> Decimal:
    return (line.unit_price * line.quantity).quantize(CENT, rounding=ROUND_HALF_UP)


def line_vat(line: InvoiceLine) -> Decimal:
    return (line_net(line) * line.vat_rate / Decimal(100)).quantize(CENT, rounding=ROUND_HALF_UP)


def invoice_totals(lines: list[InvoiceLine]) -> dict[str, Decimal]:
    """Net, VAT and gross totals. The gross total, VAT included, is what the customer pays."""
    net = sum((line_net(line) for line in lines), Decimal("0.00"))
    vat = sum((line_vat(line) for line in lines), Decimal("0.00"))
    return {"net": net, "vat": vat, "gross": net + vat}
