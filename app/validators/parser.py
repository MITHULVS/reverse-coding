"""Reusable plain-text parsers."""
import re

from app.validators.validation import check_range, require

INTEGER = re.compile(r"[+-]?[0-9]{1,19}")
LIMIT = 10**9
MAX_N = 10_000


def read_lines(text: str, count: int | None = None) -> list[str]:
    """Split into lines, ignoring trailing newlines."""
    require(bool(text.strip()), "Input is empty")
    lines = text.replace("\r\n", "\n").rstrip("\n").split("\n")
    if count is not None:
        require(len(lines) == count, f"Expected {count} line(s) of input")
    return lines


def parse_ints(line: str, count: int, name: str = "value",
               low: int = -LIMIT, high: int = LIMIT) -> list[int]:
    """Parse exactly ``count`` space-separated integers within range."""
    tokens = line.split()
    require(len(tokens) == count, f"Expected {count} {name}(s)")
    for token in tokens:
        require(bool(INTEGER.fullmatch(token)), f"Invalid integer for {name}")
    return [check_range(int(t), low, high, name) for t in tokens]


def parse_int(text: str, low: int, high: int, name: str = "N") -> int:
    return parse_ints(read_lines(text, 1)[0], 1, name, low, high)[0]


def parse_array(text: str, extra: int = 0, max_n: int = MAX_N,
                limit: int = LIMIT) -> tuple[list[int], list[int]]:
    """Parse "N [extras...]" then N integers; return (extras, array)."""
    first, second = read_lines(text, 2)
    header = parse_ints(first, 1 + extra, "header value")
    size = check_range(header[0], 1, max_n, "N")
    values = parse_ints(second, size, "array element", -limit, limit)
    return header[1:], values


def parse_string(text: str, max_length: int = MAX_N) -> str:
    """Parse one line of printable characters; spaces are significant."""
    line = read_lines(text, 1)[0]
    require(len(line) <= max_length,
            f"String length must be at most {max_length}")
    require(line.isprintable(), "String contains non-printable characters")
    return line


def parse_matrix(
    text: str,
    max_n: int = 100,
    low: int = 1,
    high: int = LIMIT,
) -> list[list[int]]:
    """Parse N followed by N rows of N integers."""

    lines = read_lines(text)

    size = parse_ints(lines[0], 1, "N", 1, max_n)[0]

    require(
        len(lines) == size + 1,
        f"Expected {size} matrix rows"
    )

    return [
        parse_ints(row, size, "row element", low, high)
        for row in lines[1:]
    ]
