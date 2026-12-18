"""Items by SKU, with CSV import and export."""

import csv
import io

from .models import Item

HEADER = ["sku", "name", "qty", "price_cents"]


class Store:
    def __init__(self, items: list[Item] | None = None) -> None:
        self._items: dict[str, Item] = {}
        for item in items or []:
            self.add(item)

    def add(self, item: Item) -> None:
        if item.sku in self._items:
            raise ValueError(f"duplicate sku {item.sku}")
        self._items[item.sku] = item

    def get(self, sku: str) -> Item:
        return self._items[sku]

    def remove(self, sku: str) -> None:
        del self._items[sku]

    def adjust(self, sku: str, delta: int) -> None:
        """Change the qty of sku by delta. The qty may not go below 0."""
        item = self.get(sku)
        if item.qty + delta < 0:
            raise ValueError(f"not enough {sku}: have {item.qty}, need {-delta}")
        item.qty += delta

    def items(self) -> list[Item]:
        """All items, by sku."""
        return sorted(self._items.values(), key=lambda i: i.sku)

    def to_csv(self) -> str:
        out = io.StringIO()
        w = csv.writer(out, lineterminator="\n")
        w.writerow(HEADER)
        for i in self.items():
            w.writerow([i.sku, i.name, i.qty, i.price_cents])
        return out.getvalue()

    @classmethod
    def from_csv(cls, text: str) -> "Store":
        rows = csv.DictReader(io.StringIO(text))
        return cls([Item(r["sku"], r["name"], int(r["qty"]), int(r["price_cents"])) for r in rows])
