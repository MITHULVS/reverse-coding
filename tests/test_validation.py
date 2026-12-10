import pytest

from app.services.registry import registry
from app.validators.validation import InputError


@pytest.mark.parametrize("problem_id", range(1, 15))
@pytest.mark.parametrize("text", ["", "   \n"])
def test_empty(problem_id, text):
    with pytest.raises(InputError, match="empty"):
        registry.get(problem_id).run(text)


@pytest.mark.parametrize("problem_id, text", [
    (1, "2\n1"), (1, "2\n1 2 3"), (1, "0\n"), (1, "1\n1.5"), (1, "1\n1_000"),
    (1, "1\n1000000001"), (1, "10001\n1"), (2, "ab\ncd"), (2, "a\tb"),
    (2, "a" * 10001), (3, "3 1 2"), (4, "0"), (4, "1001"), (4, "abc"),
    (5, "1" * 5000), (6, "a\x00"), (7, "-1"), (8, "a\nb"),
    (9, "201\n" + "1 " * 201), (9, "1\n1001"), (10, "3 0\n1 2 3"),
    (10, "3 4\n1 2 3"), (10, "3\n1 2 3"), (11, "3 1\n3 2 1"), (12, "-1"),
    (12, "1001"), (13, "5\n1 2"), (14, "2\n1 2"), (14, "2\n1 2\n3"),
    (14, "101\n1"), (14, "1\n1\n2"),
])
def test_invalid(problem_id, text):
    with pytest.raises(InputError):
        registry.get(problem_id).run(text)
