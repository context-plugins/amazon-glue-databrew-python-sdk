from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogSubscriptionVariantUhmntv(str, Enum):
    """The current status of Amazon CloudWatch logging for the job run."""

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


LogSubscriptionVariantUhmntvOrStr: TypeAlias = Annotated[
    LogSubscriptionVariantUhmntv | str, open_enum_validator(LogSubscriptionVariantUhmntv)
]
