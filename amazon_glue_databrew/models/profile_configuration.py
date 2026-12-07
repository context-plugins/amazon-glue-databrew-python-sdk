from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column_selector import ColumnSelector, ColumnSelectorDict
from .column_statistics_configuration import ColumnStatisticsConfiguration, ColumnStatisticsConfigurationDict
from .entity_detector_configuration import EntityDetectorConfiguration, EntityDetectorConfigurationDict
from .statistics_configuration import StatisticsConfiguration, StatisticsConfigurationDict


class ProfileConfiguration(SdkBaseModel):
    dataset_statistics_configuration: Optional[StatisticsConfiguration] = Field(
        default=UNSET, alias="DatasetStatisticsConfiguration"
    )
    profile_columns: Optional[list[ColumnSelector]] = Field(default=UNSET, alias="ProfileColumns")
    """List of column selectors. ProfileColumns can be used to select columns from the dataset. When ProfileColumns is
    undefined, the profile job will profile all supported columns."""

    column_statistics_configurations: Optional[list[ColumnStatisticsConfiguration]] = Field(
        default=UNSET, alias="ColumnStatisticsConfigurations"
    )
    """List of configurations for column evaluations. ColumnStatisticsConfigurations are used to select evaluations and
    override parameters of evaluations for particular columns. When ColumnStatisticsConfigurations is undefined, the
    profile job will profile all supported columns and run all supported evaluations."""

    entity_detector_configuration: Optional[EntityDetectorConfiguration] = Field(
        default=UNSET, alias="EntityDetectorConfiguration"
    )


class ProfileConfigurationDict(TypedDict):
    dataset_statistics_configuration: NotRequired[StatisticsConfigurationDict]
    profile_columns: NotRequired[list[ColumnSelectorDict]]
    column_statistics_configurations: NotRequired[list[ColumnStatisticsConfigurationDict]]
    entity_detector_configuration: NotRequired[EntityDetectorConfigurationDict]
