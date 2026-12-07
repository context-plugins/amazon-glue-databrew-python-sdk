from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    """The location of the data for the dataset, either Amazon S3 or the Glue Data Catalog."""

    S3 = "S3"
    DATA_CATALOG = "DATA-CATALOG"
    DATABASE = "DATABASE"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
