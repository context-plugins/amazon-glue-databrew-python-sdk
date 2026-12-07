from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateProfileJobResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the job that was updated."""


class UpdateProfileJobResponseDict(TypedDict):
    name: str
