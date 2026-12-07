from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PublishRecipeResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the recipe that you published."""


class PublishRecipeResponseDict(TypedDict):
    name: str
