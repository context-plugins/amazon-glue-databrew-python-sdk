from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recipe import Recipe, RecipeDict


class ListRecipesResponse(SdkBaseModel):
    recipes: list[Recipe] = Field(alias="Recipes")
    """A list of recipes that are defined."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent call to retrieve the next set of results."""


class ListRecipesResponseDict(TypedDict):
    recipes: list[RecipeDict]
    next_token: NotRequired[str]
