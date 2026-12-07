from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_job_error import DeleteJobErrorBody, delete_job_error_mapper
from ..errors.describe_job_error import DescribeJobErrorBody, describe_job_error_mapper
from ..errors.describe_job_run_error import DescribeJobRunErrorBody, describe_job_run_error_mapper
from ..errors.list_job_runs_error import ListJobRunsErrorBody, list_job_runs_error_mapper
from ..errors.list_jobs_error import ListJobsErrorBody, list_jobs_error_mapper
from ..errors.start_job_run_error import StartJobRunErrorBody, start_job_run_error_mapper
from ..errors.stop_job_run_error import StopJobRunErrorBody, stop_job_run_error_mapper
from ..models.delete_job_response import DeleteJobResponse
from ..models.describe_job_response import DescribeJobResponse
from ..models.describe_job_run_response import DescribeJobRunResponse
from ..models.list_job_runs_response import ListJobRunsResponse
from ..models.list_jobs_response import ListJobsResponse
from ..models.start_job_run_response import StartJobRunResponse
from ..models.stop_job_run_response import StopJobRunResponse
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def delete_job(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteJobResponse:
        """Deletes the specified DataBrew job.

        Args:
            name: The name of the job to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_job(name, request_options=request_options))

    def describe_job(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeJobResponse:
        """Returns the definition of a specific DataBrew job.

        Args:
            name: The name of the job to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.describe_job(name, request_options=request_options))

    def describe_job_run(
        self, name: str, run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeJobRunResponse:
        """Represents one run of a DataBrew job.

        Args:
            name: The name of the job being processed during this run.
            run_id: The unique identifier of the job run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.describe_job_run(name, run_id, request_options=request_options))

    def list_job_runs(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobRunsResponse:
        """Lists all of the previous runs of a particular DataBrew job.

        Args:
            name: The name of the job.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.list_job_runs(
                name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_jobs(
        self,
        *,
        dataset_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        project_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """Lists all of the DataBrew jobs that are defined.

        Args:
            dataset_name: The name of a dataset. Using this parameter indicates to return only those jobs that act on
                the specified dataset.
            max_results: The maximum number of results to return in this request.
            next_token: A token generated by DataBrew that specifies where to continue pagination if a previous request
                was truncated. To get the next set of pages, pass in the NextToken value from the response object of the
                previous page call.
            project_name: The name of a project. Using this parameter indicates to return only those jobs that are
                associated with the specified project.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            self._with_raw_response.list_jobs(
                dataset_name=dataset_name,
                max_results=max_results,
                next_token=next_token,
                project_name=project_name,
                request_options=request_options,
            ),
        )

    def start_job_run(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> StartJobRunResponse:
        """Runs a DataBrew job.

        Args:
            name: The name of the job to be run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException |
                ConflictException | RawError``."""
        return unwrap(self._with_raw_response.start_job_run(name, request_options=request_options))

    def stop_job_run(
        self, name: str, run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StopJobRunResponse:
        """Stops a particular run of a job.

        Args:
            name: The name of the job to be stopped.
            run_id: The ID of the job run to be stopped.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.stop_job_run(name, run_id, request_options=request_options))

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def delete_job(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteJobResponse:
        """Deletes the specified DataBrew job.

        Args:
            name: The name of the job to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_job(name, request_options=request_options))

    async def describe_job(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeJobResponse:
        """Returns the definition of a specific DataBrew job.

        Args:
            name: The name of the job to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.describe_job(name, request_options=request_options))

    async def describe_job_run(
        self, name: str, run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeJobRunResponse:
        """Represents one run of a DataBrew job.

        Args:
            name: The name of the job being processed during this run.
            run_id: The unique identifier of the job run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.describe_job_run(name, run_id, request_options=request_options))

    async def list_job_runs(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobRunsResponse:
        """Lists all of the previous runs of a particular DataBrew job.

        Args:
            name: The name of the job.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_runs(
                name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_jobs(
        self,
        *,
        dataset_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        project_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """Lists all of the DataBrew jobs that are defined.

        Args:
            dataset_name: The name of a dataset. Using this parameter indicates to return only those jobs that act on
                the specified dataset.
            max_results: The maximum number of results to return in this request.
            next_token: A token generated by DataBrew that specifies where to continue pagination if a previous request
                was truncated. To get the next set of pages, pass in the NextToken value from the response object of the
                previous page call.
            project_name: The name of a project. Using this parameter indicates to return only those jobs that are
                associated with the specified project.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_jobs(
                dataset_name=dataset_name,
                max_results=max_results,
                next_token=next_token,
                project_name=project_name,
                request_options=request_options,
            ),
        )

    async def start_job_run(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StartJobRunResponse:
        """Runs a DataBrew job.

        Args:
            name: The name of the job to be run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException |
                ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.start_job_run(name, request_options=request_options))

    async def stop_job_run(
        self, name: str, run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StopJobRunResponse:
        """Stops a particular run of a job.

        Args:
            name: The name of the job to be stopped.
            run_id: The ID of the job run to be stopped.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.stop_job_run(name, run_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_job(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteJobResponse, DeleteJobErrorBody]:
        """Deletes the specified DataBrew job.

        Args:
            name: The name of the job to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/jobs/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteJobResponse],
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    def describe_job(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobResponse, DescribeJobErrorBody]:
        """Returns the definition of a specific DataBrew job.

        Args:
            name: The name of the job to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobResponse],
            error_mapper=describe_job_error_mapper,
            request_options=request_options,
        )

    def describe_job_run(
        self, name: str, run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobRunResponse, DescribeJobRunErrorBody]:
        """Represents one run of a DataBrew job.

        Args:
            name: The name of the job being processed during this run.
            run_id: The unique identifier of the job run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{Name}/jobRun/{RunId}"),
            path_params=[param[str]("Name", name), param[str]("RunId", run_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobRunResponse],
            error_mapper=describe_job_run_error_mapper,
            request_options=request_options,
        )

    def list_job_runs(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobRunsResponse, ListJobRunsErrorBody]:
        """Lists all of the previous runs of a particular DataBrew job.

        Args:
            name: The name of the job.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{Name}/jobRuns"),
            path_params=[param[str]("Name", name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobRunsResponse],
            error_mapper=list_job_runs_error_mapper,
            request_options=request_options,
        )

    def list_jobs(
        self,
        *,
        dataset_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        project_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """Lists all of the DataBrew jobs that are defined.

        Args:
            dataset_name: The name of a dataset. Using this parameter indicates to return only those jobs that act on
                the specified dataset.
            max_results: The maximum number of results to return in this request.
            next_token: A token generated by DataBrew that specifies where to continue pagination if a previous request
                was truncated. To get the next set of pages, pass in the NextToken value from the response object of the
                previous page call.
            project_name: The name of a project. Using this parameter indicates to return only those jobs that are
                associated with the specified project.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs"),
            query_params=[
                param[str | None]("datasetName", dataset_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("projectName", project_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    def start_job_run(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StartJobRunResponse, StartJobRunErrorBody]:
        """Runs a DataBrew job.

        Args:
            name: The name of the job to be run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/{Name}/startJobRun"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartJobRunResponse],
            error_mapper=start_job_run_error_mapper,
            request_options=request_options,
        )

    def stop_job_run(
        self, name: str, run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopJobRunResponse, StopJobRunErrorBody]:
        """Stops a particular run of a job.

        Args:
            name: The name of the job to be stopped.
            run_id: The ID of the job run to be stopped.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/{Name}/jobRun/{RunId}/stopJobRun"),
            path_params=[param[str]("Name", name), param[str]("RunId", run_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopJobRunResponse],
            error_mapper=stop_job_run_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_job(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteJobResponse, DeleteJobErrorBody]:
        """Deletes the specified DataBrew job.

        Args:
            name: The name of the job to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/jobs/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteJobResponse],
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    async def describe_job(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobResponse, DescribeJobErrorBody]:
        """Returns the definition of a specific DataBrew job.

        Args:
            name: The name of the job to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobResponse],
            error_mapper=describe_job_error_mapper,
            request_options=request_options,
        )

    async def describe_job_run(
        self, name: str, run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobRunResponse, DescribeJobRunErrorBody]:
        """Represents one run of a DataBrew job.

        Args:
            name: The name of the job being processed during this run.
            run_id: The unique identifier of the job run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{Name}/jobRun/{RunId}"),
            path_params=[param[str]("Name", name), param[str]("RunId", run_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobRunResponse],
            error_mapper=describe_job_run_error_mapper,
            request_options=request_options,
        )

    async def list_job_runs(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobRunsResponse, ListJobRunsErrorBody]:
        """Lists all of the previous runs of a particular DataBrew job.

        Args:
            name: The name of the job.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{Name}/jobRuns"),
            path_params=[param[str]("Name", name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobRunsResponse],
            error_mapper=list_job_runs_error_mapper,
            request_options=request_options,
        )

    async def list_jobs(
        self,
        *,
        dataset_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        project_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """Lists all of the DataBrew jobs that are defined.

        Args:
            dataset_name: The name of a dataset. Using this parameter indicates to return only those jobs that act on
                the specified dataset.
            max_results: The maximum number of results to return in this request.
            next_token: A token generated by DataBrew that specifies where to continue pagination if a previous request
                was truncated. To get the next set of pages, pass in the NextToken value from the response object of the
                previous page call.
            project_name: The name of a project. Using this parameter indicates to return only those jobs that are
                associated with the specified project.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs"),
            query_params=[
                param[str | None]("datasetName", dataset_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("projectName", project_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_job_run(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StartJobRunResponse, StartJobRunErrorBody]:
        """Runs a DataBrew job.

        Args:
            name: The name of the job to be run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/{Name}/startJobRun"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartJobRunResponse],
            error_mapper=start_job_run_error_mapper,
            request_options=request_options,
        )

    async def stop_job_run(
        self, name: str, run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StopJobRunResponse, StopJobRunErrorBody]:
        """Stops a particular run of a job.

        Args:
            name: The name of the job to be stopped.
            run_id: The ID of the job run to be stopped.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/{Name}/jobRun/{RunId}/stopJobRun"),
            path_params=[param[str]("Name", name), param[str]("RunId", run_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopJobRunResponse],
            error_mapper=stop_job_run_error_mapper,
            request_options=request_options,
        )
