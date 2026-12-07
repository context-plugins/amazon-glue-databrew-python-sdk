from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionModeProfileJobsRequest(str, Enum):
    """The encryption mode for the job, which can be one of the following: SSE-KMS - Server-side encryption with keys
    managed by KMS. SSE-S3 - Server-side encryption with keys managed by Amazon S3."""

    SSE_KMS = "SSE-KMS"
    SSE_S3 = "SSE-S3"

    __str__ = str.__str__


EncryptionModeProfileJobsRequestOrStr: TypeAlias = Annotated[
    EncryptionModeProfileJobsRequest | str, open_enum_validator(EncryptionModeProfileJobsRequest)
]
