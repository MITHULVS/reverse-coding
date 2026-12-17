"""First Non-Repeating Character Index, or -1 if none."""

from collections import Counter
from app.validators.parser import parse_string
from app.validators.validation import InputError


def solve(word: str) -> int:
    counts = Counter(word)

    for index, char in enumerate(word):
        if counts[char] == 1:
            return index

    return -1


def run(text: str) -> str:
    if not isinstance(text, str) or not text:
        raise InputError("Text must not be empty.")

    word = parse_string(text)

    if not word:
        raise InputError("Text must not be empty.")

    if len(word) > 10000:
        raise InputError("Text must not exceed 10000 characters.")

    if not word.isascii() or not word.isalpha() or not word.islower():
        raise InputError(
            "Only lowercase English letters (a-z) are allowed. "
            "Uppercase letters, spaces, numbers, and special characters are not allowed."
        )

    return str(solve(word))


if __name__ == "__main__":
    user_input = input()
    print(run(user_input))