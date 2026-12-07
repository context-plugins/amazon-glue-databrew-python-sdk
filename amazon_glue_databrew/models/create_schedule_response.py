from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateScheduleResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the schedule that was created."""


class CreateScheduleResponseDict(TypedDict):
    name: str
