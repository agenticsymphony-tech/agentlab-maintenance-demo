import csv
import io
import unittest
from datetime import date
from decimal import Decimal
from invoicekit import (money, LineItem, discount_amount, tax_amount,
                        calculate_totals, export_csv, due_date)


class InvoiceTests(unittest.TestCase):
    def test_currency(self):
        self.assertEqual(money("12.346"), Decimal("12.35"))
        self.assertEqual(money("12.344"), Decimal("12.34"))
        self.assertEqual(money("-1.236"), Decimal("-1.24"))
        with self.assertRaises(TypeError):
            money(1.2)
        with self.assertRaises(ValueError):
            money("NaN")

    def test_lines(self):
        self.assertEqual(LineItem("Support", 3, "19.99").total, Decimal("59.97"))
        for quantity, price in [(0, "1"), (1, "-1")]:
            with self.assertRaises(ValueError):
                LineItem("Invalid", quantity, price)

    def test_rates(self):
        self.assertEqual(discount_amount(Decimal("80"), ".25"), Decimal("20.00"))
        self.assertEqual(tax_amount(Decimal("80"), ".05"), Decimal("4.00"))
        for function in (discount_amount, tax_amount):
            for rate in ("-0.1", "1.1", "NaN"):
                with self.assertRaises(ValueError):
                    function(Decimal("80"), rate)

    def test_totals(self):
        result = calculate_totals([LineItem("Work", 2, "50")], ".10", ".20")
        self.assertEqual((result.subtotal, result.discount, result.tax, result.total),
                         tuple(map(Decimal, ("100.00", "10.00", "18.00", "108.00"))))
        self.assertEqual(calculate_totals([]).total, Decimal("0.00"))
        self.assertEqual(calculate_totals([LineItem("Work", 1, "50")], "1", ".2").total,
                         Decimal("0.00"))

    def test_csv(self):
        rows = list(csv.reader(io.StringIO(export_csv([LineItem("Support", 2, "5")]))))
        self.assertEqual(rows, [["description", "quantity", "unit_price", "total"],
                                ["Support", "2", "5.00", "10.00"]])
        self.assertEqual(len(list(csv.reader(io.StringIO(export_csv([]))))), 1)

    def test_csv_quotes_special_descriptions(self):
        output = export_csv([LineItem("Design, phase 1", 1, "10"),
                             LineItem('Say "hi"\nnow', 1, "1")])
        rows = list(csv.reader(io.StringIO(output)))
        self.assertEqual(rows[1], ["Design, phase 1", "1", "10.00", "10.00"])
        self.assertEqual(rows[2], ['Say "hi"\nnow', "1", "1.00", "1.00"])
        self.assertTrue(output.startswith("description,quantity,unit_price,total\n"))
        self.assertNotIn("\r\n", output)
        self.assertIn("\nSupport,2,5.00,10.00\n",
                      export_csv([LineItem("Support", 2, "5")]))

    def test_terms(self):
        self.assertEqual(due_date(date(2026, 1, 3), 7), date(2026, 1, 10))
        self.assertEqual(due_date(date(2026, 1, 3), 0), date(2026, 1, 3))
        with self.assertRaises(ValueError):
            due_date(date(2026, 1, 3), -1)
