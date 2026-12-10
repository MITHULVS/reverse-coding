"""The Last Of Us: bitwise AND of all elements."""
from functools import reduce
from operator import and_

from app.validators.parser import parse_array


def solve(values: list[int]) -> int:
    return reduce(and_, values)


def run(text: str) -> str:
    return str(solve(parse_array(text)[1]))
