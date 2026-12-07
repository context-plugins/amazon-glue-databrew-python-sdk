from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatabaseOutputMode(str, Enum):
    """The output mode to write into the database. Currently supported option: NEW_TABLE."""

    NEW_TABLE = "NEW_TABLE"

    __str__ = str.__str__


DatabaseOutputModeOrStr: TypeAlias = Annotated[DatabaseOutputMode | str, open_enum_validator(DatabaseOutputMode)]
