from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompressionFormat(str, Enum):
    """The compression algorithm used to compress the output text of the job."""

    GZIP = "GZIP"
    LZ4 = "LZ4"
    SNAPPY = "SNAPPY"
    BZIP2 = "BZIP2"
    DEFLATE = "DEFLATE"
    LZO = "LZO"
    BROTLI = "BROTLI"
    ZSTD = "ZSTD"
    ZLIB = "ZLIB"

    __str__ = str.__str__


CompressionFormatOrStr: TypeAlias = Annotated[CompressionFormat | str, open_enum_validator(CompressionFormat)]
