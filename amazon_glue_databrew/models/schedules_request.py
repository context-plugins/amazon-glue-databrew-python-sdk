from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchedulesRequest(SdkBaseModel):
    job_names: Optional[list[str]] = Field(default=UNSET, alias="JobNames")
    """The name or names of one or more jobs to be run."""

    cron_expression: str = Field(alias="CronExpression")
    """The date or dates and time or times when the jobs are to be run. For more information, see Cron expressions in
    the Glue DataBrew Developer Guide."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags to apply to this schedule."""

    name: str = Field(alias="Name")
    """A unique name for the schedule. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and
    space."""


class SchedulesRequestDict(TypedDict):
    job_names: NotRequired[list[str]]
    cron_expression: str
    tags: NotRequired[dict[str, str]]
    name: str
