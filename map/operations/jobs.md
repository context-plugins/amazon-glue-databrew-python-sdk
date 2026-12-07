<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `amazon_glue_databrew/apis/jobs.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.delete_job

- **Route**: `DELETE /jobs/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_job(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DeleteJobResponse`
- **Returns (raw)**: `ApiResult[DeleteJobResponse, DeleteJobErrorBody]`
- **Error**: `DeleteJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobResponse` | `amazon_glue_databrew/models/delete_job_response.py` |
| `DeleteJobErrorBody` | `amazon_glue_databrew/errors/delete_job_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.jobs.describe_job

- **Route**: `GET /jobs/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def describe_job(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DescribeJobResponse`
- **Returns (raw)**: `ApiResult[DescribeJobResponse, DescribeJobErrorBody]`
- **Error**: `DescribeJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobResponse` | `amazon_glue_databrew/models/describe_job_response.py` |
| `DescribeJobErrorBody` | `amazon_glue_databrew/errors/describe_job_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.jobs.describe_job_run

- **Route**: `GET /jobs/{Name}/jobRun/{RunId}`
- **Auth**: `sigv4`
- **Signature**: `def describe_job_run(name: str, run_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `run_id`
- **Params**: `name` — path `Name` · `run_id` — path `RunId`
- **Returns (parsed)**: `DescribeJobRunResponse`
- **Returns (raw)**: `ApiResult[DescribeJobRunResponse, DescribeJobRunErrorBody]`
- **Error**: `DescribeJobRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobRunResponse` | `amazon_glue_databrew/models/describe_job_run_response.py` |
| `DescribeJobRunErrorBody` | `amazon_glue_databrew/errors/describe_job_run_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.jobs.list_job_runs

- **Route**: `GET /jobs/{Name}/jobRuns`
- **Auth**: `sigv4`
- **Signature**: `def list_job_runs(name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListJobRunsResponse`
- **Returns (raw)**: `ApiResult[ListJobRunsResponse, ListJobRunsErrorBody]`
- **Error**: `ListJobRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobRunsResponse` | `amazon_glue_databrew/models/list_job_runs_response.py` |
| `ListJobRunsErrorBody` | `amazon_glue_databrew/errors/list_job_runs_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.jobs.list_jobs

- **Route**: `GET /jobs`
- **Auth**: `sigv4`
- **Signature**: `def list_jobs(*, dataset_name: str | None = None, max_results: int | None = None, next_token: str | None = None, project_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `dataset_name` — query `datasetName` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `project_name` — query `projectName`
- **Returns (parsed)**: `ListJobsResponse`
- **Returns (raw)**: `ApiResult[ListJobsResponse, ListJobsErrorBody]`
- **Error**: `ListJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobsResponse` | `amazon_glue_databrew/models/list_jobs_response.py` |
| `ListJobsErrorBody` | `amazon_glue_databrew/errors/list_jobs_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |

### client.jobs.start_job_run

- **Route**: `POST /jobs/{Name}/startJobRun`
- **Auth**: `sigv4`
- **Signature**: `def start_job_run(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `StartJobRunResponse`
- **Returns (raw)**: `ApiResult[StartJobRunResponse, StartJobRunErrorBody]`
- **Error**: `StartJobRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartJobRunResponse` | `amazon_glue_databrew/models/start_job_run_response.py` |
| `StartJobRunErrorBody` | `amazon_glue_databrew/errors/start_job_run_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.jobs.stop_job_run

- **Route**: `POST /jobs/{Name}/jobRun/{RunId}/stopJobRun`
- **Auth**: `sigv4`
- **Signature**: `def stop_job_run(name: str, run_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `run_id`
- **Params**: `name` — path `Name` · `run_id` — path `RunId`
- **Returns (parsed)**: `StopJobRunResponse`
- **Returns (raw)**: `ApiResult[StopJobRunResponse, StopJobRunErrorBody]`
- **Error**: `StopJobRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopJobRunResponse` | `amazon_glue_databrew/models/stop_job_run_response.py` |
| `StopJobRunErrorBody` | `amazon_glue_databrew/errors/stop_job_run_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

