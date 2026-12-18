import pytest
from inventory.models import Item
from inventory.report import low_stock, stock_value
from inventory.store import Store


def sample() -> Store:
    return Store([Item("b-2", "Bolt", 3, 10), Item("a-1", "Anchor", 0, 250), Item("c-3", 'Cap, "red"', 9, 5)])


def test_adjust():
    s = sample()
    s.adjust("b-2", -2)
    assert s.get("b-2").qty == 1
    with pytest.raises(ValueError):
        s.adjust("b-2", -5)


def test_csv_round_trip():
    s = sample()
    text = s.to_csv()
    assert text.splitlines()[0] == "sku,name,qty,price_cents"
    again = Store.from_csv(text)
    assert [i.sku for i in again.items()] == ["a-1", "b-2", "c-3"]
    assert again.get("c-3").name == 'Cap, "red"'


def test_reports():
    s = sample()
    assert [i.sku for i in low_stock(s, 5)] == ["a-1", "b-2"]
    assert stock_value(s) == 75
