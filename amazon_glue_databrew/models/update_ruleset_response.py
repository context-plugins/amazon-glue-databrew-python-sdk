from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateRulesetResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the updated ruleset."""


class UpdateRulesetResponseDict(TypedDict):
    name: str
