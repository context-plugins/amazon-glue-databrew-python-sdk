from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Location(SdkBaseModel):
    bucket: str = Field(alias="Bucket")
    """The Amazon S3 bucket name."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The unique name of the object in the bucket."""

    bucket_owner: Optional[str] = Field(default=UNSET, alias="BucketOwner")
    """The Amazon Web Services account ID of the bucket owner."""


class S3LocationDict(TypedDict):
    bucket: str
    key: NotRequired[str]
    bucket_owner: NotRequired[str]
