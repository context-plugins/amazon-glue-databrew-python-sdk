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
from ..errors.create_recipe_job_error import CreateRecipeJobErrorBody, create_recipe_job_error_mapper
from ..errors.update_recipe_job_error import UpdateRecipeJobErrorBody, update_recipe_job_error_mapper
from ..models.create_recipe_job_response import CreateRecipeJobResponse
from ..models.recipe_jobs_request import RecipeJobsRequest, RecipeJobsRequestDict
from ..models.recipe_jobs_request_update_recipe_job import (
    RecipeJobsRequestUpdateRecipeJob,
    RecipeJobsRequestUpdateRecipeJobDict,
)
from ..models.update_recipe_job_response import UpdateRecipeJobResponse
from ..server.server import Server


class RecipeJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecipeJobsWithRawResponse(client, server, auth)

    def create_recipe_job(
        self,
        *,
        body: RecipeJobsRequest | RecipeJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRecipeJobResponse:
        """Creates a new job to transform input data, using steps defined in an existing Glue DataBrew recipe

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
        return unwrap(self._with_raw_response.create_recipe_job(body=body, request_options=request_options))

    def update_recipe_job(
        self,
        name: str,
        *,
        body: RecipeJobsRequestUpdateRecipeJob | RecipeJobsRequestUpdateRecipeJobDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRecipeJobResponse:
        """Modifies the definition of an existing DataBrew recipe job.

        Args:
            name: The name of the job to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.update_recipe_job(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RecipeJobsWithRawResponse:
        return self._with_raw_response


class AsyncRecipeJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecipeJobsWithRawResponse(client, server, auth)

    async def create_recipe_job(
        self,
        *,
        body: RecipeJobsRequest | RecipeJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRecipeJobResponse:
        """Creates a new job to transform input data, using steps defined in an existing Glue DataBrew recipe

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
        return unwrap(await self._with_raw_response.create_recipe_job(body=body, request_options=request_options))

    async def update_recipe_job(
        self,
        name: str,
        *,
        body: RecipeJobsRequestUpdateRecipeJob | RecipeJobsRequestUpdateRecipeJobDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRecipeJobResponse:
        """Modifies the definition of an existing DataBrew recipe job.

        Args:
            name: The name of the job to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.update_recipe_job(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRecipeJobsWithRawResponse:
        return self._with_raw_response


class RecipeJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_recipe_job(
        self,
        *,
        body: RecipeJobsRequest | RecipeJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecipeJobResponse, CreateRecipeJobErrorBody]:
        """Creates a new job to transform input data, using steps defined in an existing Glue DataBrew recipe

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recipeJobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipeJobsRequest | RecipeJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRecipeJobResponse],
            error_mapper=create_recipe_job_error_mapper,
            request_options=request_options,
        )

    def update_recipe_job(
        self,
        name: str,
        *,
        body: RecipeJobsRequestUpdateRecipeJob | RecipeJobsRequestUpdateRecipeJobDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRecipeJobResponse, UpdateRecipeJobErrorBody]:
        """Modifies the definition of an existing DataBrew recipe job.

        Args:
            name: The name of the job to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/recipeJobs/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipeJobsRequestUpdateRecipeJob | RecipeJobsRequestUpdateRecipeJobDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRecipeJobResponse],
            error_mapper=update_recipe_job_error_mapper,
            request_options=request_options,
        )


class AsyncRecipeJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_recipe_job(
        self,
        *,
        body: RecipeJobsRequest | RecipeJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecipeJobResponse, CreateRecipeJobErrorBody]:
        """Creates a new job to transform input data, using steps defined in an existing Glue DataBrew recipe

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recipeJobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipeJobsRequest | RecipeJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRecipeJobResponse],
            error_mapper=create_recipe_job_error_mapper,
            request_options=request_options,
        )

    async def update_recipe_job(
        self,
        name: str,
        *,
        body: RecipeJobsRequestUpdateRecipeJob | RecipeJobsRequestUpdateRecipeJobDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRecipeJobResponse, UpdateRecipeJobErrorBody]:
        """Modifies the definition of an existing DataBrew recipe job.

        Args:
            name: The name of the job to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/recipeJobs/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipeJobsRequestUpdateRecipeJob | RecipeJobsRequestUpdateRecipeJobDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRecipeJobResponse],
            error_mapper=update_recipe_job_error_mapper,
            request_options=request_options,
        )
