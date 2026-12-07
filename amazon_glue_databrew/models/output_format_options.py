from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .csv_output_options import CsvOutputOptions, CsvOutputOptionsDict


class OutputFormatOptions(SdkBaseModel):
    csv: Optional[CsvOutputOptions] = Field(default=UNSET, alias="Csv")


class OutputFormatOptionsDict(TypedDict):
    csv: NotRequired[CsvOutputOptionsDict]
