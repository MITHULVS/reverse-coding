"""Request models."""
import os

from pydantic import BaseModel, ConfigDict, Field

MAX_INPUT_CHARS = int(os.getenv("MAX_INPUT_CHARS", "150000"))


class RunRequest(BaseModel):
    """Plain-text input typed by a participant."""

    model_config = ConfigDict(extra="forbid")
    input: str = Field(max_length=MAX_INPUT_CHARS)
