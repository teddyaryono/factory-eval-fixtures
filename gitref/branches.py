"""Branch names the factory may push to."""

import re

RESERVED_PREFIX = "factory/"
_BAD = re.compile(r"[\s~^:?*\[\\]|\.\.|@\{|//")


def check_branch(name: str) -> str:
    """Return name if it is a branch the factory may push to, else raise ValueError."""
    if not name or name.startswith(("/", "-", ".")) or name.endswith(("/", ".", ".lock")):
        raise ValueError(f"bad branch name: {name!r}")
    if _BAD.search(name) or name == "HEAD":
        raise ValueError(f"bad branch name: {name!r}")
    if name.startswith(RESERVED_PREFIX):
        raise ValueError(f"{RESERVED_PREFIX} branches belong to the factory")
    return name
