<!-- Generated file — do not edit; regenerated with the SDK. -->

# Schedules — operations

Accessor: `client.schedules` · Source: `amazon_glue_databrew/apis/schedules.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.schedules.create_schedule

- **Route**: `POST /schedules`
- **Auth**: `sigv4`
- **Signature**: `def create_schedule(*, body: SchedulesRequest | SchedulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateScheduleResponse`
- **Returns (raw)**: `ApiResult[CreateScheduleResponse, CreateScheduleErrorBody]`
- **Error**: `CreateScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SchedulesRequest` | `amazon_glue_databrew/models/schedules_request.py` |
| `SchedulesRequestDict` | `amazon_glue_databrew/models/schedules_request.py` |
| `CreateScheduleResponse` | `amazon_glue_databrew/models/create_schedule_response.py` |
| `CreateScheduleErrorBody` | `amazon_glue_databrew/errors/create_schedule_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.schedules.delete_schedule

- **Route**: `DELETE /schedules/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_schedule(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DeleteScheduleResponse`
- **Returns (raw)**: `ApiResult[DeleteScheduleResponse, DeleteScheduleErrorBody]`
- **Error**: `DeleteScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteScheduleResponse` | `amazon_glue_databrew/models/delete_schedule_response.py` |
| `DeleteScheduleErrorBody` | `amazon_glue_databrew/errors/delete_schedule_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.schedules.describe_schedule

- **Route**: `GET /schedules/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def describe_schedule(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DescribeScheduleResponse`
- **Returns (raw)**: `ApiResult[DescribeScheduleResponse, DescribeScheduleErrorBody]`
- **Error**: `DescribeScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeScheduleResponse` | `amazon_glue_databrew/models/describe_schedule_response.py` |
| `DescribeScheduleErrorBody` | `amazon_glue_databrew/errors/describe_schedule_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.schedules.list_schedules

- **Route**: `GET /schedules`
- **Auth**: `sigv4`
- **Signature**: `def list_schedules(*, job_name: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `job_name` — query `jobName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSchedulesResponse`
- **Returns (raw)**: `ApiResult[ListSchedulesResponse, ListSchedulesErrorBody]`
- **Error**: `ListSchedulesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSchedulesResponse` | `amazon_glue_databrew/models/list_schedules_response.py` |
| `ListSchedulesErrorBody` | `amazon_glue_databrew/errors/list_schedules_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |

### client.schedules.update_schedule

- **Route**: `PUT /schedules/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def update_schedule(name: str, *, body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdateScheduleResponse`
- **Returns (raw)**: `ApiResult[UpdateScheduleResponse, UpdateScheduleErrorBody]`
- **Error**: `UpdateScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SchedulesRequestUpdateSchedule` | `amazon_glue_databrew/models/schedules_request_update_schedule.py` |
| `SchedulesRequestUpdateScheduleDict` | `amazon_glue_databrew/models/schedules_request_update_schedule.py` |
| `UpdateScheduleResponse` | `amazon_glue_databrew/models/update_schedule_response.py` |
| `UpdateScheduleErrorBody` | `amazon_glue_databrew/errors/update_schedule_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

