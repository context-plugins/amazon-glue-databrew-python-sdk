from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recipe_step import RecipeStep, RecipeStepDict


class RecipesRequestUpdateRecipe(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the recipe."""

    steps: Optional[list[RecipeStep]] = Field(default=UNSET, alias="Steps")
    """One or more steps to be performed by the recipe. Each step consists of an action, and the conditions under which
    the action should succeed."""


class RecipesRequestUpdateRecipeDict(TypedDict):
    description: NotRequired[str]
    steps: NotRequired[list[RecipeStepDict]]
