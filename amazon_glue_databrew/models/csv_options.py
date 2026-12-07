from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CsvOptions(SdkBaseModel):
    delimiter: Optional[str] = Field(default=UNSET, alias="Delimiter")
    """A single character that specifies the delimiter being used in the CSV file."""

    header_row: Optional[bool] = Field(default=UNSET, alias="HeaderRow")
    """A variable that specifies whether the first row in the file is parsed as the header. If this value is false,
    column names are auto-generated."""


class CsvOptionsDict(TypedDict):
    delimiter: NotRequired[str]
    header_row: NotRequired[bool]
