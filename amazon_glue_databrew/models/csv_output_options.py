from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CsvOutputOptions(SdkBaseModel):
    delimiter: Optional[str] = Field(default=UNSET, alias="Delimiter")
    """A single character that specifies the delimiter used to create CSV job output."""


class CsvOutputOptionsDict(TypedDict):
    delimiter: NotRequired[str]
