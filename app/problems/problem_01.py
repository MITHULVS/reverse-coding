
"""The Last Of Us: Bitwise AND of all elements."""

from app.validators.parser import parse_array


def solve(values: list[int]) -> int:
    if not values:
        raise ValueError("Array must not be empty.")

    if len(values) > 10000:
        raise ValueError("Array size must not exceed 10000.")

    result = values[0]

    for value in values[1:]:
        result &= value

    return result


def run(text: str) -> str:
    try:
        if text is None or not text.strip():
            raise ValueError("Input must not be empty.")

        parts = text.split()

        if not parts[0].isdigit():
            raise ValueError("N must be a valid positive integer.")

        n = int(parts[0])

        if n < 1:
            raise ValueError("N must be at least 1.")

        if n > 10000:
            raise ValueError("N must not exceed 10000.")

        if len(parts) - 1 != n:
            raise ValueError(
                f"Expected {n} integers, received {len(parts) - 1}."
            )

        try:
            values = [int(x) for x in parts[1:]]
        except ValueError:
            raise ValueError("Every array element must be an integer.")

        if any(value < 0 or value > 10**9 for value in values):
            raise ValueError(
                "Array elements must be between 0 and 10^9."
            )

        return str(solve(values))

    except ValueError as e:
        return f"Validation error: {e}"

    except TypeError:
        return "Validation error: Invalid input type."

    except Exception:
        return "Error: An unexpected error occurred."


if __name__ == "__main__":
    n = input()
    values = input()
    print(run(n + "\n" + values))
