from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceDescribeDatasetResponse(str, Enum):
    """The location of the data for this dataset, Amazon S3 or the Glue Data Catalog."""

    S3 = "S3"
    DATA_CATALOG = "DATA-CATALOG"
    DATABASE = "DATABASE"

    __str__ = str.__str__


SourceDescribeDatasetResponseOrStr: TypeAlias = Annotated[
    SourceDescribeDatasetResponse | str, open_enum_validator(SourceDescribeDatasetResponse)
]
