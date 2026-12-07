from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sample import Sample, SampleDict


class ProjectsRequestUpdateProject(SdkBaseModel):
    sample: Optional[Sample] = Field(default=UNSET, alias="Sample")
    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role to be assumed for this request."""


class ProjectsRequestUpdateProjectDict(TypedDict):
    sample: NotRequired[SampleDict]
    role_arn: str
