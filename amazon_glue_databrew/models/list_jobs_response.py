from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job import Job, JobDict


class ListJobsResponse(SdkBaseModel):
    jobs: list[Job] = Field(alias="Jobs")
    """A list of jobs that are defined."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent call to retrieve the next set of results."""


class ListJobsResponseDict(TypedDict):
    jobs: list[JobDict]
    next_token: NotRequired[str]
