from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.order import OrderOrStr
from .enums.ordered_by import OrderedByOrStr


class FilesLimit(SdkBaseModel):
    max_files: int = Field(alias="MaxFiles")
    """The number of Amazon S3 files to select."""

    ordered_by: Optional[OrderedByOrStr] = Field(default=UNSET, alias="OrderedBy")
    """A criteria to use for Amazon S3 files sorting before their selection. By default uses LAST_MODIFIED_DATE as a
    sorting criteria. Currently it's the only allowed value."""

    order: Optional[OrderOrStr] = Field(default=UNSET, alias="Order")
    """A criteria to use for Amazon S3 files sorting before their selection. By default uses DESCENDING order, i.e. most
    recent files are selected first. Another possible value is ASCENDING."""


class FilesLimitDict(TypedDict):
    max_files: int
    ordered_by: NotRequired[OrderedByOrStr]
    order: NotRequired[OrderOrStr]
