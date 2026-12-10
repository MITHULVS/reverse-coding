"""Middle Element: lower middle of the sorted array."""
from app.validators.parser import parse_array


def solve(values: list[int]) -> int:
    return sorted(values)[(len(values) - 1) // 2]


def run(text: str) -> str:
    return str(solve(parse_array(text)[1]))
