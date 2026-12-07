from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationMode(str, Enum):
    """Mode of data quality validation. Default mode is “CHECK_ALL” which verifies all rules defined in the selected
    ruleset."""

    CHECK_ALL = "CHECK_ALL"

    __str__ = str.__str__


ValidationModeOrStr: TypeAlias = Annotated[ValidationMode | str, open_enum_validator(ValidationMode)]
