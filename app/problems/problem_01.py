
"""The Last Of Us: Bitwise AND of all elements."""

from app.validators.validation import require
from app.validators.validation import InputError


def solve(values: list[int]) -> int:
    require(len(values) >= 1, "Array must not be empty.")
    require(len(values) <= 10000, "Array size must not exceed 10000.")

    result = values[0]

    for value in values[1:]:
        result &= value

    return result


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
        all(0 <= value <= 10**9 for value in values),
        "Array elements must be between 0 and 10^9."
    )

    return str(solve(values))
