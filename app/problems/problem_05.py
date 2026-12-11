
"""Reverse and Add."""

LIMIT = 10**18


def solve(number: int) -> int:
    reversed_number = int(str(number)[::-1])
    return number + reversed_number


def run(text: str) -> str:
    try:
        if text is None or not text.strip():
            raise ValueError("Input must not be empty.")

        number = text.strip()

        if len(number.split()) != 1:
            raise ValueError("Please enter exactly one integer.")

        if number.startswith("-"):
            raise ValueError("Negative numbers are not allowed.")

        if number.startswith("+"):
            number = number[1:]

        if not number or not number.isascii() or not number.isdigit():
            raise ValueError("Input must be a valid non-negative integer.")

        value = int(number)

        if value > LIMIT:
            raise ValueError("Number must not exceed 10^18.")

        return str(solve(value))

    except ValueError as e:
        return f"Validation error: {e}"

    except TypeError:
        return "Validation error: Invalid input type."

    except Exception:
        return "Error: An unexpected error occurred."


if __name__ == "__main__":
    print(run(input()))
