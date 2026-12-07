from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogSubscriptionAwsGlueDataBrewProfileJobsApi(str, Enum):
    """Enables or disables Amazon CloudWatch logging for the job. If logging is enabled, CloudWatch writes one log
    stream for each job run."""

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


LogSubscriptionAwsGlueDataBrewProfileJobsApiOrStr: TypeAlias = Annotated[
    LogSubscriptionAwsGlueDataBrewProfileJobsApi | str,
    open_enum_validator(LogSubscriptionAwsGlueDataBrewProfileJobsApi),
]
