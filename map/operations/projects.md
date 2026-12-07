<!-- Generated file — do not edit; regenerated with the SDK. -->

# Projects — operations

Accessor: `client.projects` · Source: `amazon_glue_databrew/apis/projects.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.projects.create_project

- **Route**: `POST /projects`
- **Auth**: `sigv4`
- **Signature**: `def create_project(*, body: ProjectsRequest | ProjectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateProjectResponse`
- **Returns (raw)**: `ApiResult[CreateProjectResponse, CreateProjectErrorBody]`
- **Error**: `CreateProjectErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProjectsRequest` | `amazon_glue_databrew/models/projects_request.py` |
| `ProjectsRequestDict` | `amazon_glue_databrew/models/projects_request.py` |
| `CreateProjectResponse` | `amazon_glue_databrew/models/create_project_response.py` |
| `CreateProjectErrorBody` | `amazon_glue_databrew/errors/create_project_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |
| `InternalServerException` | `amazon_glue_databrew/models/internal_server_exception.py` |

### client.projects.delete_project

- **Route**: `DELETE /projects/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_project(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DeleteProjectResponse`
- **Returns (raw)**: `ApiResult[DeleteProjectResponse, DeleteProjectErrorBody]`
- **Error**: `DeleteProjectErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProjectResponse` | `amazon_glue_databrew/models/delete_project_response.py` |
| `DeleteProjectErrorBody` | `amazon_glue_databrew/errors/delete_project_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.projects.describe_project

- **Route**: `GET /projects/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def describe_project(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DescribeProjectResponse`
- **Returns (raw)**: `ApiResult[DescribeProjectResponse, DescribeProjectErrorBody]`
- **Error**: `DescribeProjectErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeProjectResponse` | `amazon_glue_databrew/models/describe_project_response.py` |
| `DescribeProjectErrorBody` | `amazon_glue_databrew/errors/describe_project_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.projects.list_projects

- **Route**: `GET /projects`
- **Auth**: `sigv4`
- **Signature**: `def list_projects(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListProjectsResponse`
- **Returns (raw)**: `ApiResult[ListProjectsResponse, ListProjectsErrorBody]`
- **Error**: `ListProjectsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProjectsResponse` | `amazon_glue_databrew/models/list_projects_response.py` |
| `ListProjectsErrorBody` | `amazon_glue_databrew/errors/list_projects_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |

### client.projects.send_project_session_action

- **Route**: `PUT /projects/{Name}/sendProjectSessionAction`
- **Auth**: `sigv4`
- **Signature**: `def send_project_session_action(name: str, *, body: ProjectsSendProjectSessionActionRequest | ProjectsSendProjectSessionActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `SendProjectSessionActionResponse`
- **Returns (raw)**: `ApiResult[SendProjectSessionActionResponse, SendProjectSessionActionErrorBody]`
- **Error**: `SendProjectSessionActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProjectsSendProjectSessionActionRequest` | `amazon_glue_databrew/models/projects_send_project_session_action_request.py` |
| `ProjectsSendProjectSessionActionRequestDict` | `amazon_glue_databrew/models/projects_send_project_session_action_request.py` |
| `SendProjectSessionActionResponse` | `amazon_glue_databrew/models/send_project_session_action_response.py` |
| `SendProjectSessionActionErrorBody` | `amazon_glue_databrew/errors/send_project_session_action_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.projects.start_project_session

- **Route**: `PUT /projects/{Name}/startProjectSession`
- **Auth**: `sigv4`
- **Signature**: `def start_project_session(name: str, *, body: ProjectsStartProjectSessionRequest | ProjectsStartProjectSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `StartProjectSessionResponse`
- **Returns (raw)**: `ApiResult[StartProjectSessionResponse, StartProjectSessionErrorBody]`
- **Error**: `StartProjectSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProjectsStartProjectSessionRequest` | `amazon_glue_databrew/models/projects_start_project_session_request.py` |
| `ProjectsStartProjectSessionRequestDict` | `amazon_glue_databrew/models/projects_start_project_session_request.py` |
| `StartProjectSessionResponse` | `amazon_glue_databrew/models/start_project_session_response.py` |
| `StartProjectSessionErrorBody` | `amazon_glue_databrew/errors/start_project_session_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.projects.update_project

- **Route**: `PUT /projects/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def update_project(name: str, *, body: ProjectsRequestUpdateProject | ProjectsRequestUpdateProjectDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdateProjectResponse`
- **Returns (raw)**: `ApiResult[UpdateProjectResponse, UpdateProjectErrorBody]`
- **Error**: `UpdateProjectErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProjectsRequestUpdateProject` | `amazon_glue_databrew/models/projects_request_update_project.py` |
| `ProjectsRequestUpdateProjectDict` | `amazon_glue_databrew/models/projects_request_update_project.py` |
| `UpdateProjectResponse` | `amazon_glue_databrew/models/update_project_response.py` |
| `UpdateProjectErrorBody` | `amazon_glue_databrew/errors/update_project_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

