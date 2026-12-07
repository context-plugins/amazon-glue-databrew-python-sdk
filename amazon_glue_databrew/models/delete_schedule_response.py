from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteScheduleResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the schedule that was deleted."""


class DeleteScheduleResponseDict(TypedDict):
    name: str
