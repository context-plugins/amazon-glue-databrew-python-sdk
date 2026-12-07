from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.format import FormatOrStr
from .enums.source_describe_dataset_response import SourceDescribeDatasetResponseOrStr
from .format_options import FormatOptions, FormatOptionsDict
from .input import Input, InputDict
from .path_options import PathOptions, PathOptionsDict


class DescribeDatasetResponse(SdkBaseModel):
    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The identifier (user name) of the user who created the dataset."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the dataset was created."""

    name: str = Field(alias="Name")
    """The name of the dataset."""

    format: Optional[FormatOrStr] = Field(default=UNSET, alias="Format")
    """The file format of a dataset that is created from an Amazon S3 file or folder."""

    format_options: Optional[FormatOptions] = Field(default=UNSET, alias="FormatOptions")
    input: Input = Field(alias="Input")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time that the dataset was last modified."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The identifier (user name) of the user who last modified the dataset."""

    source: Optional[SourceDescribeDatasetResponseOrStr] = Field(default=UNSET, alias="Source")
    """The location of the data for this dataset, Amazon S3 or the Glue Data Catalog."""

    path_options: Optional[PathOptions] = Field(default=UNSET, alias="PathOptions")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags associated with this dataset."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the dataset."""


class DescribeDatasetResponseDict(TypedDict):
    created_by: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    name: str
    format: NotRequired[FormatOrStr]
    format_options: NotRequired[FormatOptionsDict]
    input: InputDict
    last_modified_date: NotRequired[RFC3339DateTime]
    last_modified_by: NotRequired[str]
    source: NotRequired[SourceDescribeDatasetResponseOrStr]
    path_options: NotRequired[PathOptionsDict]
    tags: NotRequired[dict[str, str]]
    resource_arn: NotRequired[str]
