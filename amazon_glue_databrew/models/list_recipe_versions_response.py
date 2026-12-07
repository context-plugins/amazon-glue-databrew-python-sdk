from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recipe import Recipe, RecipeDict


class ListRecipeVersionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent call to retrieve the next set of results."""

    recipes: list[Recipe] = Field(alias="Recipes")
    """A list of versions for the specified recipe."""


class ListRecipeVersionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    recipes: list[RecipeDict]
