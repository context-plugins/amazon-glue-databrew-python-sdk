from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format import FormatOrStr
from .format_options import FormatOptions, FormatOptionsDict
from .input import Input, InputDict
from .path_options import PathOptions, PathOptionsDict


class DatasetsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the dataset to be created. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.),
    and space."""

    format: Optional[FormatOrStr] = Field(default=UNSET, alias="Format")
    """The file format of a dataset that is created from an Amazon S3 file or folder."""

    format_options: Optional[FormatOptions] = Field(default=UNSET, alias="FormatOptions")
    input: Input = Field(alias="Input")
    path_options: Optional[PathOptions] = Field(default=UNSET, alias="PathOptions")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags to apply to this dataset."""


class DatasetsRequestDict(TypedDict):
    name: str
    format: NotRequired[FormatOrStr]
    format_options: NotRequired[FormatOptionsDict]
    input: InputDict
    path_options: NotRequired[PathOptionsDict]
    tags: NotRequired[dict[str, str]]
