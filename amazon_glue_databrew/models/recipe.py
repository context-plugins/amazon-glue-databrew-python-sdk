from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .recipe_step import RecipeStep, RecipeStepDict


class Recipe(SdkBaseModel):
    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who created the recipe."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the recipe was created."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last modified the recipe."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The last modification date and time of the recipe."""

    project_name: Optional[str] = Field(default=UNSET, alias="ProjectName")
    """The name of the project that the recipe is associated with."""

    published_by: Optional[str] = Field(default=UNSET, alias="PublishedBy")
    """The Amazon Resource Name (ARN) of the user who published the recipe."""

    published_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="PublishedDate")
    """The date and time when the recipe was published."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the recipe."""

    name: str = Field(alias="Name")
    """The unique name for the recipe."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) for the recipe."""

    steps: Optional[list[RecipeStep]] = Field(default=UNSET, alias="Steps")
    """A list of steps that are defined by the recipe."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags that have been applied to the recipe."""

    recipe_version: Optional[str] = Field(default=UNSET, alias="RecipeVersion")
    """The identifier for the version for the recipe. Must be one of the following: Numeric version (X.Y) - X and Y
    stand for major and minor version numbers. The maximum length of each is 6 digits, and neither can be negative
    values. Both X and Y are required, and "0.0" isn't a valid version. LATEST_WORKING - the most recent valid version
    being developed in a DataBrew project. LATEST_PUBLISHED - the most recent published version."""


class RecipeDict(TypedDict):
    created_by: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    last_modified_by: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    project_name: NotRequired[str]
    published_by: NotRequired[str]
    published_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    name: str
    resource_arn: NotRequired[str]
    steps: NotRequired[list[RecipeStepDict]]
    tags: NotRequired[dict[str, str]]
    recipe_version: NotRequired[str]
