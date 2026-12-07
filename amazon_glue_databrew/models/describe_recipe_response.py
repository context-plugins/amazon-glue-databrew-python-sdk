from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .recipe_step import RecipeStep, RecipeStepDict


class DescribeRecipeResponse(SdkBaseModel):
    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The identifier (user name) of the user who created the recipe."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the recipe was created."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The identifier (user name) of the user who last modified the recipe."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time that the recipe was last modified."""

    project_name: Optional[str] = Field(default=UNSET, alias="ProjectName")
    """The name of the project associated with this recipe."""

    published_by: Optional[str] = Field(default=UNSET, alias="PublishedBy")
    """The identifier (user name) of the user who last published the recipe."""

    published_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="PublishedDate")
    """The date and time when the recipe was last published."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the recipe."""

    name: str = Field(alias="Name")
    """The name of the recipe."""

    steps: Optional[list[RecipeStep]] = Field(default=UNSET, alias="Steps")
    """One or more steps to be performed by the recipe. Each step consists of an action, and the conditions under which
    the action should succeed."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags associated with this project."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The ARN of the recipe."""

    recipe_version: Optional[str] = Field(default=UNSET, alias="RecipeVersion")
    """The recipe version identifier."""


class DescribeRecipeResponseDict(TypedDict):
    created_by: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    last_modified_by: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    project_name: NotRequired[str]
    published_by: NotRequired[str]
    published_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    name: str
    steps: NotRequired[list[RecipeStepDict]]
    tags: NotRequired[dict[str, str]]
    resource_arn: NotRequired[str]
    recipe_version: NotRequired[str]
