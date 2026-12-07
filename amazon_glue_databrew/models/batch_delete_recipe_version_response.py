from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recipe_version_error_detail import RecipeVersionErrorDetail, RecipeVersionErrorDetailDict


class BatchDeleteRecipeVersionResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the recipe that was modified."""

    errors: Optional[list[RecipeVersionErrorDetail]] = Field(default=UNSET, alias="Errors")
    """Errors, if any, that occurred while attempting to delete the recipe versions."""


class BatchDeleteRecipeVersionResponseDict(TypedDict):
    name: str
    errors: NotRequired[list[RecipeVersionErrorDetailDict]]
