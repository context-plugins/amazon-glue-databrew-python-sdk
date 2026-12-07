from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_catalog_output import DataCatalogOutput, DataCatalogOutputDict
from .database_output import DatabaseOutput, DatabaseOutputDict
from .enums.encryption_mode import EncryptionModeOrStr
from .enums.log_subscription_job import LogSubscriptionJobOrStr
from .enums.type_job import TypeJobOrStr
from .job_sample import JobSample, JobSampleDict
from .output import Output, OutputDict
from .recipe_reference import RecipeReference, RecipeReferenceDict
from .validation_configuration import ValidationConfiguration, ValidationConfigurationDict


class Job(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the Amazon Web Services account that owns the job."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who created the job."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the job was created."""

    dataset_name: Optional[str] = Field(default=UNSET, alias="DatasetName")
    """A dataset that the job is to process."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The Amazon Resource Name (ARN) of an encryption key that is used to protect the job output. For more information,
    see Encrypting data written by DataBrew jobs"""

    encryption_mode: Optional[EncryptionModeOrStr] = Field(default=UNSET, alias="EncryptionMode")
    """The encryption mode for the job, which can be one of the following: SSE-KMS - Server-side encryption with keys
    managed by KMS. SSE-S3 - Server-side encryption with keys managed by Amazon S3."""

    name: str = Field(alias="Name")
    """The unique name of the job."""

    type_: Optional[TypeJobOrStr] = Field(default=UNSET, alias="Type")
    """The job type of the job, which must be one of the following: PROFILE - A job to analyze a dataset, to determine
    its size, data types, data distribution, and more. RECIPE - A job to apply one or more transformations to a
    dataset."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last modified the job."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The modification date and time of the job."""

    log_subscription: Optional[LogSubscriptionJobOrStr] = Field(default=UNSET, alias="LogSubscription")
    """The current status of Amazon CloudWatch logging for the job."""

    max_capacity: Optional[int] = Field(default=UNSET, alias="MaxCapacity")
    """The maximum number of nodes that can be consumed when the job processes data."""

    max_retries: Optional[int] = Field(default=UNSET, alias="MaxRetries")
    """The maximum number of times to retry the job after a job run fails."""

    outputs: Optional[list[Output]] = Field(default=UNSET, alias="Outputs")
    """One or more artifacts that represent output from running the job."""

    data_catalog_outputs: Optional[list[DataCatalogOutput]] = Field(default=UNSET, alias="DataCatalogOutputs")
    """One or more artifacts that represent the Glue Data Catalog output from running the job."""

    database_outputs: Optional[list[DatabaseOutput]] = Field(default=UNSET, alias="DatabaseOutputs")
    """Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job
    to write into."""

    project_name: Optional[str] = Field(default=UNSET, alias="ProjectName")
    """The name of the project that the job is associated with."""

    recipe_reference: Optional[RecipeReference] = Field(default=UNSET, alias="RecipeReference")
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The unique Amazon Resource Name (ARN) for the job."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the role to be assumed for this job."""

    timeout: Optional[int] = Field(default=UNSET, alias="Timeout")
    """The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of
    TIMEOUT."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags that have been applied to the job."""

    job_sample: Optional[JobSample] = Field(default=UNSET, alias="JobSample")
    validation_configurations: Optional[list[ValidationConfiguration]] = Field(
        default=UNSET, alias="ValidationConfigurations"
    )
    """List of validation configurations that are applied to the profile job."""


class JobDict(TypedDict):
    account_id: NotRequired[str]
    created_by: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    dataset_name: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    encryption_mode: NotRequired[EncryptionModeOrStr]
    name: str
    type_: NotRequired[TypeJobOrStr]
    last_modified_by: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    log_subscription: NotRequired[LogSubscriptionJobOrStr]
    max_capacity: NotRequired[int]
    max_retries: NotRequired[int]
    outputs: NotRequired[list[OutputDict]]
    data_catalog_outputs: NotRequired[list[DataCatalogOutputDict]]
    database_outputs: NotRequired[list[DatabaseOutputDict]]
    project_name: NotRequired[str]
    recipe_reference: NotRequired[RecipeReferenceDict]
    resource_arn: NotRequired[str]
    role_arn: NotRequired[str]
    timeout: NotRequired[int]
    tags: NotRequired[dict[str, str]]
    job_sample: NotRequired[JobSampleDict]
    validation_configurations: NotRequired[list[ValidationConfigurationDict]]
