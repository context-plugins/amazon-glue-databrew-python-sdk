from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule import Rule, RuleDict


class RulesetsRequestUpdateRuleset(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the ruleset."""

    rules: list[Rule] = Field(alias="Rules")
    """A list of rules that are defined with the ruleset. A rule includes one or more checks to be validated on a
    DataBrew dataset."""


class RulesetsRequestUpdateRulesetDict(TypedDict):
    description: NotRequired[str]
    rules: list[RuleDict]
