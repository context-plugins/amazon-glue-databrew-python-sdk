from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateRecipeResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the recipe that you created."""


class CreateRecipeResponseDict(TypedDict):
    name: str
