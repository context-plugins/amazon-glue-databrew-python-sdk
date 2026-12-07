from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateRecipeJobResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the job that you updated."""


class UpdateRecipeJobResponseDict(TypedDict):
    name: str
