
"""Nth Fibonacci Number using iteration."""

from app.validators.parser import parse_int


def solve(n: int) -> int:
    if n < 0:
        raise ValueError("N must be non-negative.")

    if n > 1000:
        raise ValueError("N must not exceed 1000.")

    a, b = 0, 1

    for _ in range(n):
        a, b = b, a + b

    return a


def run(text: str) -> str:
    try:
        if text is None or not text.strip():
            raise ValueError("Input must not be empty.")

        if len(text.split()) != 1:
            raise ValueError("Please enter exactly one integer.")

        n = parse_int(text, 0, 1000)

        return str(solve(n))

    except ValueError as e:
        return f"Validation error: {e}"

    except TypeError:
        return "Validation error: Invalid input type."

    except Exception:
        return "Error: An unexpected error occurred."


if __name__ == "__main__":
    user_input = input("Enter N: ")
    print(run(user_input))
