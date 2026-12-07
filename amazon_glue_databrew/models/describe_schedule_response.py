from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeScheduleResponse(SdkBaseModel):
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the schedule was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The identifier (user name) of the user who created the schedule."""

    job_names: Optional[list[str]] = Field(default=UNSET, alias="JobNames")
    """The name or names of one or more jobs to be run by using the schedule."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The identifier (user name) of the user who last modified the schedule."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time that the schedule was last modified."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the schedule."""

    cron_expression: Optional[str] = Field(default=UNSET, alias="CronExpression")
    """The date or dates and time or times when the jobs are to be run for the schedule. For more information, see Cron
    expressions in the Glue DataBrew Developer Guide."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags associated with this schedule."""

    name: str = Field(alias="Name")
    """The name of the schedule."""


class DescribeScheduleResponseDict(TypedDict):
    create_date: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    job_names: NotRequired[list[str]]
    last_modified_by: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    resource_arn: NotRequired[str]
    cron_expression: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    name: str
