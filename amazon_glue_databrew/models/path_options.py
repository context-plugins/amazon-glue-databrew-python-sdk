from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dataset_parameter import DatasetParameter, DatasetParameterDict
from .files_limit import FilesLimit, FilesLimitDict
from .filter_expression import FilterExpression, FilterExpressionDict


class PathOptions(SdkBaseModel):
    last_modified_date_condition: Optional[FilterExpression] = Field(default=UNSET, alias="LastModifiedDateCondition")
    files_limit: Optional[FilesLimit] = Field(default=UNSET, alias="FilesLimit")
    parameters: Optional[dict[str, DatasetParameter]] = Field(default=UNSET, alias="Parameters")
    """A structure that maps names of parameters used in the Amazon S3 path of a dataset to their definitions."""


class PathOptionsDict(TypedDict):
    last_modified_date_condition: NotRequired[FilterExpressionDict]
    files_limit: NotRequired[FilesLimitDict]
    parameters: NotRequired[dict[str, DatasetParameterDict]]
