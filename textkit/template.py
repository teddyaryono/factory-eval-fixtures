"""Message templates: "Hi {name}" with values from a dict."""


def render(template: str, values: dict) -> str:
    """Fill {name} fields from values. {{ and }} are literal braces."""
    return template.format(**values)
