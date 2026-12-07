from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column_selector import ColumnSelector, ColumnSelectorDict
from .threshold import Threshold, ThresholdDict


class Rule(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the rule."""

    disabled: Optional[bool] = Field(default=UNSET, alias="Disabled")
    """A value that specifies whether the rule is disabled. Once a rule is disabled, a profile job will not validate it
    during a job run. Default value is false."""

    check_expression: str = Field(alias="CheckExpression")
    """The expression which includes column references, condition names followed by variable references, possibly
    grouped and combined with other conditions. For example, (:col1 starts_with :prefix1 or :col1 starts_with :prefix2)
    and (:col1 ends_with :suffix1 or :col1 ends_with :suffix2). Column and value references are substitution variables
    that should start with the ':' symbol. Depending on the context, substitution variables' values can be either an
    actual value or a column name. These values are defined in the SubstitutionMap. If a CheckExpression starts with a
    column reference, then ColumnSelec"""

    substitution_map: Optional[dict[str, str]] = Field(default=UNSET, alias="SubstitutionMap")
    """The map of substitution variable names to their values used in a check expression. Variable names should start
    with a ':' (colon). Variable values can either be actual values or column names. To differentiate between the two,
    column names should be enclosed in backticks, for example, ":col1": "``Column A``"."""

    threshold: Optional[Threshold] = Field(default=UNSET, alias="Threshold")
    column_selectors: Optional[list[ColumnSelector]] = Field(default=UNSET, alias="ColumnSelectors")
    """List of column selectors. Selectors can be used to select columns using a name or regular expression from the
    dataset. Rule will be applied to selected columns."""


class RuleDict(TypedDict):
    name: str
    disabled: NotRequired[bool]
    check_expression: str
    substitution_map: NotRequired[dict[str, str]]
    threshold: NotRequired[ThresholdDict]
    column_selectors: NotRequired[list[ColumnSelectorDict]]
