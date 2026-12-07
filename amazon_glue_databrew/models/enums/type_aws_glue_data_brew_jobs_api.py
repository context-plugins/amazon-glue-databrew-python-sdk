from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsGlueDataBrewJobsApi(str, Enum):
    """The job type, which must be one of the following: PROFILE - The job analyzes the dataset to determine its size,
    data types, data distribution, and more. RECIPE - The job applies one or more transformations to a dataset."""

    PROFILE = "PROFILE"
    RECIPE = "RECIPE"

    __str__ = str.__str__


TypeAwsGlueDataBrewJobsApiOrStr: TypeAlias = Annotated[
    TypeAwsGlueDataBrewJobsApi | str, open_enum_validator(TypeAwsGlueDataBrewJobsApi)
]
