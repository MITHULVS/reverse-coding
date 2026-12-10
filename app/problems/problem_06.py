"""First Non-Repeating Character, or -1 if none."""
from collections import Counter

from app.validators.parser import parse_string


def solve(word: str) -> str:
    counts = Counter(word)
    return next((char for char in word if counts[char] == 1), "-1")


def run(text: str) -> str:
    return solve(parse_string(text))
