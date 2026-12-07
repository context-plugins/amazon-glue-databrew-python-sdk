from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.validation_mode import ValidationModeOrStr


class ValidationConfiguration(SdkBaseModel):
    ruleset_arn: str = Field(alias="RulesetArn")
    """The Amazon Resource Name (ARN) for the ruleset to be validated in the profile job. The TargetArn of the selected
    ruleset should be the same as the Amazon Resource Name (ARN) of the dataset that is associated with the profile
    job."""

    validation_mode: Optional[ValidationModeOrStr] = Field(default=UNSET, alias="ValidationMode")
    """Mode of data quality validation. Default mode is “CHECK_ALL” which verifies all rules defined in the selected
    ruleset."""


class ValidationConfigurationDict(TypedDict):
    ruleset_arn: str
    validation_mode: NotRequired[ValidationModeOrStr]
