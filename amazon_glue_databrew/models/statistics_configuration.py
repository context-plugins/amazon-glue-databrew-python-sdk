from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .statistic_override import StatisticOverride, StatisticOverrideDict


class StatisticsConfiguration(SdkBaseModel):
    included_statistics: Optional[list[str]] = Field(default=UNSET, alias="IncludedStatistics")
    """List of included evaluations. When the list is undefined, all supported evaluations will be included."""

    overrides: Optional[list[StatisticOverride]] = Field(default=UNSET, alias="Overrides")
    """List of overrides for evaluations."""


class StatisticsConfigurationDict(TypedDict):
    included_statistics: NotRequired[list[str]]
    overrides: NotRequired[list[StatisticOverrideDict]]
