"""Sales tax on amounts in cents."""


def tax_cents(amount_cents: int, rate_pct: float) -> int:
    """Tax on amount_cents at rate_pct percent, in whole cents."""
    return round(amount_cents * rate_pct / 100)
