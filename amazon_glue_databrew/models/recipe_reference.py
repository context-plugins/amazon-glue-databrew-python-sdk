from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecipeReference(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the recipe."""

    recipe_version: Optional[str] = Field(default=UNSET, alias="RecipeVersion")
    """The identifier for the version for the recipe."""


class RecipeReferenceDict(TypedDict):
    name: str
    recipe_version: NotRequired[str]
