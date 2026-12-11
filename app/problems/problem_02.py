
"""Whispering Letters: sum of squared character frequencies."""

from collections import Counter
from app.validators.parser import parse_string


def solve(word: str) -> int:
    if len(word) < 1:
        raise ValueError("Text must not be empty.")

    if len(word) > 10000:
        raise ValueError("Text must not exceed 10000 characters.")

    frequency = Counter(word)

    return sum(count ** 2 for count in frequency.values())


def run(text: str) -> str:
    try:
        if text is None or text == "":
            raise ValueError("Text must not be empty.")

        word = parse_string(text)

        if len(word) < 1:
            raise ValueError("Text must not be empty.")

        if len(word) > 10000:
            raise ValueError("Text must not exceed 10000 characters.")

        return str(solve(word))

    except ValueError as e:
        return f"Validation error: {e}"

    except TypeError:
        return "Validation error: Invalid input type."

    except Exception:
        return "Error: An unexpected error occurred."


if __name__ == "__main__":
    user_input = input()
    print(run(user_input))
