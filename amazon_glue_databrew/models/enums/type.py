from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of the dataset parameter, can be one of a 'String', 'Number' or 'Datetime'."""

    DATETIME = "Datetime"
    NUMBER = "Number"
    STRING = "String"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
