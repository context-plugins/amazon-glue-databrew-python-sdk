from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ruleset_item import RulesetItem, RulesetItemDict


class ListRulesetsResponse(SdkBaseModel):
    rulesets: list[RulesetItem] = Field(alias="Rulesets")
    """A list of RulesetItem. RulesetItem contains meta data of a ruleset."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent call to retrieve the next set of results."""


class ListRulesetsResponseDict(TypedDict):
    rulesets: list[RulesetItemDict]
    next_token: NotRequired[str]
