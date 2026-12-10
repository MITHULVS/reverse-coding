"""Sum of Array Elements."""
from app.validators.parser import parse_array


def run(text: str) -> str:
    return str(sum(parse_array(text)[1]))
