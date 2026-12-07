from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_catalog_input_definition import DataCatalogInputDefinition, DataCatalogInputDefinitionDict
from .database_input_definition import DatabaseInputDefinition, DatabaseInputDefinitionDict
from .metadata import Metadata, MetadataDict
from .s3_location import S3Location, S3LocationDict


class Input(SdkBaseModel):
    s3_input_definition: Optional[S3Location] = Field(default=UNSET, alias="S3InputDefinition")
    data_catalog_input_definition: Optional[DataCatalogInputDefinition] = Field(
        default=UNSET, alias="DataCatalogInputDefinition"
    )
    database_input_definition: Optional[DatabaseInputDefinition] = Field(default=UNSET, alias="DatabaseInputDefinition")
    metadata: Optional[Metadata] = Field(default=UNSET, alias="Metadata")


class InputDict(TypedDict):
    s3_input_definition: NotRequired[S3LocationDict]
    data_catalog_input_definition: NotRequired[DataCatalogInputDefinitionDict]
    database_input_definition: NotRequired[DatabaseInputDefinitionDict]
    metadata: NotRequired[MetadataDict]
