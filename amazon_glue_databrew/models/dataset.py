from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.format import FormatOrStr
from .enums.source import SourceOrStr
from .format_options import FormatOptions, FormatOptionsDict
from .input import Input, InputDict
from .path_options import PathOptions, PathOptionsDict


class Dataset(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the Amazon Web Services account that owns the dataset."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who created the dataset."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the dataset was created."""

    name: str = Field(alias="Name")
    """The unique name of the dataset."""

    format: Optional[FormatOrStr] = Field(default=UNSET, alias="Format")
    """The file format of a dataset that is created from an Amazon S3 file or folder."""

    format_options: Optional[FormatOptions] = Field(default=UNSET, alias="FormatOptions")
    input: Input = Field(alias="Input")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The last modification date and time of the dataset."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last modified the dataset."""

    source: Optional[SourceOrStr] = Field(default=UNSET, alias="Source")
    """The location of the data for the dataset, either Amazon S3 or the Glue Data Catalog."""

    path_options: Optional[PathOptions] = Field(default=UNSET, alias="PathOptions")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags that have been applied to the dataset."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The unique Amazon Resource Name (ARN) for the dataset."""


class DatasetDict(TypedDict):
    account_id: NotRequired[str]
    created_by: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    name: str
    format: NotRequired[FormatOrStr]
    format_options: NotRequired[FormatOptionsDict]
    input: InputDict
    last_modified_date: NotRequired[RFC3339DateTime]
    last_modified_by: NotRequired[str]
    source: NotRequired[SourceOrStr]
    path_options: NotRequired[PathOptionsDict]
    tags: NotRequired[dict[str, str]]
    resource_arn: NotRequired[str]
