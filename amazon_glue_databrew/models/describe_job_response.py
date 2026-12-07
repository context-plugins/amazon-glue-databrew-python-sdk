from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_catalog_output import DataCatalogOutput, DataCatalogOutputDict
from .database_output import DatabaseOutput, DatabaseOutputDict
from .enums.encryption_mode import EncryptionModeOrStr
from .enums.log_subscription import LogSubscriptionOrStr
from .enums.type_aws_glue_data_brew_jobs_api import TypeAwsGlueDataBrewJobsApiOrStr
from .job_sample import JobSample, JobSampleDict
from .output import Output, OutputDict
from .profile_configuration import ProfileConfiguration, ProfileConfigurationDict
from .recipe_reference import RecipeReference, RecipeReferenceDict
from .validation_configuration import ValidationConfiguration, ValidationConfigurationDict


class DescribeJobResponse(SdkBaseModel):
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the job was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The identifier (user name) of the user associated with the creation of the job."""

    dataset_name: Optional[str] = Field(default=UNSET, alias="DatasetName")
    """The dataset that the job acts upon."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The Amazon Resource Name (ARN) of an encryption key that is used to protect the job."""

    encryption_mode: Optional[EncryptionModeOrStr] = Field(default=UNSET, alias="EncryptionMode")
    """The encryption mode for the job, which can be one of the following: SSE-KMS - Server-side encryption with keys
    managed by KMS. SSE-S3 - Server-side encryption with keys managed by Amazon S3."""

    name: str = Field(alias="Name")
    """The name of the job."""

    type_: Optional[TypeAwsGlueDataBrewJobsApiOrStr] = Field(default=UNSET, alias="Type")
    """The job type, which must be one of the following: PROFILE - The job analyzes the dataset to determine its size,
    data types, data distribution, and more. RECIPE - The job applies one or more transformations to a dataset."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The identifier (user name) of the user who last modified the job."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time that the job was last modified."""

    log_subscription: Optional[LogSubscriptionOrStr] = Field(default=UNSET, alias="LogSubscription")
    """Indicates whether Amazon CloudWatch logging is enabled for this job."""

    max_capacity: Optional[int] = Field(default=UNSET, alias="MaxCapacity")
    """The maximum number of compute nodes that DataBrew can consume when the job processes data."""

    max_retries: Optional[int] = Field(default=UNSET, alias="MaxRetries")
    """The maximum number of times to retry the job after a job run fails."""

    outputs: Optional[list[Output]] = Field(default=UNSET, alias="Outputs")
    """One or more artifacts that represent the output from running the job."""

    data_catalog_outputs: Optional[list[DataCatalogOutput]] = Field(default=UNSET, alias="DataCatalogOutputs")
    """One or more artifacts that represent the Glue Data Catalog output from running the job."""

    database_outputs: Optional[list[DatabaseOutput]] = Field(default=UNSET, alias="DatabaseOutputs")
    """Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job
    to write into."""

    project_name: Optional[str] = Field(default=UNSET, alias="ProjectName")
    """The DataBrew project associated with this job."""

    profile_configuration: Optional[ProfileConfiguration] = Field(default=UNSET, alias="ProfileConfiguration")
    validation_configurations: Optional[list[ValidationConfiguration]] = Field(
        default=UNSET, alias="ValidationConfigurations"
    )
    """List of validation configurations that are applied to the profile job."""

    recipe_reference: Optional[RecipeReference] = Field(default=UNSET, alias="RecipeReference")
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the job."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags associated with this job."""

    timeout: Optional[int] = Field(default=UNSET, alias="Timeout")
    """The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of
    TIMEOUT."""

    job_sample: Optional[JobSample] = Field(default=UNSET, alias="JobSample")


class DescribeJobResponseDict(TypedDict):
    create_date: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    dataset_name: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    encryption_mode: NotRequired[EncryptionModeOrStr]
    name: str
    type_: NotRequired[TypeAwsGlueDataBrewJobsApiOrStr]
    last_modified_by: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    log_subscription: NotRequired[LogSubscriptionOrStr]
    max_capacity: NotRequired[int]
    max_retries: NotRequired[int]
    outputs: NotRequired[list[OutputDict]]
    data_catalog_outputs: NotRequired[list[DataCatalogOutputDict]]
    database_outputs: NotRequired[list[DatabaseOutputDict]]
    project_name: NotRequired[str]
    profile_configuration: NotRequired[ProfileConfigurationDict]
    validation_configurations: NotRequired[list[ValidationConfigurationDict]]
    recipe_reference: NotRequired[RecipeReferenceDict]
    resource_arn: NotRequired[str]
    role_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    timeout: NotRequired[int]
    job_sample: NotRequired[JobSampleDict]
