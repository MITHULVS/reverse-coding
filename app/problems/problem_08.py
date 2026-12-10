"""String Compression: run-length encoding."""
from itertools import groupby

from app.validators.parser import parse_string


def solve(word: str) -> str:
    return "".join(f"{char}{len(list(run_))}" for char, run_ in groupby(word))


def run(text: str) -> str:
    return solve(parse_string(text))
