from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateDatasetResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the dataset that you created."""


class CreateDatasetResponseDict(TypedDict):
    name: str
