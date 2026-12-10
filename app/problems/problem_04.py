"""Fibonacci Sum: sum of the first N terms starting 0, 1."""
from app.validators.parser import parse_int


def solve(n: int) -> int:
    total, current, following = 0, 0, 1
    for _ in range(n):
        total += current
        current, following = following, current + following
    return total


def run(text: str) -> str:
    return str(solve(parse_int(text, 1, 1000)))
