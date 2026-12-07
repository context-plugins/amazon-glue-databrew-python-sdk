from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DatetimeOptions(SdkBaseModel):
    format: str = Field(alias="Format")
    """Required option, that defines the datetime format used for a date parameter in the Amazon S3 path. Should use
    only supported datetime specifiers and separation characters, all literal a-z or A-Z characters should be escaped
    with single quotes. E.g. "MM.dd.yyyy-'at'-HH:mm"."""

    timezone_offset: Optional[str] = Field(default=UNSET, alias="TimezoneOffset")
    """Optional value for a timezone offset of the datetime parameter value in the Amazon S3 path. Shouldn't be used if
    Format for this parameter includes timezone fields. If no offset specified, UTC is assumed."""

    locale_code: Optional[str] = Field(default=UNSET, alias="LocaleCode")
    """Optional value for a non-US locale code, needed for correct interpretation of some date formats."""


class DatetimeOptionsDict(TypedDict):
    format: str
    timezone_offset: NotRequired[str]
    locale_code: NotRequired[str]
