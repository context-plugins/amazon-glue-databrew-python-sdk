from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StatisticOverride(SdkBaseModel):
    statistic: str = Field(alias="Statistic")
    """The name of an evaluation"""

    parameters: dict[str, str] = Field(alias="Parameters")
    """A map that includes overrides of an evaluation’s parameters."""


class StatisticOverrideDict(TypedDict):
    statistic: str
    parameters: dict[str, str]
