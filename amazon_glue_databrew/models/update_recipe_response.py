from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateRecipeResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the recipe that was updated."""


class UpdateRecipeResponseDict(TypedDict):
    name: str
