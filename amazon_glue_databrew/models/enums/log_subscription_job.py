from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogSubscriptionJob(str, Enum):
    """The current status of Amazon CloudWatch logging for the job."""

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


LogSubscriptionJobOrStr: TypeAlias = Annotated[LogSubscriptionJob | str, open_enum_validator(LogSubscriptionJob)]
