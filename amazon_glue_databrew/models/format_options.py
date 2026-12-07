from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .csv_options import CsvOptions, CsvOptionsDict
from .excel_options import ExcelOptions, ExcelOptionsDict
from .json_options import JsonOptions, JsonOptionsDict


class FormatOptions(SdkBaseModel):
    json_value: Optional[JsonOptions] = Field(default=UNSET, alias="Json")
    excel: Optional[ExcelOptions] = Field(default=UNSET, alias="Excel")
    csv: Optional[CsvOptions] = Field(default=UNSET, alias="Csv")


class FormatOptionsDict(TypedDict):
    json_value: NotRequired[JsonOptionsDict]
    excel: NotRequired[ExcelOptionsDict]
    csv: NotRequired[CsvOptionsDict]
