from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column_selector import ColumnSelector, ColumnSelectorDict
from .statistics_configuration import StatisticsConfiguration, StatisticsConfigurationDict


class ColumnStatisticsConfiguration(SdkBaseModel):
    selectors: Optional[list[ColumnSelector]] = Field(default=UNSET, alias="Selectors")
    """List of column selectors. Selectors can be used to select columns from the dataset. When selectors are undefined,
    configuration will be applied to all supported columns."""

    statistics: StatisticsConfiguration = Field(alias="Statistics")


class ColumnStatisticsConfigurationDict(TypedDict):
    selectors: NotRequired[list[ColumnSelectorDict]]
    statistics: StatisticsConfigurationDict
