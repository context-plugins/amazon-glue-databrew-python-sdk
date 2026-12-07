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
from ..errors.create_project_error import CreateProjectErrorBody, create_project_error_mapper
from ..errors.delete_project_error import DeleteProjectErrorBody, delete_project_error_mapper
from ..errors.describe_project_error import DescribeProjectErrorBody, describe_project_error_mapper
from ..errors.list_projects_error import ListProjectsErrorBody, list_projects_error_mapper
from ..errors.send_project_session_action_error import (
    SendProjectSessionActionErrorBody,
    send_project_session_action_error_mapper,
)
from ..errors.start_project_session_error import StartProjectSessionErrorBody, start_project_session_error_mapper
from ..errors.update_project_error import UpdateProjectErrorBody, update_project_error_mapper
from ..models.create_project_response import CreateProjectResponse
from ..models.delete_project_response import DeleteProjectResponse
from ..models.describe_project_response import DescribeProjectResponse
from ..models.list_projects_response import ListProjectsResponse
from ..models.projects_request import ProjectsRequest, ProjectsRequestDict
from ..models.projects_request_update_project import ProjectsRequestUpdateProject, ProjectsRequestUpdateProjectDict
from ..models.projects_send_project_session_action_request import (
    ProjectsSendProjectSessionActionRequest,
    ProjectsSendProjectSessionActionRequestDict,
)
from ..models.projects_start_project_session_request import (
    ProjectsStartProjectSessionRequest,
    ProjectsStartProjectSessionRequestDict,
)
from ..models.send_project_session_action_response import SendProjectSessionActionResponse
from ..models.start_project_session_response import StartProjectSessionResponse
from ..models.update_project_response import UpdateProjectResponse
from ..server.server import Server


class Projects:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProjectsWithRawResponse(client, server, auth)

    def create_project(
        self,
        *,
        body: ProjectsRequest | ProjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProjectResponse:
        """Creates a new DataBrew project.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_project(body=body, request_options=request_options))

    def delete_project(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteProjectResponse:
        """Deletes an existing DataBrew project.

        Args:
            name: The name of the project to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_project(name, request_options=request_options))

    def describe_project(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeProjectResponse:
        """Returns the definition of a specific DataBrew project.

        Args:
            name: The name of the project to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.describe_project(name, request_options=request_options))

    def list_projects(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProjectsResponse:
        """Lists all of the DataBrew projects that are defined.

        Args:
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: The maximum number of results to return in this request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            self._with_raw_response.list_projects(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def send_project_session_action(
        self,
        name: str,
        *,
        body: ProjectsSendProjectSessionActionRequest | ProjectsSendProjectSessionActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendProjectSessionActionResponse:
        """Performs a recipe step within an interactive DataBrew session that's currently open.

        Args:
            name: The name of the project to apply the action to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.send_project_session_action(name, body=body, request_options=request_options)
        )

    def start_project_session(
        self,
        name: str,
        *,
        body: ProjectsStartProjectSessionRequest | ProjectsStartProjectSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartProjectSessionResponse:
        """Creates an interactive session, enabling you to manipulate data in a DataBrew project.

        Args:
            name: The name of the project to act upon.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException |
                ConflictException | RawError``."""
        return unwrap(self._with_raw_response.start_project_session(name, body=body, request_options=request_options))

    def update_project(
        self,
        name: str,
        *,
        body: ProjectsRequestUpdateProject | ProjectsRequestUpdateProjectDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProjectResponse:
        """Modifies the definition of an existing DataBrew project.

        Args:
            name: The name of the project to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.update_project(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ProjectsWithRawResponse:
        return self._with_raw_response


class AsyncProjects:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProjectsWithRawResponse(client, server, auth)

    async def create_project(
        self,
        *,
        body: ProjectsRequest | ProjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProjectResponse:
        """Creates a new DataBrew project.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_project(body=body, request_options=request_options))

    async def delete_project(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteProjectResponse:
        """Deletes an existing DataBrew project.

        Args:
            name: The name of the project to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_project(name, request_options=request_options))

    async def describe_project(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeProjectResponse:
        """Returns the definition of a specific DataBrew project.

        Args:
            name: The name of the project to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.describe_project(name, request_options=request_options))

    async def list_projects(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProjectsResponse:
        """Lists all of the DataBrew projects that are defined.

        Args:
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: The maximum number of results to return in this request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_projects(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def send_project_session_action(
        self,
        name: str,
        *,
        body: ProjectsSendProjectSessionActionRequest | ProjectsSendProjectSessionActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendProjectSessionActionResponse:
        """Performs a recipe step within an interactive DataBrew session that's currently open.

        Args:
            name: The name of the project to apply the action to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.send_project_session_action(name, body=body, request_options=request_options)
        )

    async def start_project_session(
        self,
        name: str,
        *,
        body: ProjectsStartProjectSessionRequest | ProjectsStartProjectSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartProjectSessionResponse:
        """Creates an interactive session, enabling you to manipulate data in a DataBrew project.

        Args:
            name: The name of the project to act upon.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException |
                ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_project_session(name, body=body, request_options=request_options)
        )

    async def update_project(
        self,
        name: str,
        *,
        body: ProjectsRequestUpdateProject | ProjectsRequestUpdateProjectDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProjectResponse:
        """Modifies the definition of an existing DataBrew project.

        Args:
            name: The name of the project to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.update_project(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncProjectsWithRawResponse:
        return self._with_raw_response


class ProjectsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_project(
        self,
        *,
        body: ProjectsRequest | ProjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProjectResponse, CreateProjectErrorBody]:
        """Creates a new DataBrew project.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/projects"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProjectsRequest | ProjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProjectResponse],
            error_mapper=create_project_error_mapper,
            request_options=request_options,
        )

    def delete_project(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteProjectResponse, DeleteProjectErrorBody]:
        """Deletes an existing DataBrew project.

        Args:
            name: The name of the project to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/projects/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteProjectResponse],
            error_mapper=delete_project_error_mapper,
            request_options=request_options,
        )

    def describe_project(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeProjectResponse, DescribeProjectErrorBody]:
        """Returns the definition of a specific DataBrew project.

        Args:
            name: The name of the project to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/projects/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeProjectResponse],
            error_mapper=describe_project_error_mapper,
            request_options=request_options,
        )

    def list_projects(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectsResponse, ListProjectsErrorBody]:
        """Lists all of the DataBrew projects that are defined.

        Args:
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: The maximum number of results to return in this request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/projects"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProjectsResponse],
            error_mapper=list_projects_error_mapper,
            request_options=request_options,
        )

    def send_project_session_action(
        self,
        name: str,
        *,
        body: ProjectsSendProjectSessionActionRequest | ProjectsSendProjectSessionActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendProjectSessionActionResponse, SendProjectSessionActionErrorBody]:
        """Performs a recipe step within an interactive DataBrew session that's currently open.

        Args:
            name: The name of the project to apply the action to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/projects/{Name}/sendProjectSessionAction"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ProjectsSendProjectSessionActionRequest | ProjectsSendProjectSessionActionRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendProjectSessionActionResponse],
            error_mapper=send_project_session_action_error_mapper,
            request_options=request_options,
        )

    def start_project_session(
        self,
        name: str,
        *,
        body: ProjectsStartProjectSessionRequest | ProjectsStartProjectSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartProjectSessionResponse, StartProjectSessionErrorBody]:
        """Creates an interactive session, enabling you to manipulate data in a DataBrew project.

        Args:
            name: The name of the project to act upon.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/projects/{Name}/startProjectSession"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProjectsStartProjectSessionRequest | ProjectsStartProjectSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartProjectSessionResponse],
            error_mapper=start_project_session_error_mapper,
            request_options=request_options,
        )

    def update_project(
        self,
        name: str,
        *,
        body: ProjectsRequestUpdateProject | ProjectsRequestUpdateProjectDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProjectResponse, UpdateProjectErrorBody]:
        """Modifies the definition of an existing DataBrew project.

        Args:
            name: The name of the project to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/projects/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProjectsRequestUpdateProject | ProjectsRequestUpdateProjectDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProjectResponse],
            error_mapper=update_project_error_mapper,
            request_options=request_options,
        )


class AsyncProjectsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_project(
        self,
        *,
        body: ProjectsRequest | ProjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProjectResponse, CreateProjectErrorBody]:
        """Creates a new DataBrew project.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/projects"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProjectsRequest | ProjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProjectResponse],
            error_mapper=create_project_error_mapper,
            request_options=request_options,
        )

    async def delete_project(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteProjectResponse, DeleteProjectErrorBody]:
        """Deletes an existing DataBrew project.

        Args:
            name: The name of the project to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/projects/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteProjectResponse],
            error_mapper=delete_project_error_mapper,
            request_options=request_options,
        )

    async def describe_project(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeProjectResponse, DescribeProjectErrorBody]:
        """Returns the definition of a specific DataBrew project.

        Args:
            name: The name of the project to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/projects/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeProjectResponse],
            error_mapper=describe_project_error_mapper,
            request_options=request_options,
        )

    async def list_projects(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectsResponse, ListProjectsErrorBody]:
        """Lists all of the DataBrew projects that are defined.

        Args:
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: The maximum number of results to return in this request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/projects"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProjectsResponse],
            error_mapper=list_projects_error_mapper,
            request_options=request_options,
        )

    async def send_project_session_action(
        self,
        name: str,
        *,
        body: ProjectsSendProjectSessionActionRequest | ProjectsSendProjectSessionActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendProjectSessionActionResponse, SendProjectSessionActionErrorBody]:
        """Performs a recipe step within an interactive DataBrew session that's currently open.

        Args:
            name: The name of the project to apply the action to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/projects/{Name}/sendProjectSessionAction"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ProjectsSendProjectSessionActionRequest | ProjectsSendProjectSessionActionRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendProjectSessionActionResponse],
            error_mapper=send_project_session_action_error_mapper,
            request_options=request_options,
        )

    async def start_project_session(
        self,
        name: str,
        *,
        body: ProjectsStartProjectSessionRequest | ProjectsStartProjectSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartProjectSessionResponse, StartProjectSessionErrorBody]:
        """Creates an interactive session, enabling you to manipulate data in a DataBrew project.

        Args:
            name: The name of the project to act upon.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/projects/{Name}/startProjectSession"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProjectsStartProjectSessionRequest | ProjectsStartProjectSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartProjectSessionResponse],
            error_mapper=start_project_session_error_mapper,
            request_options=request_options,
        )

    async def update_project(
        self,
        name: str,
        *,
        body: ProjectsRequestUpdateProject | ProjectsRequestUpdateProjectDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProjectResponse, UpdateProjectErrorBody]:
        """Modifies the definition of an existing DataBrew project.

        Args:
            name: The name of the project to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/projects/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProjectsRequestUpdateProject | ProjectsRequestUpdateProjectDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProjectResponse],
            error_mapper=update_project_error_mapper,
            request_options=request_options,
        )
