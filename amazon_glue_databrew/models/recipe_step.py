from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_expression import ConditionExpression, ConditionExpressionDict
from .recipe_action import RecipeAction, RecipeActionDict


class RecipeStep(SdkBaseModel):
    action: RecipeAction = Field(alias="Action")
    condition_expressions: Optional[list[ConditionExpression]] = Field(default=UNSET, alias="ConditionExpressions")
    """One or more conditions that must be met for the recipe step to succeed. All of the conditions in the array must
    be met. In other words, all of the conditions must be combined using a logical AND operation."""


class RecipeStepDict(TypedDict):
    action: RecipeActionDict
    condition_expressions: NotRequired[list[ConditionExpressionDict]]
