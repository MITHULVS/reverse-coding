"""Diagonal traversal from the top-right to the bottom-left corner."""

from app.validators.parser import parse_matrix


def solve(matrix: list[list[int]]) -> str:
    n = len(matrix)

    return "\n".join(
        " ".join(
            str(matrix[row][row + offset])
            for row in range(n)
            if 0 <= row + offset < n
        )
        for offset in range(n - 1, -n, -1)
    )


def run(text: str) -> str:
    return solve(parse_matrix(text, max_n=100, low=1, high=10**9))
