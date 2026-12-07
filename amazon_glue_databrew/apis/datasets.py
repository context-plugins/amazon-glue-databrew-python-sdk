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
from ..errors.create_dataset_error import CreateDatasetErrorBody, create_dataset_error_mapper
from ..errors.delete_dataset_error import DeleteDatasetErrorBody, delete_dataset_error_mapper
from ..errors.describe_dataset_error import DescribeDatasetErrorBody, describe_dataset_error_mapper
from ..errors.list_datasets_error import ListDatasetsErrorBody, list_datasets_error_mapper
from ..errors.update_dataset_error import UpdateDatasetErrorBody, update_dataset_error_mapper
from ..models.create_dataset_response import CreateDatasetResponse
from ..models.datasets_request import DatasetsRequest, DatasetsRequestDict
from ..models.datasets_request_update_dataset import DatasetsRequestUpdateDataset, DatasetsRequestUpdateDatasetDict
from ..models.delete_dataset_response import DeleteDatasetResponse
from ..models.describe_dataset_response import DescribeDatasetResponse
from ..models.list_datasets_response import ListDatasetsResponse
from ..models.update_dataset_response import UpdateDatasetResponse
from ..server.server import Server


class Datasets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DatasetsWithRawResponse(client, server, auth)

    def create_dataset(
        self,
        *,
        body: DatasetsRequest | DatasetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDatasetResponse:
        """Creates a new DataBrew dataset.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ConflictException | RawError``."""
        return unwrap(self._with_raw_response.create_dataset(body=body, request_options=request_options))

    def delete_dataset(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDatasetResponse:
        """Deletes a dataset from DataBrew.

        Args:
            name: The name of the dataset to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_dataset(name, request_options=request_options))

    def describe_dataset(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDatasetResponse:
        """Returns the definition of a specific DataBrew dataset.

        Args:
            name: The name of the dataset to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.describe_dataset(name, request_options=request_options))

    def list_datasets(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDatasetsResponse:
        """Lists all of the DataBrew datasets.

        Args:
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            self._with_raw_response.list_datasets(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_dataset(
        self,
        name: str,
        *,
        body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDatasetResponse:
        """Modifies the definition of an existing DataBrew dataset.

        Args:
            name: The name of the dataset to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.update_dataset(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DatasetsWithRawResponse:
        return self._with_raw_response


class AsyncDatasets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDatasetsWithRawResponse(client, server, auth)

    async def create_dataset(
        self,
        *,
        body: DatasetsRequest | DatasetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDatasetResponse:
        """Creates a new DataBrew dataset.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.create_dataset(body=body, request_options=request_options))

    async def delete_dataset(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDatasetResponse:
        """Deletes a dataset from DataBrew.

        Args:
            name: The name of the dataset to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_dataset(name, request_options=request_options))

    async def describe_dataset(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDatasetResponse:
        """Returns the definition of a specific DataBrew dataset.

        Args:
            name: The name of the dataset to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.describe_dataset(name, request_options=request_options))

    async def list_datasets(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDatasetsResponse:
        """Lists all of the DataBrew datasets.

        Args:
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_datasets(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_dataset(
        self,
        name: str,
        *,
        body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDatasetResponse:
        """Modifies the definition of an existing DataBrew dataset.

        Args:
            name: The name of the dataset to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.update_dataset(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDatasetsWithRawResponse:
        return self._with_raw_response


class DatasetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dataset(
        self,
        *,
        body: DatasetsRequest | DatasetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDatasetResponse, CreateDatasetErrorBody]:
        """Creates a new DataBrew dataset.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datasets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsRequest | DatasetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDatasetResponse],
            error_mapper=create_dataset_error_mapper,
            request_options=request_options,
        )

    def delete_dataset(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]:
        """Deletes a dataset from DataBrew.

        Args:
            name: The name of the dataset to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/datasets/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDatasetResponse],
            error_mapper=delete_dataset_error_mapper,
            request_options=request_options,
        )

    def describe_dataset(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDatasetResponse, DescribeDatasetErrorBody]:
        """Returns the definition of a specific DataBrew dataset.

        Args:
            name: The name of the dataset to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/datasets/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDatasetResponse],
            error_mapper=describe_dataset_error_mapper,
            request_options=request_options,
        )

    def list_datasets(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]:
        """Lists all of the DataBrew datasets.

        Args:
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/datasets"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDatasetsResponse],
            error_mapper=list_datasets_error_mapper,
            request_options=request_options,
        )

    def update_dataset(
        self,
        name: str,
        *,
        body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDatasetResponse, UpdateDatasetErrorBody]:
        """Modifies the definition of an existing DataBrew dataset.

        Args:
            name: The name of the dataset to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/datasets/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDatasetResponse],
            error_mapper=update_dataset_error_mapper,
            request_options=request_options,
        )


class AsyncDatasetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dataset(
        self,
        *,
        body: DatasetsRequest | DatasetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDatasetResponse, CreateDatasetErrorBody]:
        """Creates a new DataBrew dataset.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datasets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsRequest | DatasetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDatasetResponse],
            error_mapper=create_dataset_error_mapper,
            request_options=request_options,
        )

    async def delete_dataset(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]:
        """Deletes a dataset from DataBrew.

        Args:
            name: The name of the dataset to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/datasets/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDatasetResponse],
            error_mapper=delete_dataset_error_mapper,
            request_options=request_options,
        )

    async def describe_dataset(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDatasetResponse, DescribeDatasetErrorBody]:
        """Returns the definition of a specific DataBrew dataset.

        Args:
            name: The name of the dataset to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/datasets/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDatasetResponse],
            error_mapper=describe_dataset_error_mapper,
            request_options=request_options,
        )

    async def list_datasets(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]:
        """Lists all of the DataBrew datasets.

        Args:
            max_results: The maximum number of results to return in this request.
            next_token: The token returned by a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/datasets"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDatasetsResponse],
            error_mapper=list_datasets_error_mapper,
            request_options=request_options,
        )

    async def update_dataset(
        self,
        name: str,
        *,
        body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDatasetResponse, UpdateDatasetErrorBody]:
        """Modifies the definition of an existing DataBrew dataset.

        Args:
            name: The name of the dataset to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/datasets/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDatasetResponse],
            error_mapper=update_dataset_error_mapper,
            request_options=request_options,
        )
