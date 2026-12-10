"""First and Last Occurrence."""

from app.validators.parser import parse_array


def solve(values: list[int], target: int) -> str:
    first = -1
    last = -1

    for i, value in enumerate(values):
        if value == target:
            if first == -1:
                first = i
            last = i

    return f"{first} {last}"


def run(text: str) -> str:
    (target,), values = parse_array(text, extra=1)
    return solve(values, target)