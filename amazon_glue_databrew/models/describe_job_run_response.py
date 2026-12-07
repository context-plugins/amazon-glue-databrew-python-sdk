from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_catalog_output import DataCatalogOutput, DataCatalogOutputDict
from .database_output import DatabaseOutput, DatabaseOutputDict
from .enums.log_subscription_variant_uhmntv import LogSubscriptionVariantUhmntvOrStr
from .enums.state import StateOrStr
from .job_sample import JobSample, JobSampleDict
from .output import Output, OutputDict
from .profile_configuration import ProfileConfiguration, ProfileConfigurationDict
from .recipe_reference import RecipeReference, RecipeReferenceDict
from .validation_configuration import ValidationConfiguration, ValidationConfigurationDict


class DescribeJobRunResponse(SdkBaseModel):
    attempt: Optional[int] = Field(default=UNSET, alias="Attempt")
    """The number of times that DataBrew has attempted to run the job."""

    completed_on: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CompletedOn")
    """The date and time when the job completed processing."""

    dataset_name: Optional[str] = Field(default=UNSET, alias="DatasetName")
    """The name of the dataset for the job to process."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """A message indicating an error (if any) that was encountered when the job ran."""

    execution_time: Optional[int] = Field(default=UNSET, alias="ExecutionTime")
    """The amount of time, in seconds, during which the job run consumed resources."""

    job_name: str = Field(alias="JobName")
    """The name of the job being processed during this run."""

    profile_configuration: Optional[ProfileConfiguration] = Field(default=UNSET, alias="ProfileConfiguration")
    validation_configurations: Optional[list[ValidationConfiguration]] = Field(
        default=UNSET, alias="ValidationConfigurations"
    )
    """List of validation configurations that are applied to the profile job."""

    run_id: Optional[str] = Field(default=UNSET, alias="RunId")
    """The unique identifier of the job run."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The current state of the job run entity itself."""

    log_subscription: Optional[LogSubscriptionVariantUhmntvOrStr] = Field(default=UNSET, alias="LogSubscription")
    """The current status of Amazon CloudWatch logging for the job run."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="LogGroupName")
    """The name of an Amazon CloudWatch log group, where the job writes diagnostic messages when it runs."""

    outputs: Optional[list[Output]] = Field(default=UNSET, alias="Outputs")
    """One or more output artifacts from a job run."""

    data_catalog_outputs: Optional[list[DataCatalogOutput]] = Field(default=UNSET, alias="DataCatalogOutputs")
    """One or more artifacts that represent the Glue Data Catalog output from running the job."""

    database_outputs: Optional[list[DatabaseOutput]] = Field(default=UNSET, alias="DatabaseOutputs")
    """Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job
    to write into."""

    recipe_reference: Optional[RecipeReference] = Field(default=UNSET, alias="RecipeReference")
    started_by: Optional[str] = Field(default=UNSET, alias="StartedBy")
    """The Amazon Resource Name (ARN) of the user who started the job run."""

    started_on: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartedOn")
    """The date and time when the job run began."""

    job_sample: Optional[JobSample] = Field(default=UNSET, alias="JobSample")


class DescribeJobRunResponseDict(TypedDict):
    attempt: NotRequired[int]
    completed_on: NotRequired[RFC3339DateTime]
    dataset_name: NotRequired[str]
    error_message: NotRequired[str]
    execution_time: NotRequired[int]
    job_name: str
    profile_configuration: NotRequired[ProfileConfigurationDict]
    validation_configurations: NotRequired[list[ValidationConfigurationDict]]
    run_id: NotRequired[str]
    state: NotRequired[StateOrStr]
    log_subscription: NotRequired[LogSubscriptionVariantUhmntvOrStr]
    log_group_name: NotRequired[str]
    outputs: NotRequired[list[OutputDict]]
    data_catalog_outputs: NotRequired[list[DataCatalogOutputDict]]
    database_outputs: NotRequired[list[DatabaseOutputDict]]
    recipe_reference: NotRequired[RecipeReferenceDict]
    started_by: NotRequired[str]
    started_on: NotRequired[RFC3339DateTime]
    job_sample: NotRequired[JobSampleDict]
