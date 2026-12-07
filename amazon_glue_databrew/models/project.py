from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .sample import Sample, SampleDict


class Project(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the Amazon Web Services account that owns the project."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the project was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who crated the project."""

    dataset_name: Optional[str] = Field(default=UNSET, alias="DatasetName")
    """The dataset that the project is to act upon."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The last modification date and time for the project."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last modified the project."""

    name: str = Field(alias="Name")
    """The unique name of a project."""

    recipe_name: str = Field(alias="RecipeName")
    """The name of a recipe that will be developed during a project session."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) for the project."""

    sample: Optional[Sample] = Field(default=UNSET, alias="Sample")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags that have been applied to the project."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the role that will be assumed for this project."""

    opened_by: Optional[str] = Field(default=UNSET, alias="OpenedBy")
    """The Amazon Resource Name (ARN) of the user that opened the project for use."""

    open_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="OpenDate")
    """The date and time when the project was opened."""


class ProjectDict(TypedDict):
    account_id: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    dataset_name: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    last_modified_by: NotRequired[str]
    name: str
    recipe_name: str
    resource_arn: NotRequired[str]
    sample: NotRequired[SampleDict]
    tags: NotRequired[dict[str, str]]
    role_arn: NotRequired[str]
    opened_by: NotRequired[str]
    open_date: NotRequired[RFC3339DateTime]
