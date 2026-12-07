from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule import Rule, RuleDict


class RulesetsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the ruleset to be created. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.),
    and space."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the ruleset."""

    target_arn: str = Field(alias="TargetArn")
    """The Amazon Resource Name (ARN) of a resource (dataset) that the ruleset is associated with."""

    rules: list[Rule] = Field(alias="Rules")
    """A list of rules that are defined with the ruleset. A rule includes one or more checks to be validated on a
    DataBrew dataset."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags to apply to the ruleset."""


class RulesetsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    target_arn: str
    rules: list[RuleDict]
    tags: NotRequired[dict[str, str]]
