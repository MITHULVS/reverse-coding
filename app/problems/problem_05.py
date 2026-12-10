"""Reverse and Add: the reversed number keeps the original sign."""
from app.validators.parser import parse_int

LIMIT = 10**18


def solve(number: int) -> int:
    reversed_number = int(str(abs(number))[::-1])
    return number + (-reversed_number if number < 0 else reversed_number)


def run(text: str) -> str:
    return str(solve(parse_int(text, -LIMIT, LIMIT, "number")))
