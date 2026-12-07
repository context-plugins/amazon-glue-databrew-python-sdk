from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopJobRunResponse(SdkBaseModel):
    run_id: str = Field(alias="RunId")
    """The ID of the job run that you stopped."""


class StopJobRunResponseDict(TypedDict):
    run_id: str
