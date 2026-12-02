"""Export line items as CSV with a header and LF record terminators."""
import csv
import io
from collections.abc import Iterable
from .items import LineItem


def export_csv(items: Iterable[LineItem]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(("description", "quantity", "unit_price", "total"))
    for item in items:
        writer.writerow((item.description, str(item.quantity),
                         format(item.unit_price, ".2f"), format(item.total, ".2f")))
    return buffer.getvalue()
