from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteProjectResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the project that you deleted."""


class DeleteProjectResponseDict(TypedDict):
    name: str
