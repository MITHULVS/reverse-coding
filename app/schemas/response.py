
"""Response models."""

from typing import Literal

from pydantic import BaseModel


class SampleIO(BaseModel):
    input: str
    output: str


class ProblemInfo(BaseModel):
    id: int
    title: str
    input_format: str
    output_format: str
    constraints: list[str]
    samples: list[SampleIO]


class RunSuccess(BaseModel):
    problem_id: int
    status: Literal["success"] = "success"
    output: str
    execution_time_ms: float


class ErrorResponse(BaseModel):
    problem_id: int | None
    status: Literal["error"] = "error"
    error: str
