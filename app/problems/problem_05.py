
"""Reverse and Add while preserving leading zeroes."""

from app.validators.validation import require
from app.validators.validation import InputError

LIMIT = 10**18


def solve(number: str) -> int:
    value = int(number)

    reversed_number = int(number[::-1])

    return value + reversed_number


def run(text: str) -> str:
    require(isinstance(text, str), "Input must be a string")
    require(bool(text.strip()), "Input must not be empty.")

    number = text.strip()

    require(
        len(number.split()) == 1,
        "Please enter exactly one integer."
    )

    if number.startswith("+"):
        number = number[1:]

    require(
        not number.startswith("-"),
        "Negative integers are not allowed."
    )

    require(
        bool(number) and number.isdigit(),
        "Input must be a valid integer."
    )

    value = int(number)

    require(
        value <= LIMIT,
        "Number must be between 0 and 10^18."
    )

    return str(solve(number))


if __name__ == "__main__":
    print(run(input()))
