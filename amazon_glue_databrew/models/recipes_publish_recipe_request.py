from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecipesPublishRecipeRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the recipe to be published, for this version of the recipe."""


class RecipesPublishRecipeRequestDict(TypedDict):
    description: NotRequired[str]
