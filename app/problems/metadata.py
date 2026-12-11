"""Problem statements and samples, kept apart from execution logic."""

from app.schemas.response import ProblemInfo

ARRAY = "Line 1: N. Line 2: N space-separated integers."
BOUNDS = ["1 <= N <= 10000", "-10^9 <= element <= 10^9"]

STRING = "One line of text (spaces count as characters)."
LENGTH = ["1 <= length <= 10000", "Printable characters, not only spaces"]

LOWERCASE_STRING = [
    "1 <= length <= 10000",
    "Only lowercase English letters (a-z) are allowed",
    "Uppercase letters, digits, spaces and special characters are not allowed",
]

ONE_INT = "A single integer."


def _p(number, input_format, output_format, constraints, samples):
    return ProblemInfo(
        id=number,
        title=f"Question {number}",
        input_format=input_format,
        output_format=output_format,
        constraints=constraints,
        samples=samples,
    )


METADATA = [
    # Question 1 - The Last Of Us
    _p(1, ARRAY, "One integer.", BOUNDS, [
        {"input": "3\n7 5 13", "output": "5"},
        {"input": "3\n12 10 14", "output": "8"},
    ]),

    # Question 2 - Whispering Letters
    _p(2,
    "One line containing lowercase English letters (a-z) only.",
    "One integer: sum of squared character frequencies.",
    LOWERCASE_STRING,
    [
        {"input": "aabc", "output": "6"},
        {"input": "hello", "output": "7"},
        {"input": "aaaa", "output": "16"},
    ]),

    # Question 3 - Middle Element
    _p(3, ARRAY, "One integer.", BOUNDS, [
        {"input": "4\n9 1 7 3", "output": "3"},
        {"input": "5\n8 2 5 1 9", "output": "5"},
    ]),

    # Question 4 - Nth Fibonacci
    _p(4, ONE_INT, "One integer.", ["0 <= N <= 1000"], [
        {"input": "5", "output": "3"},
        {"input": "10", "output": "34"},
    ]),

    # Question 5 - Reverse and Add
    _p(5, ONE_INT, "One integer.", ["0 <= number <= 10^18"], [
        {"input": "123", "output": "444"},
        {"input": "120", "output": "141"},
    ]),

    # Question 6 - First Non-Repeating Character
    _p(6, STRING, "The character, or -1 if none.", LENGTH, [
        {"input": "swiss", "output": "1"},
        {"input": "ytiyssti", "output": "-1"},
        {"input": "aabbc", "output": "4"},
    ]),

    # Question 7 - Print N Odd Binary Numbers
    _p(7, ONE_INT, "One binary number per line.", ["1 <= N <= 1000"], [
        {"input": "3", "output": "1\n11\n101"},
        {"input": "5", "output": "1\n11\n101\n111\n1001"},
    ]),

    # Question 8 - String Compression
    _p(
        8,
        "One line containing a string of lowercase English letters.",
        "The compressed string.",
        LOWERCASE_STRING,
        [
            {"input": "aaabbccccd", "output": "a3b2c4d1"},
            {"input": "abc", "output": "a1b1c1"},
        ],
    ),

    # Question 9 - Product of Array Except Self
    _p(
        9,
        ARRAY,
        "N space-separated integers.",
        [
            "1 <= N <= 200",
            "-1000 <= element <= 1000",
            "Division is not allowed",
        ],
        [
            {"input": "4\n1 2 3 4", "output": "24 12 8 6"},
            {"input": "3\n2 3 4", "output": "12 8 6"},
        ],
    ),

    # Question 10 - Pascal's Triangle
    _p(
        10,
        ONE_INT,
        "First N rows of Pascal's Triangle, one row per line.",
        ["1 <= N <= 100"],
        [
            {
                "input": "5",
                "output": "1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1",
            },
            {
                "input": "4",
                "output": "1\n1 1\n1 2 1\n1 3 3 1",
            },
        ],
    ),

    # Question 11 - First and Last Occurrence
    _p(
        11,
        "Line 1: N target. Line 2: N integers.",
        "Two integers: first and last index, or -1 -1.",
        BOUNDS + [
            "Array can be sorted or unsorted",
            "-10^9 <= target <= 10^9",
            "Only integers are allowed",
        ],
        [
            {"input": "5 2\n1 2 2 2 3", "output": "1 3"},
            {"input": "5 4\n1 4 3 5 6", "output": "1 1"},
            {"input": "5 -7\n1 2 3 4 5", "output": "-1 -1"},
        ],
    ),

    # Question 12 - Factorial of a Number
    _p(12, ONE_INT, "One integer.", ["0 <= N <= 1000"], [
        {"input": "5", "output": "120"},
        {"input": "0", "output": "1"},
    ]),

    # Question 13 - Sum of Array Elements
    _p(13, ARRAY, "One integer.", BOUNDS, [
        {"input": "5\n10 20 30 40 50", "output": "150"},
        {"input": "4\n-2 5 7 1", "output": "11"},
    ]),

    # Question 14 - Diagonal Matrix Traversal
    _p(
        14,
        "Line 1: N. Then N rows of N integers.",
        "One diagonal per line.",
        [
            "1 <= N <= 100",
            "-10^9 <= element <= 10^9",
        ],
        [
            {
                "input": "3\n1 2 3\n4 5 6\n7 8 9",
                "output": "3\n2 6\n1 5 9\n4 8\n7",
            },
            {
                "input": "2\n1 2\n3 4",
                "output": "2\n1 4\n3",
            },
        ],
    ),
]