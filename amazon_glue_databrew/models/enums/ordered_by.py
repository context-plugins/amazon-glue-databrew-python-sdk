from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderedBy(str, Enum):
    """A criteria to use for Amazon S3 files sorting before their selection. By default uses LAST_MODIFIED_DATE as a
    sorting criteria. Currently it's the only allowed value."""

    LAST_MODIFIED_DATE = "LAST_MODIFIED_DATE"

    __str__ = str.__str__


OrderedByOrStr: TypeAlias = Annotated[OrderedBy | str, open_enum_validator(OrderedBy)]
