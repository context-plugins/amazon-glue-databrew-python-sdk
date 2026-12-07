from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database_table_output_options import DatabaseTableOutputOptions, DatabaseTableOutputOptionsDict
from .s3_table_output_options import S3TableOutputOptions, S3TableOutputOptionsDict


class DataCatalogOutput(SdkBaseModel):
    catalog_id: Optional[str] = Field(default=UNSET, alias="CatalogId")
    """The unique identifier of the Amazon Web Services account that holds the Data Catalog that stores the data."""

    database_name: str = Field(alias="DatabaseName")
    """The name of a database in the Data Catalog."""

    table_name: str = Field(alias="TableName")
    """The name of a table in the Data Catalog."""

    s3_options: Optional[S3TableOutputOptions] = Field(default=UNSET, alias="S3Options")
    database_options: Optional[DatabaseTableOutputOptions] = Field(default=UNSET, alias="DatabaseOptions")
    overwrite: Optional[bool] = Field(default=UNSET, alias="Overwrite")
    """A value that, if true, means that any data in the location specified for output is overwritten with new output.
    Not supported with DatabaseOptions."""


class DataCatalogOutputDict(TypedDict):
    catalog_id: NotRequired[str]
    database_name: str
    table_name: str
    s3_options: NotRequired[S3TableOutputOptionsDict]
    database_options: NotRequired[DatabaseTableOutputOptionsDict]
    overwrite: NotRequired[bool]
