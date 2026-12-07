from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .project import Project, ProjectDict


class ListProjectsResponse(SdkBaseModel):
    projects: list[Project] = Field(alias="Projects")
    """A list of projects that are defined ."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent call to retrieve the next set of results."""


class ListProjectsResponseDict(TypedDict):
    projects: list[ProjectDict]
    next_token: NotRequired[str]
