"""The item record."""

from dataclasses import dataclass


@dataclass
class Item:
    sku: str
    name: str
    qty: int = 0
    price_cents: int = 0

    def __post_init__(self) -> None:
        if not self.sku or "," in self.sku:
            raise ValueError(f"bad sku {self.sku!r}")
        if self.qty < 0:
            raise ValueError(f"negative qty for {self.sku}")
