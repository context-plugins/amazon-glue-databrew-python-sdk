from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RulesetItem(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the Amazon Web Services account that owns the ruleset."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who created the ruleset."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the ruleset was created."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the ruleset."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last modified the ruleset."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The modification date and time of the ruleset."""

    name: str = Field(alias="Name")
    """The name of the ruleset."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) for the ruleset."""

    rule_count: Optional[int] = Field(default=UNSET, alias="RuleCount")
    """The number of rules that are defined in the ruleset."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags that have been applied to the ruleset."""

    target_arn: str = Field(alias="TargetArn")
    """The Amazon Resource Name (ARN) of a resource (dataset) that the ruleset is associated with."""


class RulesetItemDict(TypedDict):
    account_id: NotRequired[str]
    created_by: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    last_modified_by: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    name: str
    resource_arn: NotRequired[str]
    rule_count: NotRequired[int]
    tags: NotRequired[dict[str, str]]
    target_arn: str
