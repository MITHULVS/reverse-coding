"""Reusable validation rules."""


class InputError(ValueError):
    """Invalid participant input; the message is safe to display."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise InputError(message)


def check_range(value: int, low: int, high: int, name: str) -> int:
    require(low <= value <= high, f"{name} must be between {low} and {high}")
    return value
