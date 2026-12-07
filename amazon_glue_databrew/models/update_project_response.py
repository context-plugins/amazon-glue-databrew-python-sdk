from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UpdateProjectResponse(SdkBaseModel):
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time that the project was last modified."""

    name: str = Field(alias="Name")
    """The name of the project that you updated."""


class UpdateProjectResponseDict(TypedDict):
    last_modified_date: NotRequired[RFC3339DateTime]
    name: str
