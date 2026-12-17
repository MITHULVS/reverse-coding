
"""Reverse and Add while preserving leading zeroes."""

LIMIT = 10**18


def solve(number: str) -> int:
    value = int(number)
    sign = -1 if value < 0 else 1

    digits = number.lstrip("-")
    reversed_number = int(digits[::-1]) * sign

    return value + reversed_number


def run(text: str) -> str:
    try:
        if not text or not text.strip():
            raise ValueError("Input must not be empty.")

        number = text.strip()

        if len(number.split()) != 1:
            raise ValueError("Please enter exactly one integer.")

        if number.startswith("+"):
            number = number[1:]

        digits = number.lstrip("-")

        if not digits.isdigit():
            raise ValueError("Input must be a valid integer.")

        if len(digits) > 19 or abs(int(number)) > LIMIT:
            raise ValueError("Number must be between -10^18 and 10^18.")

        return str(solve(number))

    except ValueError as e:
        return f"Validation error: {e}"

    except Exception:
        return "Error: An unexpected error occurred."


if __name__ == "__main__":
    print(run(input()))
