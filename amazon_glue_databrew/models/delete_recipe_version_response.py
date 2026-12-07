from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRecipeVersionResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the recipe that was deleted."""

    recipe_version: str = Field(alias="RecipeVersion")
    """The version of the recipe that was deleted."""


class DeleteRecipeVersionResponseDict(TypedDict):
    name: str
    recipe_version: str
