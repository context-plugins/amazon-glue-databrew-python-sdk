from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_catalog_output import DataCatalogOutput, DataCatalogOutputDict
from .database_output import DatabaseOutput, DatabaseOutputDict
from .enums.encryption_mode import EncryptionModeOrStr
from .enums.log_subscription_aws_glue_data_brew_profile_jobs_api import (
    LogSubscriptionAwsGlueDataBrewProfileJobsApiOrStr,
)
from .output import Output, OutputDict
from .recipe_reference import RecipeReference, RecipeReferenceDict


class RecipeJobsRequest(SdkBaseModel):
    dataset_name: Optional[str] = Field(default=UNSET, alias="DatasetName")
    """The name of the dataset that this job processes."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The Amazon Resource Name (ARN) of an encryption key that is used to protect the job."""

    encryption_mode: Optional[EncryptionModeOrStr] = Field(default=UNSET, alias="EncryptionMode")
    """The encryption mode for the job, which can be one of the following: SSE-KMS - Server-side encryption with keys
    managed by KMS. SSE-S3 - Server-side encryption with keys managed by Amazon S3."""

    name: str = Field(alias="Name")
    """A unique name for the job. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and
    space."""

    log_subscription: Optional[LogSubscriptionAwsGlueDataBrewProfileJobsApiOrStr] = Field(
        default=UNSET, alias="LogSubscription"
    )
    """Enables or disables Amazon CloudWatch logging for the job. If logging is enabled, CloudWatch writes one log
    stream for each job run."""

    max_capacity: Optional[int] = Field(default=UNSET, alias="MaxCapacity")
    """The maximum number of nodes that DataBrew can consume when the job processes data."""

    max_retries: Optional[int] = Field(default=UNSET, alias="MaxRetries")
    """The maximum number of times to retry the job after a job run fails."""

    outputs: Optional[list[Output]] = Field(default=UNSET, alias="Outputs")
    """One or more artifacts that represent the output from running the job."""

    data_catalog_outputs: Optional[list[DataCatalogOutput]] = Field(default=UNSET, alias="DataCatalogOutputs")
    """One or more artifacts that represent the Glue Data Catalog output from running the job."""

    database_outputs: Optional[list[DatabaseOutput]] = Field(default=UNSET, alias="DatabaseOutputs")
    """Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job
    to write to."""

    project_name: Optional[str] = Field(default=UNSET, alias="ProjectName")
    """Either the name of an existing project, or a combination of a recipe and a dataset to associate with the
    recipe."""

    recipe_reference: Optional[RecipeReference] = Field(default=UNSET, alias="RecipeReference")
    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be assumed when DataBrew runs
    the job."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Metadata tags to apply to this job."""

    timeout: Optional[int] = Field(default=UNSET, alias="Timeout")
    """The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of
    TIMEOUT."""


class RecipeJobsRequestDict(TypedDict):
    dataset_name: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    encryption_mode: NotRequired[EncryptionModeOrStr]
    name: str
    log_subscription: NotRequired[LogSubscriptionAwsGlueDataBrewProfileJobsApiOrStr]
    max_capacity: NotRequired[int]
    max_retries: NotRequired[int]
    outputs: NotRequired[list[OutputDict]]
    data_catalog_outputs: NotRequired[list[DataCatalogOutputDict]]
    database_outputs: NotRequired[list[DatabaseOutputDict]]
    project_name: NotRequired[str]
    recipe_reference: NotRequired[RecipeReferenceDict]
    role_arn: str
    tags: NotRequired[dict[str, str]]
    timeout: NotRequired[int]
