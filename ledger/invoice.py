"""Invoice lines and totals, in cents."""

from dataclasses import dataclass, field

from .tax import tax_cents


@dataclass(frozen=True)
class Line:
    name: str
    unit_cents: int
    qty: int = 1

    @property
    def cents(self) -> int:
        return self.unit_cents * self.qty


@dataclass
class Invoice:
    lines: list[Line] = field(default_factory=list)
    discount_pct: int = 0
    tax_pct: float = 0

    def subtotal(self) -> int:
        return sum(line.cents for line in self.lines)

    def discount(self) -> int:
        return self.subtotal() * self.discount_pct // 100

    def tax(self) -> int:
        return tax_cents(self.subtotal() - self.discount(), self.tax_pct)

    def total(self) -> int:
        return self.subtotal() - self.discount() + self.tax()
