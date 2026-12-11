
"""First Non-Repeating Character, or -1 if none."""

from collections import Counter
from app.validators.parser import parse_string


def solve(word: str) -> str:
    if not word:
        raise ValueError("Text must not be empty.")

    if len(word) > 10000:
        raise ValueError("Text must not exceed 10000 characters.")

    counts = Counter(word)

    for char in word:
        if counts[char] == 1:
            return char

    return "-1"


def run(text: str) -> str:
    try:
        if text is None or text == "":
            raise ValueError("Text must not be empty.")

        word = parse_string(text)

        if not word:
            raise ValueError("Text must not be empty.")

        if len(word) > 10000:
            raise ValueError("Text must not exceed 10000 characters.")

        return solve(word)

    except ValueError as e:
        return f"Validation error: {e}"

    except TypeError:
        return "Validation error: Invalid input type."

    except Exception:
        return "Error: An unexpected error occurred."


if __name__ == "__main__":
    user_input = input()
    print(run(user_input))
