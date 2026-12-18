
"""Nth Fibonacci Number using iteration."""

from app.validators.parser import parse_int
from app.validators.validation import require
from app.validators.validation import InputError


def solve(n: int) -> int:
    a, b = 0, 1

    for _ in range(n - 1):
        a, b = b, a + b

    return a


def run(text: str) -> str:
    require(isinstance(text, str), "Input must be a string")
    require(bool(text.strip()), "Input must not be empty.")

    require(
        len(text.split()) == 1,
        "Please enter exactly one integer."
    )

    try:
        n = parse_int(text, 1, 1000)
    except (ValueError, TypeError) as e:
        raise InputError(str(e)) from e

    return str(solve(n))


if __name__ == "__main__":
    user_input = input("Enter N: ")
    print(run(user_input))
