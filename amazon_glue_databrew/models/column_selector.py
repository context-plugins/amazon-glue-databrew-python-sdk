from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ColumnSelector(SdkBaseModel):
    regex: Optional[str] = Field(default=UNSET, alias="Regex")
    """A regular expression for selecting a column from a dataset."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a column from a dataset."""


class ColumnSelectorDict(TypedDict):
    regex: NotRequired[str]
    name: NotRequired[str]
