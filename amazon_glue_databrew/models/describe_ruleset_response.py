from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .rule import Rule, RuleDict


class DescribeRulesetResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the ruleset."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the ruleset."""

    target_arn: Optional[str] = Field(default=UNSET, alias="TargetArn")
    """The Amazon Resource Name (ARN) of a resource (dataset) that the ruleset is associated with."""

    rules: Optional[list[Rule]] = Field(default=UNSET, alias="Rules")
    """A list of rules that are defined with the ruleset. A rule includes one or more checks to be validated on a
    DataBrew dataset."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the ruleset was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who created the ruleset."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last modified the ruleset."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The modification date and time of the ruleset."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) for the ruleset."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags that have been applied to the ruleset."""


class DescribeRulesetResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    target_arn: NotRequired[str]
    rules: NotRequired[list[RuleDict]]
    create_date: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    last_modified_by: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    resource_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
