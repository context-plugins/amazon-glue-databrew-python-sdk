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
from ..errors.create_profile_job_error import CreateProfileJobErrorBody, create_profile_job_error_mapper
from ..errors.update_profile_job_error import UpdateProfileJobErrorBody, update_profile_job_error_mapper
from ..models.create_profile_job_response import CreateProfileJobResponse
from ..models.profile_jobs_request import ProfileJobsRequest, ProfileJobsRequestDict
from ..models.profile_jobs_request_update_profile_job import (
    ProfileJobsRequestUpdateProfileJob,
    ProfileJobsRequestUpdateProfileJobDict,
)
from ..models.update_profile_job_response import UpdateProfileJobResponse
from ..server.server import Server


class ProfileJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProfileJobsWithRawResponse(client, server, auth)

    def create_profile_job(
        self,
        *,
        body: ProfileJobsRequest | ProfileJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProfileJobResponse:
        """Creates a new job to analyze a dataset and create its data profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.create_profile_job(body=body, request_options=request_options))

    def update_profile_job(
        self,
        name: str,
        *,
        body: ProfileJobsRequestUpdateProfileJob | ProfileJobsRequestUpdateProfileJobDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProfileJobResponse:
        """Modifies the definition of an existing profile job.

        Args:
            name: The name of the job to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.update_profile_job(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ProfileJobsWithRawResponse:
        return self._with_raw_response


class AsyncProfileJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProfileJobsWithRawResponse(client, server, auth)

    async def create_profile_job(
        self,
        *,
        body: ProfileJobsRequest | ProfileJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProfileJobResponse:
        """Creates a new job to analyze a dataset and create its data profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.create_profile_job(body=body, request_options=request_options))

    async def update_profile_job(
        self,
        name: str,
        *,
        body: ProfileJobsRequestUpdateProfileJob | ProfileJobsRequestUpdateProfileJobDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProfileJobResponse:
        """Modifies the definition of an existing profile job.

        Args:
            name: The name of the job to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_profile_job(name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncProfileJobsWithRawResponse:
        return self._with_raw_response


class ProfileJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_profile_job(
        self,
        *,
        body: ProfileJobsRequest | ProfileJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProfileJobResponse, CreateProfileJobErrorBody]:
        """Creates a new job to analyze a dataset and create its data profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profileJobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfileJobsRequest | ProfileJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProfileJobResponse],
            error_mapper=create_profile_job_error_mapper,
            request_options=request_options,
        )

    def update_profile_job(
        self,
        name: str,
        *,
        body: ProfileJobsRequestUpdateProfileJob | ProfileJobsRequestUpdateProfileJobDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProfileJobResponse, UpdateProfileJobErrorBody]:
        """Modifies the definition of an existing profile job.

        Args:
            name: The name of the job to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/profileJobs/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfileJobsRequestUpdateProfileJob | ProfileJobsRequestUpdateProfileJobDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProfileJobResponse],
            error_mapper=update_profile_job_error_mapper,
            request_options=request_options,
        )


class AsyncProfileJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_profile_job(
        self,
        *,
        body: ProfileJobsRequest | ProfileJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProfileJobResponse, CreateProfileJobErrorBody]:
        """Creates a new job to analyze a dataset and create its data profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profileJobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfileJobsRequest | ProfileJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProfileJobResponse],
            error_mapper=create_profile_job_error_mapper,
            request_options=request_options,
        )

    async def update_profile_job(
        self,
        name: str,
        *,
        body: ProfileJobsRequestUpdateProfileJob | ProfileJobsRequestUpdateProfileJobDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProfileJobResponse, UpdateProfileJobErrorBody]:
        """Modifies the definition of an existing profile job.

        Args:
            name: The name of the job to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/profileJobs/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfileJobsRequestUpdateProfileJob | ProfileJobsRequestUpdateProfileJobDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProfileJobResponse],
            error_mapper=update_profile_job_error_mapper,
            request_options=request_options,
        )
