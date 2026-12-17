"""Whispering Letters: Sum of squared character frequencies."""

from collections import Counter
from app.validators.validation import require, InputError


def solve(word: str) -> int:
    frequency = Counter(word)
    return sum(count ** 2 for count in frequency.values())


def run(text: str) -> str:
    require(isinstance(text, str), "Input must be a string.")
    require(bool(text), "Input cannot be empty.")

    word = text.strip()

    require(
        bool(word),
        "Input cannot be empty."
    )

    require(
        len(word) <= 10000,
        "Input length must not exceed 10000 characters."
    )

    require(
        word.isalpha() and word.isascii() and word.islower(),
        "Only lowercase English letters (a-z) are allowed. No uppercase letters, numbers, special characters, or spaces."
    )

    return str(solve(word))