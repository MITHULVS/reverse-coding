"""Maximum Sum of K Consecutive Elements: sliding window."""
from app.validators.parser import parse_array
from app.validators.validation import check_range


def solve(values: list[int], k: int) -> int:
    window = best = sum(values[:k])
    for incoming, outgoing in zip(values[k:], values):
        window += incoming - outgoing
        best = max(best, window)
    return best


def run(text: str) -> str:
    (k,), values = parse_array(text, extra=1)
    check_range(k, 1, len(values), "K")
    return str(solve(values, k))
