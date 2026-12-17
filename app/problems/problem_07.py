
"""Print first N positive odd integers in binary."""

from app.validators.parser import parse_int
from app.validators.validation import require
from app.validators.validation import InputError


def solve(n: int) -> str:
    return "\n".join(
        format(odd, "b") for odd in range(1, 2 * n, 2)
    )


def run(text: str) -> str:
    require(isinstance(text, str), "Input must be a string")
    require(bool(text.strip()), "Input cannot be empty.")

    values = text.split()

    require(
        len(values) == 1,
        "Please enter exactly one integer."
    )

    try:
        n = parse_int(text, 1, 1000)
    except (ValueError, TypeError) as e:
        raise InputError(str(e)) from e

    return solve(n)


if __name__ == "__main__":
    user_input = input("Enter N: ")
    print(run(user_input))
