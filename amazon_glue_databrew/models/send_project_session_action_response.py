from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendProjectSessionActionResponse(SdkBaseModel):
    result: Optional[str] = Field(default=UNSET, alias="Result")
    """A message indicating the result of performing the action."""

    name: str = Field(alias="Name")
    """The name of the project that was affected by the action."""

    action_id: Optional[int] = Field(default=UNSET, alias="ActionId")
    """A unique identifier for the action that was performed."""


class SendProjectSessionActionResponseDict(TypedDict):
    result: NotRequired[str]
    name: str
    action_id: NotRequired[int]
