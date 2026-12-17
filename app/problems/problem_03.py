
"""Middle Element: lower middle of the sorted array."""

from app.validators.validation import require
from app.validators.validation import InputError


def solve(values: list[int]) -> int:
    ordered = sorted(values)

    return ordered[(len(ordered) - 1) // 2]


def run(text: str) -> str:
    require(isinstance(text, str), "Input must be a string")
    require(bool(text.strip()), "Input must not be empty.")

    parts = text.split()

    try:
        n = int(parts[0])
    except ValueError:
        raise InputError("N must be a valid positive integer.")

    require(n >= 1, "N must be at least 1.")
    require(n <= 10000, "N must not exceed 10000.")

    require(
        len(parts) == n + 1,
        f"Expected {n} integers, received {len(parts) - 1}."
    )

    try:
        values = [int(x) for x in parts[1:]]
    except ValueError:
        raise InputError("Every array element must be an integer.")

    require(
        all(-10**9 <= value <= 10**9 for value in values),
        "Array elements must be between -10^9 and 10^9."
    )

    return str(solve(values))


if __name__ == "__main__":
    user_input = input()
    remaining_input = input() if user_input.strip().isdigit() else ""
    print(run(user_input + "\n" + remaining_input))
