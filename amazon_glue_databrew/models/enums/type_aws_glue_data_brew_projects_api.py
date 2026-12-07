from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsGlueDataBrewProjectsApi(str, Enum):
    """The way in which DataBrew obtains rows from a dataset."""

    FIRST_N = "FIRST_N"
    LAST_N = "LAST_N"
    RANDOM = "RANDOM"

    __str__ = str.__str__


TypeAwsGlueDataBrewProjectsApiOrStr: TypeAlias = Annotated[
    TypeAwsGlueDataBrewProjectsApi | str, open_enum_validator(TypeAwsGlueDataBrewProjectsApi)
]
