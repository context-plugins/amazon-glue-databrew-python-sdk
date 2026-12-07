from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchedulesRequestUpdateSchedule(SdkBaseModel):
    job_names: Optional[list[str]] = Field(default=UNSET, alias="JobNames")
    """The name or names of one or more jobs to be run for this schedule."""

    cron_expression: str = Field(alias="CronExpression")
    """The date or dates and time or times when the jobs are to be run. For more information, see Cron expressions in
    the Glue DataBrew Developer Guide."""


class SchedulesRequestUpdateScheduleDict(TypedDict):
    job_names: NotRequired[list[str]]
    cron_expression: str
