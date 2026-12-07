<!-- Generated file — do not edit; regenerated with the SDK. -->

# RecipeJobs — operations

Accessor: `client.recipe_jobs` · Source: `amazon_glue_databrew/apis/recipe_jobs.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recipe_jobs.create_recipe_job

- **Route**: `POST /recipeJobs`
- **Auth**: `sigv4`
- **Signature**: `def create_recipe_job(*, body: RecipeJobsRequest | RecipeJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRecipeJobResponse`
- **Returns (raw)**: `ApiResult[CreateRecipeJobResponse, CreateRecipeJobErrorBody]`
- **Error**: `CreateRecipeJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecipeJobsRequest` | `amazon_glue_databrew/models/recipe_jobs_request.py` |
| `RecipeJobsRequestDict` | `amazon_glue_databrew/models/recipe_jobs_request.py` |
| `CreateRecipeJobResponse` | `amazon_glue_databrew/models/create_recipe_job_response.py` |
| `CreateRecipeJobErrorBody` | `amazon_glue_databrew/errors/create_recipe_job_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_glue_databrew/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.recipe_jobs.update_recipe_job

- **Route**: `PUT /recipeJobs/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def update_recipe_job(name: str, *, body: RecipeJobsRequestUpdateRecipeJob | RecipeJobsRequestUpdateRecipeJobDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdateRecipeJobResponse`
- **Returns (raw)**: `ApiResult[UpdateRecipeJobResponse, UpdateRecipeJobErrorBody]`
- **Error**: `UpdateRecipeJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecipeJobsRequestUpdateRecipeJob` | `amazon_glue_databrew/models/recipe_jobs_request_update_recipe_job.py` |
| `RecipeJobsRequestUpdateRecipeJobDict` | `amazon_glue_databrew/models/recipe_jobs_request_update_recipe_job.py` |
| `UpdateRecipeJobResponse` | `amazon_glue_databrew/models/update_recipe_job_response.py` |
| `UpdateRecipeJobErrorBody` | `amazon_glue_databrew/errors/update_recipe_job_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_glue_databrew/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

