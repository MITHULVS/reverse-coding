
"""Find the index of the first non-repeating character."""

from collections import Counter


def solve(word: str) -> int:
    if not word:
        raise ValueError("Text must not be empty.")

    if len(word) > 10000:
        raise ValueError("Text must not exceed 10000 characters.")

    if not word.isascii() or not word.isalpha():
        raise ValueError("Only English alphabets (a-z, A-Z) are allowed.")

    frequency = Counter(word)

    for index, char in enumerate(word):
        if frequency[char] == 1:
            return index

    return -1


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
