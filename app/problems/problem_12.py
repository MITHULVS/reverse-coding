"""Factorial of a Number."""
from math import factorial

from app.validators.parser import parse_int


def run(text: str) -> str:
    return str(factorial(parse_int(text, 0, 1000)))
