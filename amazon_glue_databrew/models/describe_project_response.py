from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.session_status import SessionStatusOrStr
from .sample import Sample, SampleDict


class DescribeProjectResponse(SdkBaseModel):
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the project was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The identifier (user name) of the user who created the project."""

    dataset_name: Optional[str] = Field(default=UNSET, alias="DatasetName")
    """The dataset associated with the project."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time that the project was last modified."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The identifier (user name) of the user who last modified the project."""

    name: str = Field(alias="Name")
    """The name of the project."""

    recipe_name: Optional[str] = Field(default=UNSET, alias="RecipeName")
    """The recipe associated with this job."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the project."""

    sample: Optional[Sample] = Field(default=UNSET, alias="Sample")
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags associated with this project."""

    session_status: Optional[SessionStatusOrStr] = Field(default=UNSET, alias="SessionStatus")
    """Describes the current state of the session: PROVISIONING - allocating resources for the session. INITIALIZING -
    getting the session ready for first use. ASSIGNED - the session is ready for use."""

    opened_by: Optional[str] = Field(default=UNSET, alias="OpenedBy")
    """The identifier (user name) of the user that opened the project for use."""

    open_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="OpenDate")
    """The date and time when the project was opened."""


class DescribeProjectResponseDict(TypedDict):
    create_date: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    dataset_name: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    last_modified_by: NotRequired[str]
    name: str
    recipe_name: NotRequired[str]
    resource_arn: NotRequired[str]
    sample: NotRequired[SampleDict]
    role_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    session_status: NotRequired[SessionStatusOrStr]
    opened_by: NotRequired[str]
    open_date: NotRequired[RFC3339DateTime]
