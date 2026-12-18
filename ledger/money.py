"""Money as whole cents (int). Never floats."""


def parse_amount(text: str) -> int:
    """Parse a decimal amount such as "12.30" into cents (1230)."""
    text = text.strip()
    negative = text.startswith("-")
    if negative:
        text = text[1:]
    if "." in text:
        whole, frac = text.split(".", 1)
    else:
        whole, frac = text, "00"
    cents = int(whole + frac)
    return -cents if negative else cents


def format_cents(cents: int) -> str:
    """1234 -> "$12.34", -105 -> "-$1.05", 123456 -> "$1,234.56"."""
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}${cents // 100:,}.{cents % 100:02d}"
