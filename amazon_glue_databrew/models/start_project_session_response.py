from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartProjectSessionResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the project to be acted upon."""

    client_session_id: Optional[str] = Field(default=UNSET, alias="ClientSessionId")
    """A system-generated identifier for the session."""


class StartProjectSessionResponseDict(TypedDict):
    name: str
    client_session_id: NotRequired[str]
