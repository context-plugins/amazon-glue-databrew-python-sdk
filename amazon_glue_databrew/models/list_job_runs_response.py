from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_run import JobRun, JobRunDict


class ListJobRunsResponse(SdkBaseModel):
    job_runs: list[JobRun] = Field(alias="JobRuns")
    """A list of job runs that have occurred for the specified job."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent call to retrieve the next set of results."""


class ListJobRunsResponseDict(TypedDict):
    job_runs: list[JobRunDict]
    next_token: NotRequired[str]
