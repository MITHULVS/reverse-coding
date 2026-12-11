
"""Whispering Letters: sum of squared character frequencies."""

from collections import Counter


def solve(word: str) -> int:
    if not word:
        raise ValueError("Text must not be empty.")

    if len(word) > 10000:
        raise ValueError("Text must not exceed 10000 characters.")

    if any(char.isspace() for char in word):
        raise ValueError("Spaces are not allowed.")

    if any(char.isdigit() for char in word):
        raise ValueError("Numbers are not allowed.")

    if any(not char.isascii() or not char.isalpha() for char in word):
        raise ValueError("Special characters are not allowed.")

    frequency = Counter(word)

    return sum(count ** 2 for count in frequency.values())


def run(text: str) -> str:
    try:
        if text is None or text == "":
            raise ValueError("Text must not be empty.")

        return str(solve(text))

    except ValueError as e:
        return f"Validation error: {e}"

    except TypeError:
        return "Validation error: Invalid input type."

    except Exception:
        return "Error: An unexpected error occurred."


if __name__ == "__main__":
    user_input = input()
    print(run(user_input))
