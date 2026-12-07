from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateProfileJobResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the job that was created."""


class CreateProfileJobResponseDict(TypedDict):
    name: str
