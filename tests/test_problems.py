import pytest

from app.services.registry import Registry, UnknownProblemError, registry


@pytest.mark.parametrize("info", registry.all(), ids=lambda p: str(p.id))
def test_samples(info):
    assert registry.get(info.id).run(info.sample_input) == info.sample_output


@pytest.mark.parametrize("problem_id, text, expected", [
    (1, "1\n-5", "-5"), (1, "2\n-1 6", "6"), (2, "a a", "5"),
    (3, "1\n8", "8"), (3, "5\n5 4 3 2 1", "3"), (4, "1", "0"), (4, "2", "1"),
    (5, "-120", "-141"), (5, "0", "0"), (6, "aabb", "-1"),
    (7, "1", "1"), (8, "aaaaaaaaaaaa", "a12"), (8, "aba", "a1b1a1"),
    (9, "3\n0 2 3", "6 0 0"), (9, "3\n0 0 3", "0 0 0"), (9, "1\n7", "1"),
    (10, "3 3\n-1 -2 -3", "-6"), (10, "3 1\n-5 -2 -9", "-2"),
    (11, "3 9\n1 2 3", "-1 -1"), (11, "3 2\n2 2 2", "0 2"),
    (12, "0", "1"), (13, "2\r\n-4 4\r\n", "0"), (14, "1\n42", "42"),
])
def test_cases(problem_id, text, expected):
    assert registry.get(problem_id).run(text) == expected


@pytest.mark.parametrize("problem_id, text", [
    (4, "1000"), (7, "1000"), (12, "1000"),
    (2, "a" * 10000), (6, "a" * 10000), (8, "ab" * 5000),
    (9, "200\n" + "1000 " * 200),
    *[(i, "10000\n" + "1000000000 " * 10000) for i in (1, 3, 13)],
    (10, "10000 5000\n" + "1 " * 10000), (11, "10000 1\n" + "1 " * 10000),
    (5, str(10**18)), (14, "100\n" + ("1 " * 100 + "\n") * 100),
])
def test_largest_valid_inputs(problem_id, text):
    assert registry.get(problem_id).run(text)


def test_registry_errors():
    with pytest.raises(UnknownProblemError):
        registry.get(99)
    fresh, problem = Registry(), registry.get(1)
    fresh.register(problem.info, problem.run)
    with pytest.raises(ValueError, match="Duplicate"):
        fresh.register(problem.info, problem.run)
