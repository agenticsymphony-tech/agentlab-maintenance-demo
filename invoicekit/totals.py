"""Totals round the discount and tax separately to currency precision."""
from dataclasses import dataclass
from decimal import Decimal
from collections.abc import Iterable
from .items import LineItem
from .money import money
from .discounts import discount_amount
from .tax import tax_amount


@dataclass(frozen=True)
class InvoiceTotals:
    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    total: Decimal


def calculate_totals(items: Iterable[LineItem], discount_rate="0", tax_rate="0") -> InvoiceTotals:
    subtotal = money(sum((item.total for item in items), Decimal("0")))
    discount = discount_amount(subtotal, discount_rate)
    taxable = subtotal - discount
    tax = tax_amount(taxable, tax_rate)
    return InvoiceTotals(subtotal, discount, tax, money(taxable + tax))
