from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecipeAction(SdkBaseModel):
    operation: str = Field(alias="Operation")
    """The name of a valid DataBrew transformation to be performed on the data."""

    parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="Parameters")
    """Contextual parameters for the transformation."""


class RecipeActionDict(TypedDict):
    operation: str
    parameters: NotRequired[dict[str, str]]
