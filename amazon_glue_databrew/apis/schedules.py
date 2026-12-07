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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_schedule_error import CreateScheduleErrorBody, create_schedule_error_mapper
from ..errors.delete_schedule_error import DeleteScheduleErrorBody, delete_schedule_error_mapper
from ..errors.describe_schedule_error import DescribeScheduleErrorBody, describe_schedule_error_mapper
from ..errors.list_schedules_error import ListSchedulesErrorBody, list_schedules_error_mapper
from ..errors.update_schedule_error import UpdateScheduleErrorBody, update_schedule_error_mapper
from ..models.create_schedule_response import CreateScheduleResponse
from ..models.delete_schedule_response import DeleteScheduleResponse
from ..models.describe_schedule_response import DescribeScheduleResponse
from ..models.list_schedules_response import ListSchedulesResponse
from ..models.schedules_request import SchedulesRequest, SchedulesRequestDict
from ..models.schedules_request_update_schedule import (
    SchedulesRequestUpdateSchedule,
    SchedulesRequestUpdateScheduleDict,
)
from ..models.update_schedule_response import UpdateScheduleResponse
from ..server.server import Server


class Schedules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SchedulesWithRawResponse(client, server, auth)

    def create_schedule(
        self,
        *,
        body: SchedulesRequest | SchedulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateScheduleResponse:
        """Creates a new schedule for one or more DataBrew jobs. Jobs can be run at a specific date and time, or at
        regular intervals.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.create_schedule(body=body, request_options=request_options))

    def delete_schedule(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteScheduleResponse:
        """Deletes the specified DataBrew schedule.

        Args:
            name: The name of the schedule to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.delete_schedule(name, request_options=request_options))

    def describe_schedule(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeScheduleResponse:
        """Returns the definition of a specific DataBrew schedule.

        Args:
            name: The name of the schedule to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.describe_schedule(name, request_options=request_options))

    def list_schedules(
        self,
        *,
        job_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSchedulesResponse:
        """Lists the DataBrew schedules that are defined.

        Args:
            job_name: The name of the job that these schedules apply to.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            self._with_raw_response.list_schedules(
                job_name=job_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateScheduleResponse:
        """Modifies the definition of an existing DataBrew schedule.

        Args:
            name: The name of the schedule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.update_schedule(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SchedulesWithRawResponse:
        return self._with_raw_response


class AsyncSchedules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSchedulesWithRawResponse(client, server, auth)

    async def create_schedule(
        self,
        *,
        body: SchedulesRequest | SchedulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateScheduleResponse:
        """Creates a new schedule for one or more DataBrew jobs. Jobs can be run at a specific date and time, or at
        regular intervals.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.create_schedule(body=body, request_options=request_options))

    async def delete_schedule(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteScheduleResponse:
        """Deletes the specified DataBrew schedule.

        Args:
            name: The name of the schedule to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.delete_schedule(name, request_options=request_options))

    async def describe_schedule(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeScheduleResponse:
        """Returns the definition of a specific DataBrew schedule.

        Args:
            name: The name of the schedule to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.describe_schedule(name, request_options=request_options))

    async def list_schedules(
        self,
        *,
        job_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSchedulesResponse:
        """Lists the DataBrew schedules that are defined.

        Args:
            job_name: The name of the job that these schedules apply to.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_schedules(
                job_name=job_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateScheduleResponse:
        """Modifies the definition of an existing DataBrew schedule.

        Args:
            name: The name of the schedule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.update_schedule(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSchedulesWithRawResponse:
        return self._with_raw_response


class SchedulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_schedule(
        self,
        *,
        body: SchedulesRequest | SchedulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateScheduleResponse, CreateScheduleErrorBody]:
        """Creates a new schedule for one or more DataBrew jobs. Jobs can be run at a specific date and time, or at
        regular intervals.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/schedules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchedulesRequest | SchedulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateScheduleResponse],
            error_mapper=create_schedule_error_mapper,
            request_options=request_options,
        )

    def delete_schedule(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteScheduleResponse, DeleteScheduleErrorBody]:
        """Deletes the specified DataBrew schedule.

        Args:
            name: The name of the schedule to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteScheduleResponse],
            error_mapper=delete_schedule_error_mapper,
            request_options=request_options,
        )

    def describe_schedule(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeScheduleResponse, DescribeScheduleErrorBody]:
        """Returns the definition of a specific DataBrew schedule.

        Args:
            name: The name of the schedule to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeScheduleResponse],
            error_mapper=describe_schedule_error_mapper,
            request_options=request_options,
        )

    def list_schedules(
        self,
        *,
        job_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSchedulesResponse, ListSchedulesErrorBody]:
        """Lists the DataBrew schedules that are defined.

        Args:
            job_name: The name of the job that these schedules apply to.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedules"),
            query_params=[
                param[str | None]("jobName", job_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSchedulesResponse],
            error_mapper=list_schedules_error_mapper,
            request_options=request_options,
        )

    def update_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateScheduleResponse, UpdateScheduleErrorBody]:
        """Modifies the definition of an existing DataBrew schedule.

        Args:
            name: The name of the schedule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateScheduleResponse],
            error_mapper=update_schedule_error_mapper,
            request_options=request_options,
        )


class AsyncSchedulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_schedule(
        self,
        *,
        body: SchedulesRequest | SchedulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateScheduleResponse, CreateScheduleErrorBody]:
        """Creates a new schedule for one or more DataBrew jobs. Jobs can be run at a specific date and time, or at
        regular intervals.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/schedules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchedulesRequest | SchedulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateScheduleResponse],
            error_mapper=create_schedule_error_mapper,
            request_options=request_options,
        )

    async def delete_schedule(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteScheduleResponse, DeleteScheduleErrorBody]:
        """Deletes the specified DataBrew schedule.

        Args:
            name: The name of the schedule to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteScheduleResponse],
            error_mapper=delete_schedule_error_mapper,
            request_options=request_options,
        )

    async def describe_schedule(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeScheduleResponse, DescribeScheduleErrorBody]:
        """Returns the definition of a specific DataBrew schedule.

        Args:
            name: The name of the schedule to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeScheduleResponse],
            error_mapper=describe_schedule_error_mapper,
            request_options=request_options,
        )

    async def list_schedules(
        self,
        *,
        job_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSchedulesResponse, ListSchedulesErrorBody]:
        """Lists the DataBrew schedules that are defined.

        Args:
            job_name: The name of the job that these schedules apply to.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedules"),
            query_params=[
                param[str | None]("jobName", job_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSchedulesResponse],
            error_mapper=list_schedules_error_mapper,
            request_options=request_options,
        )

    async def update_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateScheduleResponse, UpdateScheduleErrorBody]:
        """Modifies the definition of an existing DataBrew schedule.

        Args:
            name: The name of the schedule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateScheduleResponse],
            error_mapper=update_schedule_error_mapper,
            request_options=request_options,
        )
