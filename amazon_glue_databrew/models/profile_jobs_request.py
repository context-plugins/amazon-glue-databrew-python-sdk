from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_mode_aws_glue_data_brew_profile_jobs_api import EncryptionModeAwsGlueDataBrewProfileJobsApiOrStr
from .enums.log_subscription_aws_glue_data_brew_profile_jobs_api import (
    LogSubscriptionAwsGlueDataBrewProfileJobsApiOrStr,
)
from .job_sample import JobSample, JobSampleDict
from .profile_configuration import ProfileConfiguration, ProfileConfigurationDict
from .s3_location import S3Location, S3LocationDict
from .validation_configuration import ValidationConfiguration, ValidationConfigurationDict


class ProfileJobsRequest(SdkBaseModel):
    dataset_name: str = Field(alias="DatasetName")
    """The name of the dataset that this job is to act upon."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The Amazon Resource Name (ARN) of an encryption key that is used to protect the job."""

    encryption_mode: Optional[EncryptionModeAwsGlueDataBrewProfileJobsApiOrStr] = Field(
        default=UNSET, alias="EncryptionMode"
    )
    """The encryption mode for the job, which can be one of the following: SSE-KMS - SSE-KMS - Server-side encryption
    with KMS-managed keys. SSE-S3 - Server-side encryption with keys managed by Amazon S3."""

    name: str = Field(alias="Name")
    """The name of the job to be created. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and
    space."""

    log_subscription: Optional[LogSubscriptionAwsGlueDataBrewProfileJobsApiOrStr] = Field(
        default=UNSET, alias="LogSubscription"
    )
    """Enables or disables Amazon CloudWatch logging for the job. If logging is enabled, CloudWatch writes one log
    stream for each job run."""

    max_capacity: Optional[int] = Field(default=UNSET, alias="MaxCapacity")
    """The maximum number of nodes that DataBrew can use when the job processes data."""

    max_retries: Optional[int] = Field(default=UNSET, alias="MaxRetries")
    """The maximum number of times to retry the job after a job run fails."""

    output_location: S3Location = Field(alias="OutputLocation")
    configuration: Optional[ProfileConfiguration] = Field(default=UNSET, alias="Configuration")
    validation_configurations: Optional[list[ValidationConfiguration]] = Field(
        default=UNSET, alias="ValidationConfigurations"
    )
    """List of validation configurations that are applied to the profile job."""

    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be assumed when DataBrew runs
    the job."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags to apply to this job."""

    timeout: Optional[int] = Field(default=UNSET, alias="Timeout")
    """The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of
    TIMEOUT."""

    job_sample: Optional[JobSample] = Field(default=UNSET, alias="JobSample")


class ProfileJobsRequestDict(TypedDict):
    dataset_name: str
    encryption_key_arn: NotRequired[str]
    encryption_mode: NotRequired[EncryptionModeAwsGlueDataBrewProfileJobsApiOrStr]
    name: str
    log_subscription: NotRequired[LogSubscriptionAwsGlueDataBrewProfileJobsApiOrStr]
    max_capacity: NotRequired[int]
    max_retries: NotRequired[int]
    output_location: S3LocationDict
    configuration: NotRequired[ProfileConfigurationDict]
    validation_configurations: NotRequired[list[ValidationConfigurationDict]]
    role_arn: str
    tags: NotRequired[dict[str, str]]
    timeout: NotRequired[int]
    job_sample: NotRequired[JobSampleDict]
