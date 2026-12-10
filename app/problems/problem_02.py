"""Whispering Letters: sum of squared character frequencies."""
from collections import Counter

from app.validators.parser import parse_string


def solve(word: str) -> int:
    return sum(count * count for count in Counter(word).values())


def run(text: str) -> str:
    return str(solve(parse_string(text)))
