# invoicekit

Small, dependency-free invoice utilities for Python 3.12 and later.
Run directly from this checkout; installation is unnecessary:

```sh
python3 -m unittest discover -s tests -t .
```

```python
from invoicekit import LineItem, calculate_totals
result = calculate_totals([LineItem("Consulting", 2, "50.00")],
                          discount_rate="0.10", tax_rate="0.20")
print(result.total)  # 108.00
```

Use Decimal, strings, or integers for money, not binary floats. Currency
rounding is half-up to two decimal places. Quantities are positive integers;
unit prices are nonnegative. Discount and tax rates are decimal fractions in
[0, 1], passed as strings or Decimal. Discounts reduce the subtotal before tax;
both discount and tax are rounded separately. Empty invoices total zero.

`export_csv(items)` returns text with description, quantity, unit_price, total
columns, a header, and LF record terminators. Descriptions may contain arbitrary
text and must survive a CSV reader round trip.

`due_date(issue_date, net_days=30)` adds calendar days, excluding the issue date.
Zero terms are payable immediately. Weekends and holidays are not adjusted.
