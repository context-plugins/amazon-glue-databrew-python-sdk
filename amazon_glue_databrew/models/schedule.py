from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Schedule(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the Amazon Web Services account that owns the schedule."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who created the schedule."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the schedule was created."""

    job_names: Optional[list[str]] = Field(default=UNSET, alias="JobNames")
    """A list of jobs to be run, according to the schedule."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last modified the schedule."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time when the schedule was last modified."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the schedule."""

    cron_expression: Optional[str] = Field(default=UNSET, alias="CronExpression")
    """The dates and times when the job is to run. For more information, see Cron expressions in the Glue DataBrew
    Developer Guide."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags that have been applied to the schedule."""

    name: str = Field(alias="Name")
    """The name of the schedule."""


class ScheduleDict(TypedDict):
    account_id: NotRequired[str]
    created_by: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    job_names: NotRequired[list[str]]
    last_modified_by: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    resource_arn: NotRequired[str]
    cron_expression: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    name: str
