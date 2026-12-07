from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDatasetResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the dataset that you deleted."""


class DeleteDatasetResponseDict(TypedDict):
    name: str
