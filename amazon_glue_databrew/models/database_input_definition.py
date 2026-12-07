from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class DatabaseInputDefinition(SdkBaseModel):
    glue_connection_name: str = Field(alias="GlueConnectionName")
    """The Glue Connection that stores the connection information for the target database."""

    database_table_name: Optional[str] = Field(default=UNSET, alias="DatabaseTableName")
    """The table within the target database."""

    temp_directory: Optional[S3Location] = Field(default=UNSET, alias="TempDirectory")
    query_string: Optional[str] = Field(default=UNSET, alias="QueryString")
    """Custom SQL to run against the provided Glue connection. This SQL will be used as the input for DataBrew projects
    and jobs."""


class DatabaseInputDefinitionDict(TypedDict):
    glue_connection_name: str
    database_table_name: NotRequired[str]
    temp_directory: NotRequired[S3LocationDict]
    query_string: NotRequired[str]
