"""Stock reports."""

from .models import Item
from .store import Store


def low_stock(store: Store, threshold: int) -> list[Item]:
    """Items with qty below threshold, lowest qty first, then by sku."""
    return sorted((i for i in store.items() if i.qty < threshold), key=lambda i: (i.qty, i.sku))


def stock_value(store: Store) -> int:
    """Value of all stock, in cents."""
    return sum(i.qty * i.price_cents for i in store.items())
