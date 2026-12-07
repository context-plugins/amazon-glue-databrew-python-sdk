from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteJobResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the job that you deleted."""


class DeleteJobResponseDict(TypedDict):
    name: str
