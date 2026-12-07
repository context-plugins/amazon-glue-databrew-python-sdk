<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProfileJobs — operations

Accessor: `client.profile_jobs` · Source: `amazon_glue_databrew/apis/profile_jobs.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.profile_jobs.create_profile_job

- **Route**: `POST /profileJobs`
- **Auth**: `sigv4`
- **Signature**: `def create_profile_job(*, body: ProfileJobsRequest | ProfileJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateProfileJobResponse`
- **Returns (raw)**: `ApiResult[CreateProfileJobResponse, CreateProfileJobErrorBody]`
- **Error**: `CreateProfileJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileJobsRequest` | `amazon_glue_databrew/models/profile_jobs_request.py` |
| `ProfileJobsRequestDict` | `amazon_glue_databrew/models/profile_jobs_request.py` |
| `CreateProfileJobResponse` | `amazon_glue_databrew/models/create_profile_job_response.py` |
| `CreateProfileJobErrorBody` | `amazon_glue_databrew/errors/create_profile_job_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_glue_databrew/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.profile_jobs.update_profile_job

- **Route**: `PUT /profileJobs/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def update_profile_job(name: str, *, body: ProfileJobsRequestUpdateProfileJob | ProfileJobsRequestUpdateProfileJobDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdateProfileJobResponse`
- **Returns (raw)**: `ApiResult[UpdateProfileJobResponse, UpdateProfileJobErrorBody]`
- **Error**: `UpdateProfileJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileJobsRequestUpdateProfileJob` | `amazon_glue_databrew/models/profile_jobs_request_update_profile_job.py` |
| `ProfileJobsRequestUpdateProfileJobDict` | `amazon_glue_databrew/models/profile_jobs_request_update_profile_job.py` |
| `UpdateProfileJobResponse` | `amazon_glue_databrew/models/update_profile_job_response.py` |
| `UpdateProfileJobErrorBody` | `amazon_glue_databrew/errors/update_profile_job_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_glue_databrew/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

