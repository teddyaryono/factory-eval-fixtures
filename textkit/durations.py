"""Durations as compact text, such as "1h 30m"."""

import re

UNITS = (("d", 86400), ("h", 3600), ("m", 60), ("s", 1))
_PART = re.compile(r"(\d+)([dhms])")


def parse_duration(text: str) -> int:
    """'1h 30m' or '1h30m' -> 5400 seconds. Each unit at most once, largest first. Raises ValueError otherwise."""
    compact = text.replace(" ", "")
    if not compact:
        raise ValueError("empty duration")
    sizes = dict(UNITS)
    order = [u for u, _ in UNITS]
    pos, total, last = 0, 0, -1
    for m in _PART.finditer(compact):
        rank = order.index(m.group(2))
        if m.start() != pos or rank <= last:
            raise ValueError(f"bad duration: {text!r}")
        total += int(m.group(1)) * sizes[m.group(2)]
        pos, last = m.end(), rank
    if pos != len(compact):
        raise ValueError(f"bad duration: {text!r}")
    return total
