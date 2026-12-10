"""Problem routes."""
from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.schemas.request import RunRequest
from app.schemas.response import ErrorResponse, ProblemInfo, RunSuccess
from app.services.execution import execute
from app.services.registry import UnknownProblemError, registry
from app.validators.validation import InputError

router = APIRouter(prefix="/problems", tags=["problems"])
ERRORS = {404: {"model": ErrorResponse}, 422: {"model": ErrorResponse}}


def error(status: int, problem_id: int, exc: Exception) -> JSONResponse:
    body = ErrorResponse(problem_id=problem_id, error=str(exc))
    return JSONResponse(status_code=status, content=body.model_dump())


@router.get("", response_model=list[ProblemInfo])
def list_problems():
    return registry.all()


@router.get("/{problem_id}", response_model=ProblemInfo, responses=ERRORS)
def get_problem(problem_id: int):
    try:
        return registry.get(problem_id).info
    except UnknownProblemError as exc:
        return error(404, problem_id, exc)


# Plain "def": FastAPI runs it in a thread pool, off the event loop.
@router.post("/{problem_id}/run", response_model=RunSuccess, responses=ERRORS)
def run_problem(problem_id: int, request: RunRequest):
    try:
        output, elapsed = execute(problem_id, request.input)
    except UnknownProblemError as exc:
        return error(404, problem_id, exc)
    except InputError as exc:
        return error(422, problem_id, exc)
    return RunSuccess(problem_id=problem_id, output=output,
                      execution_time_ms=elapsed)
