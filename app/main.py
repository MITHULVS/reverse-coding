
"""FastAPI application entry point."""

import logging
import os

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from scalar_fastapi import get_scalar_api_reference

from app.api.problems import router


logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title="Reverse Coding Challenge API",
    version="1.0.0",
)

# CORS configuration
allowed_origins = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", "*").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

# Register API routes
app.include_router(router, prefix="/api")


@app.get("/api/health")
async def health() -> dict[str, str]:
    """Liveness check."""
    return {"status": "healthy"}


@app.get("/scalar", include_in_schema=False)
async def scalar_docs():
    """Serve interactive API documentation powered by Scalar."""
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=f"{app.title} - API Reference",
    )


@app.exception_handler(RequestValidationError)
async def bad_request(
    request: Request,
    exc: RequestValidationError,
):
    """Return malformed requests in the standard error shape."""

    raw = request.path_params.get("problem_id", "")

    first = exc.errors()[0]
    field = ".".join(str(part) for part in first["loc"])

    return JSONResponse(
        status_code=422,
        content={
            "problem_id": (
                int(raw)
                if raw.isdecimal() and len(raw) < 10
                else None
            ),
            "status": "error",
            "error": f"{field}: {first['msg']}",
        },
    )


@app.exception_handler(Exception)
async def internal_error(
    request: Request,
    exc: Exception,
):
    """Log the details; never send a stack trace to participants."""

    logging.error(
        "Unhandled error",
        exc_info=(type(exc), exc, exc.__traceback__),
    )

    return JSONResponse(
        status_code=500,
        content={
            "problem_id": None,
            "status": "error",
            "error": "Internal server error",
        },
    )
