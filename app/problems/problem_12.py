"""Factorial of a Number."""

from math import factorial

from app.validators.parser import parse_int


def run(text: str) -> str:
    n = parse_int(text, 0, 1000)
    return str(factorial(n))