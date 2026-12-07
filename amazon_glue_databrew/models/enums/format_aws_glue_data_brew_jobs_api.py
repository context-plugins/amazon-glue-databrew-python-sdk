from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatAwsGlueDataBrewJobsApi(str, Enum):
    """The data format of the output of the job."""

    CSV = "CSV"
    JSON = "JSON"
    PARQUET = "PARQUET"
    GLUEPARQUET = "GLUEPARQUET"
    AVRO = "AVRO"
    ORC = "ORC"
    XML = "XML"
    TABLEAUHYPER = "TABLEAUHYPER"

    __str__ = str.__str__


FormatAwsGlueDataBrewJobsApiOrStr: TypeAlias = Annotated[
    FormatAwsGlueDataBrewJobsApi | str, open_enum_validator(FormatAwsGlueDataBrewJobsApi)
]
