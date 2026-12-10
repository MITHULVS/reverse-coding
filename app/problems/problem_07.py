"""First N positive odd integers in binary."""
from app.validators.parser import parse_int


def solve(n: int) -> str:
    return "\n".join(format(odd, "b") for odd in range(1, 2 * n, 2))


def run(text: str) -> str:
    return solve(parse_int(text, 1, 1000))
