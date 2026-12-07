from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_glue_data_brew_rulesets_api import TypeAwsGlueDataBrewRulesetsApiOrStr
from .enums.unit import UnitOrStr


class Threshold(SdkBaseModel):
    value: float = Field(alias="Value")
    """The value of a threshold."""

    type_: Optional[TypeAwsGlueDataBrewRulesetsApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of a threshold. Used for comparison of an actual count of rows that satisfy the rule to the threshold
    value."""

    unit: Optional[UnitOrStr] = Field(default=UNSET, alias="Unit")
    """Unit of threshold value. Can be either a COUNT or PERCENTAGE of the full sample size used for validation."""


class ThresholdDict(TypedDict):
    value: float
    type_: NotRequired[TypeAwsGlueDataBrewRulesetsApiOrStr]
    unit: NotRequired[UnitOrStr]
