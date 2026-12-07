from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AllowedStatistics(SdkBaseModel):
    statistics: list[str] = Field(alias="Statistics")
    """One or more column statistics to allow for columns that contain detected entities."""


class AllowedStatisticsDict(TypedDict):
    statistics: list[str]
