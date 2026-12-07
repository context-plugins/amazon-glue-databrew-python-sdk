from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schedule import Schedule, ScheduleDict


class ListSchedulesResponse(SdkBaseModel):
    schedules: list[Schedule] = Field(alias="Schedules")
    """A list of schedules that are defined."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent call to retrieve the next set of results."""


class ListSchedulesResponseDict(TypedDict):
    schedules: list[ScheduleDict]
    next_token: NotRequired[str]
