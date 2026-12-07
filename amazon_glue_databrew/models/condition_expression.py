from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConditionExpression(SdkBaseModel):
    condition: str = Field(alias="Condition")
    """A specific condition to apply to a recipe action. For more information, see Recipe structure in the Glue DataBrew
    Developer Guide."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A value that the condition must evaluate to for the condition to succeed."""

    target_column: str = Field(alias="TargetColumn")
    """A column to apply this condition to."""


class ConditionExpressionDict(TypedDict):
    condition: str
    value: NotRequired[str]
    target_column: str
