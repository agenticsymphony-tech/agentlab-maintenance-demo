"""Tax on a discounted invoice subtotal."""
from decimal import Decimal
from .money import money


def tax_amount(taxable: Decimal, rate: Decimal | str = "0") -> Decimal:
    rate = Decimal(rate)
    if not rate.is_finite() or not Decimal("0") <= rate <= Decimal("1"):
        raise ValueError("tax rate must be between zero and one")
    return money(taxable * rate)
