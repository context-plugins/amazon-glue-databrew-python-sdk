from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateRulesetResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The unique name of the created ruleset."""


class CreateRulesetResponseDict(TypedDict):
    name: str
