import pytest
from textkit.durations import parse_duration
from textkit.slug import slugify
from textkit.template import render


def test_slugify():
    assert slugify("Hello World") == "hello-world"
    assert slugify("a  b") == "a-b"


def test_parse_duration():
    assert parse_duration("1h 30m") == 5400
    assert parse_duration("1h30m") == 5400
    assert parse_duration("45s") == 45
    with pytest.raises(ValueError):
        parse_duration("30m 1h")


def test_render():
    assert render("Hi {name}!", {"name": "Ada"}) == "Hi Ada!"
    assert render("{{literal}}", {}) == "{literal}"
