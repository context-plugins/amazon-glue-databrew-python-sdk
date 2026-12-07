from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateScheduleResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the schedule that was updated."""


class UpdateScheduleResponseDict(TypedDict):
    name: str
