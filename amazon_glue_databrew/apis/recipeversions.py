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
from ..errors.delete_recipe_version2_error import DeleteRecipeVersion2ErrorBody, delete_recipe_version2_error_mapper
from ..errors.list_recipe_versions_error import ListRecipeVersionsErrorBody, list_recipe_versions_error_mapper
from ..models.delete_recipe_version_response import DeleteRecipeVersionResponse
from ..models.list_recipe_versions_response import ListRecipeVersionsResponse
from ..server.server import Server


class Recipeversions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecipeversionsWithRawResponse(client, server, auth)

    def delete_recipe_version2(
        self, name: str, recipe_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteRecipeVersionResponse:
        """Deletes a single version of a DataBrew recipe.

        Args:
            name: The name of the recipe.
            recipe_version: The version of the recipe to be deleted. You can specify a numeric versions (X.Y) or
                LATEST_WORKING. LATEST_PUBLISHED is not supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_recipe_version2(name, recipe_version, request_options=request_options)
        )

    def list_recipe_versions(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRecipeVersionsResponse:
        """Lists the versions of a particular DataBrew recipe, except for LATEST_WORKING.

        Args:
            name: The name of the recipe for which to return version information.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            self._with_raw_response.list_recipe_versions(
                name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RecipeversionsWithRawResponse:
        return self._with_raw_response


class AsyncRecipeversions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecipeversionsWithRawResponse(client, server, auth)

    async def delete_recipe_version2(
        self, name: str, recipe_version: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteRecipeVersionResponse:
        """Deletes a single version of a DataBrew recipe.

        Args:
            name: The name of the recipe.
            recipe_version: The version of the recipe to be deleted. You can specify a numeric versions (X.Y) or
                LATEST_WORKING. LATEST_PUBLISHED is not supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_recipe_version2(name, recipe_version, request_options=request_options)
        )

    async def list_recipe_versions(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRecipeVersionsResponse:
        """Lists the versions of a particular DataBrew recipe, except for LATEST_WORKING.

        Args:
            name: The name of the recipe for which to return version information.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_recipe_versions(
                name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecipeversionsWithRawResponse:
        return self._with_raw_response


class RecipeversionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_recipe_version2(
        self, name: str, recipe_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteRecipeVersionResponse, DeleteRecipeVersion2ErrorBody]:
        """Deletes a single version of a DataBrew recipe.

        Args:
            name: The name of the recipe.
            recipe_version: The version of the recipe to be deleted. You can specify a numeric versions (X.Y) or
                LATEST_WORKING. LATEST_PUBLISHED is not supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/recipes/{Name}/recipeVersion/{RecipeVersion}"),
            path_params=[param[str]("Name", name), param[str]("RecipeVersion", recipe_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteRecipeVersionResponse],
            error_mapper=delete_recipe_version2_error_mapper,
            request_options=request_options,
        )

    def list_recipe_versions(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecipeVersionsResponse, ListRecipeVersionsErrorBody]:
        """Lists the versions of a particular DataBrew recipe, except for LATEST_WORKING.

        Args:
            name: The name of the recipe for which to return version information.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recipeVersions"),
            query_params=[
                param[str]("name", name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRecipeVersionsResponse],
            error_mapper=list_recipe_versions_error_mapper,
            request_options=request_options,
        )


class AsyncRecipeversionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_recipe_version2(
        self, name: str, recipe_version: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteRecipeVersionResponse, DeleteRecipeVersion2ErrorBody]:
        """Deletes a single version of a DataBrew recipe.

        Args:
            name: The name of the recipe.
            recipe_version: The version of the recipe to be deleted. You can specify a numeric versions (X.Y) or
                LATEST_WORKING. LATEST_PUBLISHED is not supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/recipes/{Name}/recipeVersion/{RecipeVersion}"),
            path_params=[param[str]("Name", name), param[str]("RecipeVersion", recipe_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteRecipeVersionResponse],
            error_mapper=delete_recipe_version2_error_mapper,
            request_options=request_options,
        )

    async def list_recipe_versions(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecipeVersionsResponse, ListRecipeVersionsErrorBody]:
        """Lists the versions of a particular DataBrew recipe, except for LATEST_WORKING.

        Args:
            name: The name of the recipe for which to return version information.
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recipeVersions"),
            query_params=[
                param[str]("name", name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRecipeVersionsResponse],
            error_mapper=list_recipe_versions_error_mapper,
            request_options=request_options,
        )
