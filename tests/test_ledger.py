from ledger.invoice import Invoice, Line
from ledger.money import format_cents, parse_amount
from ledger.tax import tax_cents


def test_parse_amount():
    assert parse_amount("12.30") == 1230
    assert parse_amount("7") == 700
    assert parse_amount("-2.50") == -250


def test_format_cents():
    assert format_cents(1234) == "$12.34"
    assert format_cents(-105) == "-$1.05"
    assert format_cents(123456) == "$1,234.56"


def test_tax_cents():
    assert tax_cents(1000, 10) == 100
    assert tax_cents(0, 10) == 0


def test_invoice_total():
    inv = Invoice([Line("pen", 250, 2), Line("pad", 500)], discount_pct=10, tax_pct=10)
    assert inv.subtotal() == 1000
    assert inv.discount() == 100
    assert inv.tax() == 90
    assert inv.total() == 990
