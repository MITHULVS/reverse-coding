"""First and Last Occurrence in a sorted array."""
from bisect import bisect_left, bisect_right

from app.validators.parser import parse_array
from app.validators.validation import require


def solve(values: list[int], target: int) -> str:
    first = bisect_left(values, target)
    end = bisect_right(values, target)
    return f"{first} {end - 1}" if end > first else "-1 -1"


def run(text: str) -> str:
    (target,), values = parse_array(text, extra=1)
    require(all(a <= b for a, b in zip(values, values[1:])),
            "Array must be sorted in ascending order")
    return solve(values, target)
