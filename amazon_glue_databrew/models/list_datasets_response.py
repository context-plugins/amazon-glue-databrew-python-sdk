from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dataset import Dataset, DatasetDict


class ListDatasetsResponse(SdkBaseModel):
    datasets: list[Dataset] = Field(alias="Datasets")
    """A list of datasets that are defined."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent call to retrieve the next set of results."""


class ListDatasetsResponseDict(TypedDict):
    datasets: list[DatasetDict]
    next_token: NotRequired[str]
