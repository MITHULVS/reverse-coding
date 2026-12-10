"""Run a registered problem and time it."""
from time import perf_counter

from app.services.registry import registry


def execute(problem_id: int, text: str) -> tuple[str, float]:
    problem = registry.get(problem_id)
    start = perf_counter()
    output = problem.run(text)
    return output, round((perf_counter() - start) * 1000, 3)
