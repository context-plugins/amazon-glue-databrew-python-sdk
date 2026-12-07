<!-- Generated file — do not edit; regenerated with the SDK. -->

# Datasets — operations

Accessor: `client.datasets` · Source: `amazon_glue_databrew/apis/datasets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.datasets.create_dataset

- **Route**: `POST /datasets`
- **Auth**: `sigv4`
- **Signature**: `def create_dataset(*, body: DatasetsRequest | DatasetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDatasetResponse`
- **Returns (raw)**: `ApiResult[CreateDatasetResponse, CreateDatasetErrorBody]`
- **Error**: `CreateDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasetsRequest` | `amazon_glue_databrew/models/datasets_request.py` |
| `DatasetsRequestDict` | `amazon_glue_databrew/models/datasets_request.py` |
| `CreateDatasetResponse` | `amazon_glue_databrew/models/create_dataset_response.py` |
| `CreateDatasetErrorBody` | `amazon_glue_databrew/errors/create_dataset_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_glue_databrew/models/access_denied_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.datasets.delete_dataset

- **Route**: `DELETE /datasets/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_dataset(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DeleteDatasetResponse`
- **Returns (raw)**: `ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]`
- **Error**: `DeleteDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDatasetResponse` | `amazon_glue_databrew/models/delete_dataset_response.py` |
| `DeleteDatasetErrorBody` | `amazon_glue_databrew/errors/delete_dataset_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.datasets.describe_dataset

- **Route**: `GET /datasets/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def describe_dataset(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DescribeDatasetResponse`
- **Returns (raw)**: `ApiResult[DescribeDatasetResponse, DescribeDatasetErrorBody]`
- **Error**: `DescribeDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDatasetResponse` | `amazon_glue_databrew/models/describe_dataset_response.py` |
| `DescribeDatasetErrorBody` | `amazon_glue_databrew/errors/describe_dataset_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.datasets.list_datasets

- **Route**: `GET /datasets`
- **Auth**: `sigv4`
- **Signature**: `def list_datasets(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDatasetsResponse`
- **Returns (raw)**: `ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]`
- **Error**: `ListDatasetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDatasetsResponse` | `amazon_glue_databrew/models/list_datasets_response.py` |
| `ListDatasetsErrorBody` | `amazon_glue_databrew/errors/list_datasets_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |

### client.datasets.update_dataset

- **Route**: `PUT /datasets/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def update_dataset(name: str, *, body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdateDatasetResponse`
- **Returns (raw)**: `ApiResult[UpdateDatasetResponse, UpdateDatasetErrorBody]`
- **Error**: `UpdateDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasetsRequestUpdateDataset` | `amazon_glue_databrew/models/datasets_request_update_dataset.py` |
| `DatasetsRequestUpdateDatasetDict` | `amazon_glue_databrew/models/datasets_request_update_dataset.py` |
| `UpdateDatasetResponse` | `amazon_glue_databrew/models/update_dataset_response.py` |
| `UpdateDatasetErrorBody` | `amazon_glue_databrew/errors/update_dataset_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_glue_databrew/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

