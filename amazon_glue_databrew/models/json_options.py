from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JsonOptions(SdkBaseModel):
    multi_line: Optional[bool] = Field(default=UNSET, alias="MultiLine")
    """A value that specifies whether JSON input contains embedded new line characters."""


class JsonOptionsDict(TypedDict):
    multi_line: NotRequired[bool]
