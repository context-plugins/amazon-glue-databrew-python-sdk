from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Analytics(str, Enum):
    """Controls if analytics computation is enabled or disabled. Enabled by default."""

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


AnalyticsOrStr: TypeAlias = Annotated[Analytics | str, open_enum_validator(Analytics)]
