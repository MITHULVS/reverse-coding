
"""Reverse and Add while preserving leading zeroes."""

from app.validators.validation import require
from app.validators.validation import InputError

LIMIT = 10**18


def solve(number: str) -> int:
    value = int(number)

    sign = -1 if value < 0 else 1
    digits = number.lstrip("-")

    reversed_number = int(digits[::-1]) * sign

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

    digits = number.lstrip("-")

    require(
        bool(digits) and digits.isdigit(),
        "Input must be a valid integer."
    )

    value = int(number)

    require(
        abs(value) <= LIMIT,
        "Number must be between -10^18 and 10^18."
    )

    return str(solve(number))


if __name__ == "__main__":
    print(run(input()))
