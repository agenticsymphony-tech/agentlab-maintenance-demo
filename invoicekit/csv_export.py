"""Export line items as CSV with a header and LF record terminators."""
from collections.abc import Iterable
from .items import LineItem


def export_csv(items: Iterable[LineItem]) -> str:
    rows = ["description,quantity,unit_price,total"]
    for item in items:
        rows.append(",".join((item.description, str(item.quantity),
                              format(item.unit_price, ".2f"), format(item.total, ".2f"))))
    return "\n".join(rows) + "\n"
