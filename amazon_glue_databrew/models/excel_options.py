from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExcelOptions(SdkBaseModel):
    sheet_names: Optional[list[str]] = Field(default=UNSET, alias="SheetNames")
    """One or more named sheets in the Excel file that will be included in the dataset."""

    sheet_indexes: Optional[list[int]] = Field(default=UNSET, alias="SheetIndexes")
    """One or more sheet numbers in the Excel file that will be included in the dataset."""

    header_row: Optional[bool] = Field(default=UNSET, alias="HeaderRow")
    """A variable that specifies whether the first row in the file is parsed as the header. If this value is false,
    column names are auto-generated."""


class ExcelOptionsDict(TypedDict):
    sheet_names: NotRequired[list[str]]
    sheet_indexes: NotRequired[list[int]]
    header_row: NotRequired[bool]
