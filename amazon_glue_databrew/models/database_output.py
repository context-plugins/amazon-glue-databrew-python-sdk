from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database_table_output_options import DatabaseTableOutputOptions, DatabaseTableOutputOptionsDict
from .enums.database_output_mode import DatabaseOutputModeOrStr


class DatabaseOutput(SdkBaseModel):
    glue_connection_name: str = Field(alias="GlueConnectionName")
    """The Glue connection that stores the connection information for the target database."""

    database_options: DatabaseTableOutputOptions = Field(alias="DatabaseOptions")
    database_output_mode: Optional[DatabaseOutputModeOrStr] = Field(default=UNSET, alias="DatabaseOutputMode")
    """The output mode to write into the database. Currently supported option: NEW_TABLE."""


class DatabaseOutputDict(TypedDict):
    glue_connection_name: str
    database_options: DatabaseTableOutputOptionsDict
    database_output_mode: NotRequired[DatabaseOutputModeOrStr]
