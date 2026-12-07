from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FilterExpression(SdkBaseModel):
    expression: str = Field(alias="Expression")
    """The expression which includes condition names followed by substitution variables, possibly grouped and combined
    with other conditions. For example, "(starts_with :prefix1 or starts_with :prefix2) and (ends_with :suffix1 or
    ends_with :suffix2)". Substitution variables should start with ':' symbol."""

    values_map: dict[str, str] = Field(alias="ValuesMap")
    """The map of substitution variable names to their values used in this filter expression."""


class FilterExpressionDict(TypedDict):
    expression: str
    values_map: dict[str, str]
