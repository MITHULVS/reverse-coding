"""Pascal's Triangle."""

from app.validators.parser import parse_int


def solve(n: int) -> str:
    triangle = []
    previous = []

    for _ in range(n):
        current = [1] * (len(previous) + 1)

        for j in range(1, len(current) - 1):
            current[j] = previous[j - 1] + previous[j]

        triangle.append(" ".join(map(str, current)))
        previous = current

    return "\n".join(triangle)


def run(text: str) -> str:
    return solve(parse_int(text, 1, 100))