from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeJob(str, Enum):
    """The job type of the job, which must be one of the following: PROFILE - A job to analyze a dataset, to determine
    its size, data types, data distribution, and more. RECIPE - A job to apply one or more transformations to a
    dataset."""

    PROFILE = "PROFILE"
    RECIPE = "RECIPE"

    __str__ = str.__str__


TypeJobOrStr: TypeAlias = Annotated[TypeJob | str, open_enum_validator(TypeJob)]
