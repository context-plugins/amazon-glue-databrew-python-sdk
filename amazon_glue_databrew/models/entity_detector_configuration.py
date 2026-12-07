from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allowed_statistics import AllowedStatistics, AllowedStatisticsDict


class EntityDetectorConfiguration(SdkBaseModel):
    entity_types: list[str] = Field(alias="EntityTypes")
    """Entity types to detect. Can be any of the following: USA_SSN EMAIL USA_ITIN USA_PASSPORT_NUMBER PHONE_NUMBER
    USA_DRIVING_LICENSE BANK_ACCOUNT CREDIT_CARD IP_ADDRESS MAC_ADDRESS USA_DEA_NUMBER USA_HCPCS_CODE
    USA_NATIONAL_PROVIDER_IDENTIFIER USA_NATIONAL_DRUG_CODE USA_HEALTH_INSURANCE_CLAIM_NUMBER
    USA_MEDICARE_BENEFICIARY_IDENTIFIER USA_CPT_CODE PERSON_NAME DATE The Entity type group USA_ALL is also supported,
    and includes all of the above entity types except PERSON_NAME and DATE."""

    allowed_statistics: Optional[list[AllowedStatistics]] = Field(default=UNSET, alias="AllowedStatistics")
    """Configuration of statistics that are allowed to be run on columns that contain detected entities. When undefined,
    no statistics will be computed on columns that contain detected entities."""


class EntityDetectorConfigurationDict(TypedDict):
    entity_types: list[str]
    allowed_statistics: NotRequired[list[AllowedStatisticsDict]]
