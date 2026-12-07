from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Metadata(SdkBaseModel):
    source_arn: Optional[str] = Field(default=UNSET, alias="SourceArn")
    """The Amazon Resource Name (ARN) associated with the dataset. Currently, DataBrew only supports ARNs from Amazon
    AppFlow."""


class MetadataDict(TypedDict):
    source_arn: NotRequired[str]
