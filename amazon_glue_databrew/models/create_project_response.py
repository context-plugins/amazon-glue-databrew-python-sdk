from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateProjectResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the project that you created."""


class CreateProjectResponseDict(TypedDict):
    name: str
