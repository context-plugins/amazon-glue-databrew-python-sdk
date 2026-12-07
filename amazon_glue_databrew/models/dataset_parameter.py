from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .datetime_options import DatetimeOptions, DatetimeOptionsDict
from .enums.type import TypeOrStr
from .filter_expression import FilterExpression, FilterExpressionDict


class DatasetParameter(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the parameter that is used in the dataset's Amazon S3 path."""

    type_: TypeOrStr = Field(alias="Type")
    """The type of the dataset parameter, can be one of a 'String', 'Number' or 'Datetime'."""

    datetime_options: Optional[DatetimeOptions] = Field(default=UNSET, alias="DatetimeOptions")
    create_column: Optional[bool] = Field(default=UNSET, alias="CreateColumn")
    """Optional boolean value that defines whether the captured value of this parameter should be used to create a new
    column in a dataset."""

    filter: Optional[FilterExpression] = Field(default=UNSET, alias="Filter")


class DatasetParameterDict(TypedDict):
    name: str
    type_: TypeOrStr
    datetime_options: NotRequired[DatetimeOptionsDict]
    create_column: NotRequired[bool]
    filter: NotRequired[FilterExpressionDict]
