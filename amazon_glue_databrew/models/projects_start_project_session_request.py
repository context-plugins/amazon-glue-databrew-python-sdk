from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProjectsStartProjectSessionRequest(SdkBaseModel):
    assume_control: Optional[bool] = Field(default=UNSET, alias="AssumeControl")
    """A value that, if true, enables you to take control of a session, even if a different client is currently
    accessing the project."""


class ProjectsStartProjectSessionRequestDict(TypedDict):
    assume_control: NotRequired[bool]
