from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analytics import AnalyticsOrStr


class ViewFrame(SdkBaseModel):
    start_column_index: int = Field(alias="StartColumnIndex")
    """The starting index for the range of columns to return in the view frame."""

    column_range: Optional[int] = Field(default=UNSET, alias="ColumnRange")
    """The number of columns to include in the view frame, beginning with the StartColumnIndex value and ignoring any
    columns in the HiddenColumns list."""

    hidden_columns: Optional[list[str]] = Field(default=UNSET, alias="HiddenColumns")
    """A list of columns to hide in the view frame."""

    start_row_index: Optional[int] = Field(default=UNSET, alias="StartRowIndex")
    """The starting index for the range of rows to return in the view frame."""

    row_range: Optional[int] = Field(default=UNSET, alias="RowRange")
    """The number of rows to include in the view frame, beginning with the StartRowIndex value."""

    analytics: Optional[AnalyticsOrStr] = Field(default=UNSET, alias="Analytics")
    """Controls if analytics computation is enabled or disabled. Enabled by default."""


class ViewFrameDict(TypedDict):
    start_column_index: int
    column_range: NotRequired[int]
    hidden_columns: NotRequired[list[str]]
    start_row_index: NotRequired[int]
    row_range: NotRequired[int]
    analytics: NotRequired[AnalyticsOrStr]
