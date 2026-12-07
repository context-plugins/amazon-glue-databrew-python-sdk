from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecipeVersionErrorDetail(SdkBaseModel):
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The HTTP status code for the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The text of the error message."""

    recipe_version: Optional[str] = Field(default=UNSET, alias="RecipeVersion")
    """The identifier for the recipe version associated with this error."""


class RecipeVersionErrorDetailDict(TypedDict):
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    recipe_version: NotRequired[str]
