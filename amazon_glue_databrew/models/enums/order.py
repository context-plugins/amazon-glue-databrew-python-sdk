from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Order(str, Enum):
    """A criteria to use for Amazon S3 files sorting before their selection. By default uses DESCENDING order, i.e. most
    recent files are selected first. Another possible value is ASCENDING."""

    DESCENDING = "DESCENDING"
    ASCENDING = "ASCENDING"

    __str__ = str.__str__


OrderOrStr: TypeAlias = Annotated[Order | str, open_enum_validator(Order)]
