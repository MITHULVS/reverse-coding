"""String Compression: run-length encoding."""

from itertools import groupby

from app.validators.parser import parse_string
from app.validators.validation import require


def solve(word: str) -> str:
    return "".join(
        f"{char}{len(list(run_))}"
        for char, run_ in groupby(word)
    )


def run(text: str) -> str:
    word = parse_string(text, max_length=10000)

    require(
        word.isascii() and word.isalpha() and word.islower(),
        "Only lowercase English letters (a-z) are allowed"
    )

    return solve(word)