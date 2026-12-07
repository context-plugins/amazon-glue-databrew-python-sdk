from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Unit(str, Enum):
    """Unit of threshold value. Can be either a COUNT or PERCENTAGE of the full sample size used for validation."""

    COUNT = "COUNT"
    PERCENTAGE = "PERCENTAGE"

    __str__ = str.__str__


UnitOrStr: TypeAlias = Annotated[Unit | str, open_enum_validator(Unit)]
