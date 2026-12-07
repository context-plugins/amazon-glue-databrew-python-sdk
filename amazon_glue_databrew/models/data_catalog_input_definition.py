from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class DataCatalogInputDefinition(SdkBaseModel):
    catalog_id: Optional[str] = Field(default=UNSET, alias="CatalogId")
    """The unique identifier of the Amazon Web Services account that holds the Data Catalog that stores the data."""

    database_name: str = Field(alias="DatabaseName")
    """The name of a database in the Data Catalog."""

    table_name: str = Field(alias="TableName")
    """The name of a database table in the Data Catalog. This table corresponds to a DataBrew dataset."""

    temp_directory: Optional[S3Location] = Field(default=UNSET, alias="TempDirectory")


class DataCatalogInputDefinitionDict(TypedDict):
    catalog_id: NotRequired[str]
    database_name: str
    table_name: str
    temp_directory: NotRequired[S3LocationDict]
