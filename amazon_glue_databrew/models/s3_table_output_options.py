from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class S3TableOutputOptions(SdkBaseModel):
    location: S3Location = Field(alias="Location")


class S3TableOutputOptionsDict(TypedDict):
    location: S3LocationDict
