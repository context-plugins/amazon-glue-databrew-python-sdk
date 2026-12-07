from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartJobRunResponse(SdkBaseModel):
    run_id: str = Field(alias="RunId")
    """A system-generated identifier for this particular job run."""


class StartJobRunResponseDict(TypedDict):
    run_id: str
