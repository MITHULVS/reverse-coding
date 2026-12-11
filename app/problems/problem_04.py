
"""Print the last term of the first N Fibonacci terms."""

def solve(n):
    if not isinstance(n, int):
        raise TypeError("N must be an integer.")

    if n < 1:
        raise ValueError("N must be at least 1.")

    if n > 1000:
        raise ValueError("N must not exceed 1000.")

    a, b = 0, 1

    for _ in range(n - 1):
        a, b = b, a + b

    return a


def run(text):
    try:
        if text is None:
            raise ValueError("Input must not be empty.")

        text = text.strip()

        if not text:
            raise ValueError("Input must not be empty.")

        parts = text.split()

        if len(parts) != 1:
            raise ValueError("Please enter exactly one integer.")

        try:
            n = int(parts[0])
        except ValueError:
            raise ValueError("Invalid input. Please enter a whole number.")

        if n < 1:
            raise ValueError("N must be at least 1.")

        if n > 1000:
            raise ValueError("N must not exceed 1000.")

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
