"""Product of Array Except Self, without division."""

from app.validators.parser import parse_array


def solve(values: list[int]) -> list[int]:
    result = [1] * len(values)

    prefix = 1
    suffix = 1

    for i, value in enumerate(values):
        result[i] = prefix
        prefix *= value

    for i in range(len(values) - 1, -1, -1):
        result[i] *= suffix
        suffix *= values[i]

    return result


def run(text: str) -> str:
    values = parse_array(text, max_n=200, limit=1000)[1]
    return " ".join(map(str, solve(values)))