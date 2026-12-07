from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsGlueDataBrewRulesetsApi(str, Enum):
    """The type of a threshold. Used for comparison of an actual count of rows that satisfy the rule to the threshold
    value."""

    GREATER_THAN_OR_EQUAL = "GREATER_THAN_OR_EQUAL"
    LESS_THAN_OR_EQUAL = "LESS_THAN_OR_EQUAL"
    GREATER_THAN = "GREATER_THAN"
    LESS_THAN = "LESS_THAN"

    __str__ = str.__str__


TypeAwsGlueDataBrewRulesetsApiOrStr: TypeAlias = Annotated[
    TypeAwsGlueDataBrewRulesetsApi | str, open_enum_validator(TypeAwsGlueDataBrewRulesetsApi)
]
