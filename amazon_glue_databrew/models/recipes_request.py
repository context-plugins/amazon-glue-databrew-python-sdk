from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recipe_step import RecipeStep, RecipeStepDict


class RecipesRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the recipe."""

    name: str = Field(alias="Name")
    """A unique name for the recipe. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and
    space."""

    steps: list[RecipeStep] = Field(alias="Steps")
    """An array containing the steps to be performed by the recipe. Each recipe step consists of one recipe action and
    (optionally) an array of condition expressions."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags to apply to this recipe."""


class RecipesRequestDict(TypedDict):
    description: NotRequired[str]
    name: str
    steps: list[RecipeStepDict]
    tags: NotRequired[dict[str, str]]
