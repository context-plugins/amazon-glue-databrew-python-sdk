from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_glue_data_brew_projects_api import TypeAwsGlueDataBrewProjectsApiOrStr


class Sample(SdkBaseModel):
    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The number of rows in the sample."""

    type_: TypeAwsGlueDataBrewProjectsApiOrStr = Field(alias="Type")
    """The way in which DataBrew obtains rows from a dataset."""


class SampleDict(TypedDict):
    size: NotRequired[int]
    type_: TypeAwsGlueDataBrewProjectsApiOrStr
