from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class DatabaseTableOutputOptions(SdkBaseModel):
    temp_directory: Optional[S3Location] = Field(default=UNSET, alias="TempDirectory")
    table_name: str = Field(alias="TableName")
    """A prefix for the name of a table DataBrew will create in the database."""


class DatabaseTableOutputOptionsDict(TypedDict):
    temp_directory: NotRequired[S3LocationDict]
    table_name: str
