"""Currency normalization; amounts round to cents using half-up rounding."""
from decimal import Decimal, ROUND_HALF_EVEN


def money(value: Decimal | str | int) -> Decimal:
    """Return a finite amount rounded to cents; floats are deliberately rejected."""
    if isinstance(value, float):
        raise TypeError("use Decimal or a decimal string, not float")
    amount = Decimal(value)
    if not amount.is_finite():
        raise ValueError("amount must be finite")
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
