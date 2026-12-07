from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRulesetResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the deleted ruleset."""


class DeleteRulesetResponseDict(TypedDict):
    name: str
