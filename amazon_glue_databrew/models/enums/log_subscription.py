from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogSubscription(str, Enum):
    """Indicates whether Amazon CloudWatch logging is enabled for this job."""

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


LogSubscriptionOrStr: TypeAlias = Annotated[LogSubscription | str, open_enum_validator(LogSubscription)]
