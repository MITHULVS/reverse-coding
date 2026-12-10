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

TEST_CASES = [
    # 1. Minimum size: 1x1
    {
        "input": "1\n5",
        "expected": "5",
    },

    # 2. 2x2 matrix
    {
        "input": "2\n1 2\n3 4",
        "expected": "2\n1 4\n3",
    },

    # 3. 3x3 matrix
    {
        "input": "3\n1 2 3\n4 5 6\n7 8 9",
        "expected": "3\n2 6\n1 5 9\n4 8\n7",
    },

    # 4. 4x4 matrix
    {
        "input": "4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n13 14 15 16",
        "expected": "4\n3 8\n2 7 12\n1 6 11 16\n5 10 15\n9 14\n13",
    },

    # 5. Larger positive values
    {
        "input": "3\n100 200 300\n400 500 600\n700 800 900",
        "expected": "300\n200 600\n100 500 900\n400 800\n700",
    },

    # 6. Repeated values
    {
        "input": "3\n5 5 5\n5 5 5\n5 5 5",
        "expected": "5\n5 5\n5 5 5\n5 5\n5",
    },

    # 7. Maximum allowed element
    {
        "input": "2\n1000000000 999999999\n888888888 777777777",
        "expected": "999999999\n1000000000 777777777\n888888888",
    },

    # 8. Invalid: zero
    {
        "input": "2\n1 0\n3 4",
        "error": "Element must be at least 1",
    },

    # 9. Invalid: negative number
    {
        "input": "2\n1 -2\n3 4",
        "error": "Element must be at least 1",
    },

    # 10. Invalid: decimal
    {
        "input": "2\n1 2.5\n3 4",
        "error": "Invalid integer for row element",
    },
]

for i, case in enumerate(TEST_CASES, 1):
    try:
        actual = run(case["input"])

        if "expected" in case:
            assert actual == case["expected"], (
                f"Test {i} FAILED\n"
                f"Expected: {case['expected']!r}\n"
                f"Actual: {actual!r}"
            )
            print(f"Test {i}: PASS")

        else:
            print(f"Test {i}: FAIL - Expected validation error")

    except ValueError as error:
        if "error" in case:
            print(f"Test {i}: PASS (Rejected: {error})")
        else:
            print(f"Test {i}: FAIL - Unexpected error: {error}")