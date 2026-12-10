"""Central mapping of problem IDs to metadata and trusted functions."""
from collections.abc import Callable
from dataclasses import dataclass

from app.problems import (
    problem_01, problem_02, problem_03, problem_04, problem_05, problem_06,
    problem_07, problem_08, problem_09, problem_10, problem_11, problem_12,
    problem_13, problem_14,
)
from app.problems.metadata import METADATA
from app.schemas.response import ProblemInfo


class UnknownProblemError(LookupError):
    """Raised for an ID that is not registered."""


@dataclass(frozen=True)
class Problem:
    info: ProblemInfo
    run: Callable[[str], str]


class Registry:
    def __init__(self) -> None:
        self._problems: dict[int, Problem] = {}

    def register(self, info: ProblemInfo, run: Callable[[str], str]) -> None:
        if info.id in self._problems:
            raise ValueError(f"Duplicate problem ID {info.id}")
        self._problems[info.id] = Problem(info, run)

    def get(self, problem_id: int) -> Problem:
        try:
            return self._problems[problem_id]
        except KeyError:
            raise UnknownProblemError(
                f"Unknown problem ID {problem_id}") from None

    def all(self) -> list[ProblemInfo]:
        return [self._problems[key].info for key in sorted(self._problems)]


registry = Registry()
_MODULES = (
    problem_01, problem_02, problem_03, problem_04, problem_05, problem_06,
    problem_07, problem_08, problem_09, problem_10, problem_11, problem_12,
    problem_13, problem_14,
)
for _info, _module in zip(METADATA, _MODULES, strict=True):
    registry.register(_info, _module.run)
