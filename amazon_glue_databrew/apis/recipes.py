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
from ..errors.batch_delete_recipe_version_error import (
    BatchDeleteRecipeVersionErrorBody,
    batch_delete_recipe_version_error_mapper,
)
from ..errors.create_recipe_error import CreateRecipeErrorBody, create_recipe_error_mapper
from ..errors.delete_recipe_version_error import DeleteRecipeVersionErrorBody, delete_recipe_version_error_mapper
from ..errors.describe_recipe_error import DescribeRecipeErrorBody, describe_recipe_error_mapper
from ..errors.list_recipes_error import ListRecipesErrorBody, list_recipes_error_mapper
from ..errors.publish_recipe_error import PublishRecipeErrorBody, publish_recipe_error_mapper
from ..errors.update_recipe_error import UpdateRecipeErrorBody, update_recipe_error_mapper
from ..models.batch_delete_recipe_version_response import BatchDeleteRecipeVersionResponse
from ..models.create_recipe_response import CreateRecipeResponse
from ..models.delete_recipe_version_response import DeleteRecipeVersionResponse
from ..models.describe_recipe_response import DescribeRecipeResponse
from ..models.list_recipes_response import ListRecipesResponse
from ..models.publish_recipe_response import PublishRecipeResponse
from ..models.recipes_batch_delete_recipe_version_request import (
    RecipesBatchDeleteRecipeVersionRequest,
    RecipesBatchDeleteRecipeVersionRequestDict,
)
from ..models.recipes_publish_recipe_request import RecipesPublishRecipeRequest, RecipesPublishRecipeRequestDict
from ..models.recipes_request import RecipesRequest, RecipesRequestDict
from ..models.recipes_request_update_recipe import RecipesRequestUpdateRecipe, RecipesRequestUpdateRecipeDict
from ..models.update_recipe_response import UpdateRecipeResponse
from ..server.server import Server


class Recipes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecipesWithRawResponse(client, server, auth)

    def batch_delete_recipe_version(
        self,
        name: str,
        *,
        body: RecipesBatchDeleteRecipeVersionRequest | RecipesBatchDeleteRecipeVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteRecipeVersionResponse:
        """Deletes one or more versions of a recipe at a time. The entire request will be rejected if: The recipe does
        not exist. There is an invalid version identifier in the list of versions. The version list is empty. The
        version list size exceeds 50. The version list contains duplicate entries. The request will complete
        successfully, but with partial failures, if: A version does not exist. A version is being used by a job. You
        specify LATEST_WORKING, but it's being used by a project. The version fails to be deleted. The LATEST_WORKING
        version will only be deleted if the recipe has no other versions. If you try to delete LATEST_WORKING while
        other versions exist (or if they can't be deleted), then LATEST_WORKING will be listed as partial failure in the
        response.

        Args:
            name: The name of the recipe whose versions are to be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_delete_recipe_version(name, body=body, request_options=request_options)
        )

    def create_recipe(
        self,
        *,
        body: RecipesRequest | RecipesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRecipeResponse:
        """Creates a new DataBrew recipe.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.create_recipe(body=body, request_options=request_options))

    def delete_recipe_version(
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
            self._with_raw_response.delete_recipe_version(name, recipe_version, request_options=request_options)
        )

    def describe_recipe(
        self, name: str, *, recipe_version: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeRecipeResponse:
        """Returns the definition of a specific DataBrew recipe corresponding to a particular version.

        Args:
            name: The name of the recipe to be described.
            recipe_version: The recipe version identifier. If this parameter isn't specified, then the latest published
                version is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_recipe(
                name, recipe_version=recipe_version, request_options=request_options
            ),
        )

    def list_recipes(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        recipe_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRecipesResponse:
        """Lists all of the DataBrew recipes that are defined.

        Args:
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            recipe_version: Return only those recipes with a version identifier of LATEST_WORKING or LATEST_PUBLISHED.
                If RecipeVersion is omitted, ListRecipes returns all of the LATEST_PUBLISHED recipe versions. Valid
                values: LATEST_WORKING | LATEST_PUBLISHED
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            self._with_raw_response.list_recipes(
                max_results=max_results,
                next_token=next_token,
                recipe_version=recipe_version,
                request_options=request_options,
            ),
        )

    def publish_recipe(
        self,
        name: str,
        *,
        body: RecipesPublishRecipeRequest | RecipesPublishRecipeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PublishRecipeResponse:
        """Publishes a new version of a DataBrew recipe.

        Args:
            name: The name of the recipe to be published.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.publish_recipe(name, body=body, request_options=request_options))

    def update_recipe(
        self,
        name: str,
        *,
        body: RecipesRequestUpdateRecipe | RecipesRequestUpdateRecipeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRecipeResponse:
        """Modifies the definition of the LATEST_WORKING version of a DataBrew recipe.

        Args:
            name: The name of the recipe to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.update_recipe(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RecipesWithRawResponse:
        return self._with_raw_response


class AsyncRecipes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecipesWithRawResponse(client, server, auth)

    async def batch_delete_recipe_version(
        self,
        name: str,
        *,
        body: RecipesBatchDeleteRecipeVersionRequest | RecipesBatchDeleteRecipeVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteRecipeVersionResponse:
        """Deletes one or more versions of a recipe at a time. The entire request will be rejected if: The recipe does
        not exist. There is an invalid version identifier in the list of versions. The version list is empty. The
        version list size exceeds 50. The version list contains duplicate entries. The request will complete
        successfully, but with partial failures, if: A version does not exist. A version is being used by a job. You
        specify LATEST_WORKING, but it's being used by a project. The version fails to be deleted. The LATEST_WORKING
        version will only be deleted if the recipe has no other versions. If you try to delete LATEST_WORKING while
        other versions exist (or if they can't be deleted), then LATEST_WORKING will be listed as partial failure in the
        response.

        Args:
            name: The name of the recipe whose versions are to be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_recipe_version(name, body=body, request_options=request_options)
        )

    async def create_recipe(
        self,
        *,
        body: RecipesRequest | RecipesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRecipeResponse:
        """Creates a new DataBrew recipe.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.create_recipe(body=body, request_options=request_options))

    async def delete_recipe_version(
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
            await self._with_raw_response.delete_recipe_version(name, recipe_version, request_options=request_options)
        )

    async def describe_recipe(
        self, name: str, *, recipe_version: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeRecipeResponse:
        """Returns the definition of a specific DataBrew recipe corresponding to a particular version.

        Args:
            name: The name of the recipe to be described.
            recipe_version: The recipe version identifier. If this parameter isn't specified, then the latest published
                version is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_recipe(
                name, recipe_version=recipe_version, request_options=request_options
            ),
        )

    async def list_recipes(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        recipe_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRecipesResponse:
        """Lists all of the DataBrew recipes that are defined.

        Args:
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            recipe_version: Return only those recipes with a version identifier of LATEST_WORKING or LATEST_PUBLISHED.
                If RecipeVersion is omitted, ListRecipes returns all of the LATEST_PUBLISHED recipe versions. Valid
                values: LATEST_WORKING | LATEST_PUBLISHED
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_recipes(
                max_results=max_results,
                next_token=next_token,
                recipe_version=recipe_version,
                request_options=request_options,
            ),
        )

    async def publish_recipe(
        self,
        name: str,
        *,
        body: RecipesPublishRecipeRequest | RecipesPublishRecipeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PublishRecipeResponse:
        """Publishes a new version of a DataBrew recipe.

        Args:
            name: The name of the recipe to be published.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.publish_recipe(name, body=body, request_options=request_options))

    async def update_recipe(
        self,
        name: str,
        *,
        body: RecipesRequestUpdateRecipe | RecipesRequestUpdateRecipeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRecipeResponse:
        """Modifies the definition of the LATEST_WORKING version of a DataBrew recipe.

        Args:
            name: The name of the recipe to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.update_recipe(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRecipesWithRawResponse:
        return self._with_raw_response


class RecipesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_delete_recipe_version(
        self,
        name: str,
        *,
        body: RecipesBatchDeleteRecipeVersionRequest | RecipesBatchDeleteRecipeVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteRecipeVersionResponse, BatchDeleteRecipeVersionErrorBody]:
        """Deletes one or more versions of a recipe at a time. The entire request will be rejected if: The recipe does
        not exist. There is an invalid version identifier in the list of versions. The version list is empty. The
        version list size exceeds 50. The version list contains duplicate entries. The request will complete
        successfully, but with partial failures, if: A version does not exist. A version is being used by a job. You
        specify LATEST_WORKING, but it's being used by a project. The version fails to be deleted. The LATEST_WORKING
        version will only be deleted if the recipe has no other versions. If you try to delete LATEST_WORKING while
        other versions exist (or if they can't be deleted), then LATEST_WORKING will be listed as partial failure in the
        response.

        Args:
            name: The name of the recipe whose versions are to be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recipes/{Name}/batchDeleteRecipeVersion"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipesBatchDeleteRecipeVersionRequest | RecipesBatchDeleteRecipeVersionRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteRecipeVersionResponse],
            error_mapper=batch_delete_recipe_version_error_mapper,
            request_options=request_options,
        )

    def create_recipe(
        self,
        *,
        body: RecipesRequest | RecipesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecipeResponse, CreateRecipeErrorBody]:
        """Creates a new DataBrew recipe.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recipes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipesRequest | RecipesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRecipeResponse],
            error_mapper=create_recipe_error_mapper,
            request_options=request_options,
        )

    def delete_recipe_version(
        self, name: str, recipe_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteRecipeVersionResponse, DeleteRecipeVersionErrorBody]:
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
            error_mapper=delete_recipe_version_error_mapper,
            request_options=request_options,
        )

    def describe_recipe(
        self, name: str, *, recipe_version: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRecipeResponse, DescribeRecipeErrorBody]:
        """Returns the definition of a specific DataBrew recipe corresponding to a particular version.

        Args:
            name: The name of the recipe to be described.
            recipe_version: The recipe version identifier. If this parameter isn't specified, then the latest published
                version is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recipes/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("recipeVersion", recipe_version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeRecipeResponse],
            error_mapper=describe_recipe_error_mapper,
            request_options=request_options,
        )

    def list_recipes(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        recipe_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecipesResponse, ListRecipesErrorBody]:
        """Lists all of the DataBrew recipes that are defined.

        Args:
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            recipe_version: Return only those recipes with a version identifier of LATEST_WORKING or LATEST_PUBLISHED.
                If RecipeVersion is omitted, ListRecipes returns all of the LATEST_PUBLISHED recipe versions. Valid
                values: LATEST_WORKING | LATEST_PUBLISHED
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recipes"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("recipeVersion", recipe_version),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRecipesResponse],
            error_mapper=list_recipes_error_mapper,
            request_options=request_options,
        )

    def publish_recipe(
        self,
        name: str,
        *,
        body: RecipesPublishRecipeRequest | RecipesPublishRecipeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PublishRecipeResponse, PublishRecipeErrorBody]:
        """Publishes a new version of a DataBrew recipe.

        Args:
            name: The name of the recipe to be published.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recipes/{Name}/publishRecipe"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipesPublishRecipeRequest | RecipesPublishRecipeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PublishRecipeResponse],
            error_mapper=publish_recipe_error_mapper,
            request_options=request_options,
        )

    def update_recipe(
        self,
        name: str,
        *,
        body: RecipesRequestUpdateRecipe | RecipesRequestUpdateRecipeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRecipeResponse, UpdateRecipeErrorBody]:
        """Modifies the definition of the LATEST_WORKING version of a DataBrew recipe.

        Args:
            name: The name of the recipe to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/recipes/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipesRequestUpdateRecipe | RecipesRequestUpdateRecipeDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRecipeResponse],
            error_mapper=update_recipe_error_mapper,
            request_options=request_options,
        )


class AsyncRecipesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_delete_recipe_version(
        self,
        name: str,
        *,
        body: RecipesBatchDeleteRecipeVersionRequest | RecipesBatchDeleteRecipeVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteRecipeVersionResponse, BatchDeleteRecipeVersionErrorBody]:
        """Deletes one or more versions of a recipe at a time. The entire request will be rejected if: The recipe does
        not exist. There is an invalid version identifier in the list of versions. The version list is empty. The
        version list size exceeds 50. The version list contains duplicate entries. The request will complete
        successfully, but with partial failures, if: A version does not exist. A version is being used by a job. You
        specify LATEST_WORKING, but it's being used by a project. The version fails to be deleted. The LATEST_WORKING
        version will only be deleted if the recipe has no other versions. If you try to delete LATEST_WORKING while
        other versions exist (or if they can't be deleted), then LATEST_WORKING will be listed as partial failure in the
        response.

        Args:
            name: The name of the recipe whose versions are to be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recipes/{Name}/batchDeleteRecipeVersion"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipesBatchDeleteRecipeVersionRequest | RecipesBatchDeleteRecipeVersionRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteRecipeVersionResponse],
            error_mapper=batch_delete_recipe_version_error_mapper,
            request_options=request_options,
        )

    async def create_recipe(
        self,
        *,
        body: RecipesRequest | RecipesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecipeResponse, CreateRecipeErrorBody]:
        """Creates a new DataBrew recipe.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recipes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipesRequest | RecipesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRecipeResponse],
            error_mapper=create_recipe_error_mapper,
            request_options=request_options,
        )

    async def delete_recipe_version(
        self, name: str, recipe_version: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteRecipeVersionResponse, DeleteRecipeVersionErrorBody]:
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
            error_mapper=delete_recipe_version_error_mapper,
            request_options=request_options,
        )

    async def describe_recipe(
        self, name: str, *, recipe_version: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRecipeResponse, DescribeRecipeErrorBody]:
        """Returns the definition of a specific DataBrew recipe corresponding to a particular version.

        Args:
            name: The name of the recipe to be described.
            recipe_version: The recipe version identifier. If this parameter isn't specified, then the latest published
                version is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recipes/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("recipeVersion", recipe_version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeRecipeResponse],
            error_mapper=describe_recipe_error_mapper,
            request_options=request_options,
        )

    async def list_recipes(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        recipe_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecipesResponse, ListRecipesErrorBody]:
        """Lists all of the DataBrew recipes that are defined.

        Args:
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            recipe_version: Return only those recipes with a version identifier of LATEST_WORKING or LATEST_PUBLISHED.
                If RecipeVersion is omitted, ListRecipes returns all of the LATEST_PUBLISHED recipe versions. Valid
                values: LATEST_WORKING | LATEST_PUBLISHED
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recipes"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("recipeVersion", recipe_version),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRecipesResponse],
            error_mapper=list_recipes_error_mapper,
            request_options=request_options,
        )

    async def publish_recipe(
        self,
        name: str,
        *,
        body: RecipesPublishRecipeRequest | RecipesPublishRecipeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PublishRecipeResponse, PublishRecipeErrorBody]:
        """Publishes a new version of a DataBrew recipe.

        Args:
            name: The name of the recipe to be published.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recipes/{Name}/publishRecipe"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipesPublishRecipeRequest | RecipesPublishRecipeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PublishRecipeResponse],
            error_mapper=publish_recipe_error_mapper,
            request_options=request_options,
        )

    async def update_recipe(
        self,
        name: str,
        *,
        body: RecipesRequestUpdateRecipe | RecipesRequestUpdateRecipeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRecipeResponse, UpdateRecipeErrorBody]:
        """Modifies the definition of the LATEST_WORKING version of a DataBrew recipe.

        Args:
            name: The name of the recipe to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/recipes/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecipesRequestUpdateRecipe | RecipesRequestUpdateRecipeDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRecipeResponse],
            error_mapper=update_recipe_error_mapper,
            request_options=request_options,
        )
