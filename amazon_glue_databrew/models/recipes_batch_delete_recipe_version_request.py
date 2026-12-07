from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RecipesBatchDeleteRecipeVersionRequest(SdkBaseModel):
    recipe_versions: list[str] = Field(alias="RecipeVersions")
    """An array of version identifiers, for the recipe versions to be deleted. You can specify numeric versions (X.Y) or
    LATEST_WORKING. LATEST_PUBLISHED is not supported."""


class RecipesBatchDeleteRecipeVersionRequestDict(TypedDict):
    recipe_versions: list[str]
