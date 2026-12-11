
"""Print first N positive odd integers in binary."""

from app.validators.parser import parse_int

def solve(n: int) -> str:
    if n < 1:
        raise ValueError("N must be at least 1.")
    if n > 1000:
        raise ValueError("N must not exceed 1000.")

    return "\n".join(
        format(odd, "b") for odd in range(1, 2 * n, 2)
    )

def run(text: str) -> str:
    try:
        if not text or not text.strip():
            raise ValueError("Input cannot be empty.")

        values = text.split()

        if len(values) != 1:
            raise ValueError("Please enter exactly one integer.")

        n = parse_int(text, 1, 1000)

        return solve(n)

    except ValueError as e:
        return f"Validation error: {e}"

    except TypeError:
        return "Validation error: Invalid input type."

    except Exception:
        return "Error: An unexpected error occurred."

if __name__ == "__main__":
    user_input = input("Enter N: ")
    print(run(user_input))