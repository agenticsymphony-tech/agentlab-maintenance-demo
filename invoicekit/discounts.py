"""Percentage discounts expressed as fractions (0.10 means ten percent)."""
from decimal import Decimal
from .money import money


def discount_amount(subtotal: Decimal, rate: Decimal | str = "0") -> Decimal:
    rate = Decimal(rate)
    if not rate.is_finite() or not Decimal("0") <= rate <= Decimal("1"):
        raise ValueError("discount rate must be between zero and one")
    return money(subtotal * rate)
