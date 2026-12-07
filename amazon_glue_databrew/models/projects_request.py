from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sample import Sample, SampleDict


class ProjectsRequest(SdkBaseModel):
    dataset_name: str = Field(alias="DatasetName")
    """The name of an existing dataset to associate this project with."""

    name: str = Field(alias="Name")
    """A unique name for the new project. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and
    space."""

    recipe_name: str = Field(alias="RecipeName")
    """The name of an existing recipe to associate with the project."""

    sample: Optional[Sample] = Field(default=UNSET, alias="Sample")
    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be assumed for this
    request."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags to apply to this project."""


class ProjectsRequestDict(TypedDict):
    dataset_name: str
    name: str
    recipe_name: str
    sample: NotRequired[SampleDict]
    role_arn: str
    tags: NotRequired[dict[str, str]]
