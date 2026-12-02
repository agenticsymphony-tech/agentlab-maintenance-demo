"""Invoice lines with integer quantities and cent-denominated unit prices."""
from dataclasses import dataclass
from decimal import Decimal
from .money import money


@dataclass(frozen=True)
class LineItem:
    description: str
    quantity: int
    unit_price: Decimal | str | int

    def __post_init__(self):
        if not isinstance(self.description, str):
            raise TypeError("description must be text")
        if not isinstance(self.quantity, int) or self.quantity <= 0:
            raise ValueError("quantity must be a positive integer")
        price = money(self.unit_price)
        if price < 0:
            raise ValueError("unit price must be nonnegative")
        object.__setattr__(self, "unit_price", price)

    @property
    def total(self) -> Decimal:
        return money(self.unit_price * self.quantity)
