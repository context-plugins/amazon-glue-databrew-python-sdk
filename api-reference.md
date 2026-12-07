# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonGlueDatabrewClient](amazon_glue_databrew/client.py)

## Datasets

> Source: [Datasets](amazon_glue_databrew/apis/datasets.py)

<details>
<summary><code>def create_dataset(*, body: DatasetsRequest | DatasetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDatasetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new DataBrew dataset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.datasets.create_dataset()
    # TODO: Handle 'response' of type CreateDatasetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDatasetErrorBody
```

**Async**

```python
try:
    response = await async_client.datasets.create_dataset()
    # TODO: Handle 'response' of type CreateDatasetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DatasetsRequest](amazon_glue_databrew/models/datasets_request.py) \| [DatasetsRequestDict](amazon_glue_databrew/models/datasets_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateDatasetResponse](amazon_glue_databrew/models/create_dataset_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[CreateDatasetErrorBody](amazon_glue_databrew/errors/create_dataset_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_glue_databrew/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_dataset(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteDatasetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a dataset from DataBrew.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.datasets.delete_dataset("some example string")
    # TODO: Handle 'response' of type DeleteDatasetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDatasetErrorBody
```

**Async**

```python
try:
    response = await async_client.datasets.delete_dataset("some example string")
    # TODO: Handle 'response' of type DeleteDatasetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the dataset to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteDatasetResponse](amazon_glue_databrew/models/delete_dataset_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DeleteDatasetErrorBody](amazon_glue_databrew/errors/delete_dataset_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_dataset(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeDatasetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the definition of a specific DataBrew dataset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.datasets.describe_dataset("some example string")
    # TODO: Handle 'response' of type DescribeDatasetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDatasetErrorBody
```

**Async**

```python
try:
    response = await async_client.datasets.describe_dataset("some example string")
    # TODO: Handle 'response' of type DescribeDatasetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the dataset to be described. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeDatasetResponse](amazon_glue_databrew/models/describe_dataset_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DescribeDatasetErrorBody](amazon_glue_databrew/errors/describe_dataset_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_datasets(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDatasetsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the DataBrew datasets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.datasets.list_datasets()
    # TODO: Handle 'response' of type ListDatasetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDatasetsErrorBody
```

**Async**

```python
try:
    response = await async_client.datasets.list_datasets()
    # TODO: Handle 'response' of type ListDatasetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDatasetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token returned by a previous call to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListDatasetsResponse](amazon_glue_databrew/models/list_datasets_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[ListDatasetsErrorBody](amazon_glue_databrew/errors/list_datasets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_dataset(name: str, *, body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateDatasetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the definition of an existing DataBrew dataset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.datasets.update_dataset("some example string")
    # TODO: Handle 'response' of type UpdateDatasetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDatasetErrorBody
```

**Async**

```python
try:
    response = await async_client.datasets.update_dataset("some example string")
    # TODO: Handle 'response' of type UpdateDatasetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the dataset to be updated. |
| <code>body</code> | <code>[DatasetsRequestUpdateDataset](amazon_glue_databrew/models/datasets_request_update_dataset.py) \| [DatasetsRequestUpdateDatasetDict](amazon_glue_databrew/models/datasets_request_update_dataset.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateDatasetResponse](amazon_glue_databrew/models/update_dataset_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[UpdateDatasetErrorBody](amazon_glue_databrew/errors/update_dataset_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_glue_databrew/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobs

> Source: [Jobs](amazon_glue_databrew/apis/jobs.py)

<details>
<summary><code>def delete_job(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified DataBrew job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.delete_job("some example string")
    # TODO: Handle 'response' of type DeleteJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.delete_job("some example string")
    # TODO: Handle 'response' of type DeleteJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the job to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteJobResponse](amazon_glue_databrew/models/delete_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DeleteJobErrorBody](amazon_glue_databrew/errors/delete_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_job(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the definition of a specific DataBrew job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.describe_job("some example string")
    # TODO: Handle 'response' of type DescribeJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.describe_job("some example string")
    # TODO: Handle 'response' of type DescribeJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the job to be described. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeJobResponse](amazon_glue_databrew/models/describe_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DescribeJobErrorBody](amazon_glue_databrew/errors/describe_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_job_run(name: str, run_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents one run of a DataBrew job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.describe_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobRunErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.describe_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the job being processed during this run. |
| <code>run_id</code> | <code>str</code> | The unique identifier of the job run. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeJobRunResponse](amazon_glue_databrew/models/describe_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DescribeJobRunErrorBody](amazon_glue_databrew/errors/describe_job_run_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_runs(name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListJobRunsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the previous runs of a particular DataBrew job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.list_job_runs("some example string")
    # TODO: Handle 'response' of type ListJobRunsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobRunsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.list_job_runs("some example string")
    # TODO: Handle 'response' of type ListJobRunsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the job. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token returned by a previous call to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListJobRunsResponse](amazon_glue_databrew/models/list_job_runs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[ListJobRunsErrorBody](amazon_glue_databrew/errors/list_job_runs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_jobs(*, dataset_name: str | None = None, max_results: int | None = None, next_token: str | None = None, project_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListJobsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the DataBrew jobs that are defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.list_jobs()
    # TODO: Handle 'response' of type ListJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.list_jobs()
    # TODO: Handle 'response' of type ListJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dataset_name</code> | <code>str \| None</code> | The name of a dataset. Using this parameter indicates to return only those jobs that act on the specified dataset.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token generated by DataBrew that specifies where to continue pagination if a previous request was truncated. To get the next set of pages, pass in the NextToken value from the response object of the previous page call.<br>**Default**: <code>None</code> |
| <code>project_name</code> | <code>str \| None</code> | The name of a project. Using this parameter indicates to return only those jobs that are associated with the specified project.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListJobsResponse](amazon_glue_databrew/models/list_jobs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[ListJobsErrorBody](amazon_glue_databrew/errors/list_jobs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_job_run(name: str, *, request_options: RequestOptionsOrDict | None = None) -> StartJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs a DataBrew job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.start_job_run("some example string")
    # TODO: Handle 'response' of type StartJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartJobRunErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.start_job_run("some example string")
    # TODO: Handle 'response' of type StartJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartJobRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the job to be run. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartJobRunResponse](amazon_glue_databrew/models/start_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[StartJobRunErrorBody](amazon_glue_databrew/errors/start_job_run_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_job_run(name: str, run_id: str, *, request_options: RequestOptionsOrDict | None = None) -> StopJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a particular run of a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.stop_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type StopJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopJobRunErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.stop_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type StopJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopJobRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the job to be stopped. |
| <code>run_id</code> | <code>str</code> | The ID of the job run to be stopped. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StopJobRunResponse](amazon_glue_databrew/models/stop_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[StopJobRunErrorBody](amazon_glue_databrew/errors/stop_job_run_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProfileJobs

> Source: [ProfileJobs](amazon_glue_databrew/apis/profile_jobs.py)

<details>
<summary><code>def create_profile_job(*, body: ProfileJobsRequest | ProfileJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateProfileJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new job to analyze a dataset and create its data profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.profile_jobs.create_profile_job()
    # TODO: Handle 'response' of type CreateProfileJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProfileJobErrorBody
```

**Async**

```python
try:
    response = await async_client.profile_jobs.create_profile_job()
    # TODO: Handle 'response' of type CreateProfileJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProfileJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ProfileJobsRequest](amazon_glue_databrew/models/profile_jobs_request.py) \| [ProfileJobsRequestDict](amazon_glue_databrew/models/profile_jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateProfileJobResponse](amazon_glue_databrew/models/create_profile_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[CreateProfileJobErrorBody](amazon_glue_databrew/errors/create_profile_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_glue_databrew/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_profile_job(name: str, *, body: ProfileJobsRequestUpdateProfileJob | ProfileJobsRequestUpdateProfileJobDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateProfileJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the definition of an existing profile job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.profile_jobs.update_profile_job("some example string")
    # TODO: Handle 'response' of type UpdateProfileJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProfileJobErrorBody
```

**Async**

```python
try:
    response = await async_client.profile_jobs.update_profile_job("some example string")
    # TODO: Handle 'response' of type UpdateProfileJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProfileJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the job to be updated. |
| <code>body</code> | <code>[ProfileJobsRequestUpdateProfileJob](amazon_glue_databrew/models/profile_jobs_request_update_profile_job.py) \| [ProfileJobsRequestUpdateProfileJobDict](amazon_glue_databrew/models/profile_jobs_request_update_profile_job.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateProfileJobResponse](amazon_glue_databrew/models/update_profile_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[UpdateProfileJobErrorBody](amazon_glue_databrew/errors/update_profile_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_glue_databrew/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Projects

> Source: [Projects](amazon_glue_databrew/apis/projects.py)

<details>
<summary><code>def create_project(*, body: ProjectsRequest | ProjectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateProjectResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new DataBrew project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.create_project()
    # TODO: Handle 'response' of type CreateProjectResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProjectErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.create_project()
    # TODO: Handle 'response' of type CreateProjectResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ProjectsRequest](amazon_glue_databrew/models/projects_request.py) \| [ProjectsRequestDict](amazon_glue_databrew/models/projects_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateProjectResponse](amazon_glue_databrew/models/create_project_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[CreateProjectErrorBody](amazon_glue_databrew/errors/create_project_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_glue_databrew/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_project(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteProjectResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing DataBrew project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.delete_project("some example string")
    # TODO: Handle 'response' of type DeleteProjectResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteProjectErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.delete_project("some example string")
    # TODO: Handle 'response' of type DeleteProjectResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the project to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteProjectResponse](amazon_glue_databrew/models/delete_project_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DeleteProjectErrorBody](amazon_glue_databrew/errors/delete_project_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_project(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeProjectResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the definition of a specific DataBrew project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.describe_project("some example string")
    # TODO: Handle 'response' of type DescribeProjectResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeProjectErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.describe_project("some example string")
    # TODO: Handle 'response' of type DescribeProjectResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the project to be described. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeProjectResponse](amazon_glue_databrew/models/describe_project_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DescribeProjectErrorBody](amazon_glue_databrew/errors/describe_project_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_projects(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListProjectsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the DataBrew projects that are defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.list_projects()
    # TODO: Handle 'response' of type ListProjectsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProjectsErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.list_projects()
    # TODO: Handle 'response' of type ListProjectsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token returned by a previous call to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListProjectsResponse](amazon_glue_databrew/models/list_projects_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[ListProjectsErrorBody](amazon_glue_databrew/errors/list_projects_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_project_session_action(name: str, *, body: ProjectsSendProjectSessionActionRequest | ProjectsSendProjectSessionActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SendProjectSessionActionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs a recipe step within an interactive DataBrew session that's currently open.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.send_project_session_action("some example string")
    # TODO: Handle 'response' of type SendProjectSessionActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendProjectSessionActionErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.send_project_session_action("some example string")
    # TODO: Handle 'response' of type SendProjectSessionActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendProjectSessionActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the project to apply the action to. |
| <code>body</code> | <code>[ProjectsSendProjectSessionActionRequest](amazon_glue_databrew/models/projects_send_project_session_action_request.py) \| [ProjectsSendProjectSessionActionRequestDict](amazon_glue_databrew/models/projects_send_project_session_action_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SendProjectSessionActionResponse](amazon_glue_databrew/models/send_project_session_action_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[SendProjectSessionActionErrorBody](amazon_glue_databrew/errors/send_project_session_action_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_project_session(name: str, *, body: ProjectsStartProjectSessionRequest | ProjectsStartProjectSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartProjectSessionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an interactive session, enabling you to manipulate data in a DataBrew project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.start_project_session("some example string")
    # TODO: Handle 'response' of type StartProjectSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartProjectSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.start_project_session("some example string")
    # TODO: Handle 'response' of type StartProjectSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartProjectSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the project to act upon. |
| <code>body</code> | <code>[ProjectsStartProjectSessionRequest](amazon_glue_databrew/models/projects_start_project_session_request.py) \| [ProjectsStartProjectSessionRequestDict](amazon_glue_databrew/models/projects_start_project_session_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartProjectSessionResponse](amazon_glue_databrew/models/start_project_session_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[StartProjectSessionErrorBody](amazon_glue_databrew/errors/start_project_session_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_project(name: str, *, body: ProjectsRequestUpdateProject | ProjectsRequestUpdateProjectDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateProjectResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the definition of an existing DataBrew project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.update_project("some example string")
    # TODO: Handle 'response' of type UpdateProjectResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProjectErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.update_project("some example string")
    # TODO: Handle 'response' of type UpdateProjectResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the project to be updated. |
| <code>body</code> | <code>[ProjectsRequestUpdateProject](amazon_glue_databrew/models/projects_request_update_project.py) \| [ProjectsRequestUpdateProjectDict](amazon_glue_databrew/models/projects_request_update_project.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateProjectResponse](amazon_glue_databrew/models/update_project_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[UpdateProjectErrorBody](amazon_glue_databrew/errors/update_project_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RecipeJobs

> Source: [RecipeJobs](amazon_glue_databrew/apis/recipe_jobs.py)

<details>
<summary><code>def create_recipe_job(*, body: RecipeJobsRequest | RecipeJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateRecipeJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new job to transform input data, using steps defined in an existing Glue DataBrew recipe

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipe_jobs.create_recipe_job()
    # TODO: Handle 'response' of type CreateRecipeJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRecipeJobErrorBody
```

**Async**

```python
try:
    response = await async_client.recipe_jobs.create_recipe_job()
    # TODO: Handle 'response' of type CreateRecipeJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRecipeJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RecipeJobsRequest](amazon_glue_databrew/models/recipe_jobs_request.py) \| [RecipeJobsRequestDict](amazon_glue_databrew/models/recipe_jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateRecipeJobResponse](amazon_glue_databrew/models/create_recipe_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[CreateRecipeJobErrorBody](amazon_glue_databrew/errors/create_recipe_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_glue_databrew/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_recipe_job(name: str, *, body: RecipeJobsRequestUpdateRecipeJob | RecipeJobsRequestUpdateRecipeJobDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateRecipeJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the definition of an existing DataBrew recipe job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipe_jobs.update_recipe_job("some example string")
    # TODO: Handle 'response' of type UpdateRecipeJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRecipeJobErrorBody
```

**Async**

```python
try:
    response = await async_client.recipe_jobs.update_recipe_job("some example string")
    # TODO: Handle 'response' of type UpdateRecipeJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRecipeJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the job to update. |
| <code>body</code> | <code>[RecipeJobsRequestUpdateRecipeJob](amazon_glue_databrew/models/recipe_jobs_request_update_recipe_job.py) \| [RecipeJobsRequestUpdateRecipeJobDict](amazon_glue_databrew/models/recipe_jobs_request_update_recipe_job.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateRecipeJobResponse](amazon_glue_databrew/models/update_recipe_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[UpdateRecipeJobErrorBody](amazon_glue_databrew/errors/update_recipe_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_glue_databrew/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Recipes

> Source: [Recipes](amazon_glue_databrew/apis/recipes.py)

<details>
<summary><code>def batch_delete_recipe_version(name: str, *, body: RecipesBatchDeleteRecipeVersionRequest | RecipesBatchDeleteRecipeVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchDeleteRecipeVersionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or more versions of a recipe at a time. The entire request will be rejected if: The recipe does not exist. There is an invalid version identifier in the list of versions. The version list is empty. The version list size exceeds 50. The version list contains duplicate entries. The request will complete successfully, but with partial failures, if: A version does not exist. A version is being used by a job. You specify LATEST_WORKING, but it's being used by a project. The version fails to be deleted. The LATEST_WORKING version will only be deleted if the recipe has no other versions. If you try to delete LATEST_WORKING while other versions exist (or if they can't be deleted), then LATEST_WORKING will be listed as partial failure in the response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipes.batch_delete_recipe_version("some example string")
    # TODO: Handle 'response' of type BatchDeleteRecipeVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDeleteRecipeVersionErrorBody
```

**Async**

```python
try:
    response = await async_client.recipes.batch_delete_recipe_version("some example string")
    # TODO: Handle 'response' of type BatchDeleteRecipeVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDeleteRecipeVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the recipe whose versions are to be deleted. |
| <code>body</code> | <code>[RecipesBatchDeleteRecipeVersionRequest](amazon_glue_databrew/models/recipes_batch_delete_recipe_version_request.py) \| [RecipesBatchDeleteRecipeVersionRequestDict](amazon_glue_databrew/models/recipes_batch_delete_recipe_version_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchDeleteRecipeVersionResponse](amazon_glue_databrew/models/batch_delete_recipe_version_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[BatchDeleteRecipeVersionErrorBody](amazon_glue_databrew/errors/batch_delete_recipe_version_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_recipe(*, body: RecipesRequest | RecipesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new DataBrew recipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipes.create_recipe()
    # TODO: Handle 'response' of type CreateRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.recipes.create_recipe()
    # TODO: Handle 'response' of type CreateRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RecipesRequest](amazon_glue_databrew/models/recipes_request.py) \| [RecipesRequestDict](amazon_glue_databrew/models/recipes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateRecipeResponse](amazon_glue_databrew/models/create_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[CreateRecipeErrorBody](amazon_glue_databrew/errors/create_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_recipe_version(name: str, recipe_version: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteRecipeVersionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a single version of a DataBrew recipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipes.delete_recipe_version("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRecipeVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRecipeVersionErrorBody
```

**Async**

```python
try:
    response = await async_client.recipes.delete_recipe_version("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRecipeVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRecipeVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the recipe. |
| <code>recipe_version</code> | <code>str</code> | The version of the recipe to be deleted. You can specify a numeric versions (X.Y) or LATEST_WORKING. LATEST_PUBLISHED is not supported. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteRecipeVersionResponse](amazon_glue_databrew/models/delete_recipe_version_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DeleteRecipeVersionErrorBody](amazon_glue_databrew/errors/delete_recipe_version_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_recipe(name: str, *, recipe_version: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the definition of a specific DataBrew recipe corresponding to a particular version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipes.describe_recipe("some example string")
    # TODO: Handle 'response' of type DescribeRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.recipes.describe_recipe("some example string")
    # TODO: Handle 'response' of type DescribeRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the recipe to be described. |
| <code>recipe_version</code> | <code>str \| None</code> | The recipe version identifier. If this parameter isn't specified, then the latest published version is returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeRecipeResponse](amazon_glue_databrew/models/describe_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DescribeRecipeErrorBody](amazon_glue_databrew/errors/describe_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_recipes(*, max_results: int | None = None, next_token: str | None = None, recipe_version: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRecipesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the DataBrew recipes that are defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipes.list_recipes()
    # TODO: Handle 'response' of type ListRecipesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRecipesErrorBody
```

**Async**

```python
try:
    response = await async_client.recipes.list_recipes()
    # TODO: Handle 'response' of type ListRecipesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRecipesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token returned by a previous call to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>recipe_version</code> | <code>str \| None</code> | Return only those recipes with a version identifier of LATEST_WORKING or LATEST_PUBLISHED. If RecipeVersion is omitted, ListRecipes returns all of the LATEST_PUBLISHED recipe versions. Valid values: LATEST_WORKING \| LATEST_PUBLISHED<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListRecipesResponse](amazon_glue_databrew/models/list_recipes_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[ListRecipesErrorBody](amazon_glue_databrew/errors/list_recipes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def publish_recipe(name: str, *, body: RecipesPublishRecipeRequest | RecipesPublishRecipeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PublishRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Publishes a new version of a DataBrew recipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipes.publish_recipe("some example string")
    # TODO: Handle 'response' of type PublishRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PublishRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.recipes.publish_recipe("some example string")
    # TODO: Handle 'response' of type PublishRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PublishRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the recipe to be published. |
| <code>body</code> | <code>[RecipesPublishRecipeRequest](amazon_glue_databrew/models/recipes_publish_recipe_request.py) \| [RecipesPublishRecipeRequestDict](amazon_glue_databrew/models/recipes_publish_recipe_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PublishRecipeResponse](amazon_glue_databrew/models/publish_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[PublishRecipeErrorBody](amazon_glue_databrew/errors/publish_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_recipe(name: str, *, body: RecipesRequestUpdateRecipe | RecipesRequestUpdateRecipeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the definition of the LATEST_WORKING version of a DataBrew recipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipes.update_recipe("some example string")
    # TODO: Handle 'response' of type UpdateRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.recipes.update_recipe("some example string")
    # TODO: Handle 'response' of type UpdateRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the recipe to be updated. |
| <code>body</code> | <code>[RecipesRequestUpdateRecipe](amazon_glue_databrew/models/recipes_request_update_recipe.py) \| [RecipesRequestUpdateRecipeDict](amazon_glue_databrew/models/recipes_request_update_recipe.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateRecipeResponse](amazon_glue_databrew/models/update_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[UpdateRecipeErrorBody](amazon_glue_databrew/errors/update_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Recipeversions

> Source: [Recipeversions](amazon_glue_databrew/apis/recipeversions.py)

<details>
<summary><code>def delete_recipe_version2(name: str, recipe_version: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteRecipeVersionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a single version of a DataBrew recipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipeversions.delete_recipe_version2("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRecipeVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRecipeVersion2ErrorBody
```

**Async**

```python
try:
    response = await async_client.recipeversions.delete_recipe_version2("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteRecipeVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRecipeVersion2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the recipe. |
| <code>recipe_version</code> | <code>str</code> | The version of the recipe to be deleted. You can specify a numeric versions (X.Y) or LATEST_WORKING. LATEST_PUBLISHED is not supported. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteRecipeVersionResponse](amazon_glue_databrew/models/delete_recipe_version_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DeleteRecipeVersion2ErrorBody](amazon_glue_databrew/errors/delete_recipe_version2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_recipe_versions(name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRecipeVersionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of a particular DataBrew recipe, except for LATEST_WORKING.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipeversions.list_recipe_versions("some example string")
    # TODO: Handle 'response' of type ListRecipeVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRecipeVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.recipeversions.list_recipe_versions("some example string")
    # TODO: Handle 'response' of type ListRecipeVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRecipeVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the recipe for which to return version information. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token returned by a previous call to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListRecipeVersionsResponse](amazon_glue_databrew/models/list_recipe_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[ListRecipeVersionsErrorBody](amazon_glue_databrew/errors/list_recipe_versions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Rulesets

> Source: [Rulesets](amazon_glue_databrew/apis/rulesets.py)

<details>
<summary><code>def create_ruleset(*, body: RulesetsRequest | RulesetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateRulesetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new ruleset that can be used in a profile job to validate the data quality of a dataset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.rulesets.create_ruleset()
    # TODO: Handle 'response' of type CreateRulesetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRulesetErrorBody
```

**Async**

```python
try:
    response = await async_client.rulesets.create_ruleset()
    # TODO: Handle 'response' of type CreateRulesetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRulesetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RulesetsRequest](amazon_glue_databrew/models/rulesets_request.py) \| [RulesetsRequestDict](amazon_glue_databrew/models/rulesets_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateRulesetResponse](amazon_glue_databrew/models/create_ruleset_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[CreateRulesetErrorBody](amazon_glue_databrew/errors/create_ruleset_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_ruleset(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteRulesetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a ruleset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.rulesets.delete_ruleset("some example string")
    # TODO: Handle 'response' of type DeleteRulesetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRulesetErrorBody
```

**Async**

```python
try:
    response = await async_client.rulesets.delete_ruleset("some example string")
    # TODO: Handle 'response' of type DeleteRulesetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRulesetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the ruleset to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteRulesetResponse](amazon_glue_databrew/models/delete_ruleset_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DeleteRulesetErrorBody](amazon_glue_databrew/errors/delete_ruleset_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_ruleset(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeRulesetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed information about the ruleset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.rulesets.describe_ruleset("some example string")
    # TODO: Handle 'response' of type DescribeRulesetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRulesetErrorBody
```

**Async**

```python
try:
    response = await async_client.rulesets.describe_ruleset("some example string")
    # TODO: Handle 'response' of type DescribeRulesetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRulesetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the ruleset to be described. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeRulesetResponse](amazon_glue_databrew/models/describe_ruleset_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DescribeRulesetErrorBody](amazon_glue_databrew/errors/describe_ruleset_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rulesets(*, target_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRulesetsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all rulesets available in the current account or rulesets associated with a specific resource (dataset).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.rulesets.list_rulesets()
    # TODO: Handle 'response' of type ListRulesetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRulesetsErrorBody
```

**Async**

```python
try:
    response = await async_client.rulesets.list_rulesets()
    # TODO: Handle 'response' of type ListRulesetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRulesetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>target_arn</code> | <code>str \| None</code> | The Amazon Resource Name (ARN) of a resource (dataset). Using this parameter indicates to return only those rulesets that are associated with the specified resource.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token generated by DataBrew that specifies where to continue pagination if a previous request was truncated. To get the next set of pages, pass in the NextToken value from the response object of the previous page call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListRulesetsResponse](amazon_glue_databrew/models/list_rulesets_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[ListRulesetsErrorBody](amazon_glue_databrew/errors/list_rulesets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ruleset(name: str, *, body: RulesetsRequestUpdateRuleset | RulesetsRequestUpdateRulesetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateRulesetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates specified ruleset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.rulesets.update_ruleset("some example string")
    # TODO: Handle 'response' of type UpdateRulesetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRulesetErrorBody
```

**Async**

```python
try:
    response = await async_client.rulesets.update_ruleset("some example string")
    # TODO: Handle 'response' of type UpdateRulesetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRulesetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the ruleset to be updated. |
| <code>body</code> | <code>[RulesetsRequestUpdateRuleset](amazon_glue_databrew/models/rulesets_request_update_ruleset.py) \| [RulesetsRequestUpdateRulesetDict](amazon_glue_databrew/models/rulesets_request_update_ruleset.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateRulesetResponse](amazon_glue_databrew/models/update_ruleset_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[UpdateRulesetErrorBody](amazon_glue_databrew/errors/update_ruleset_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Schedules

> Source: [Schedules](amazon_glue_databrew/apis/schedules.py)

<details>
<summary><code>def create_schedule(*, body: SchedulesRequest | SchedulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateScheduleResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new schedule for one or more DataBrew jobs. Jobs can be run at a specific date and time, or at regular intervals.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.create_schedule()
    # TODO: Handle 'response' of type CreateScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateScheduleErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.create_schedule()
    # TODO: Handle 'response' of type CreateScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateScheduleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SchedulesRequest](amazon_glue_databrew/models/schedules_request.py) \| [SchedulesRequestDict](amazon_glue_databrew/models/schedules_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateScheduleResponse](amazon_glue_databrew/models/create_schedule_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[CreateScheduleErrorBody](amazon_glue_databrew/errors/create_schedule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_glue_databrew/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_schedule(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteScheduleResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified DataBrew schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.delete_schedule("some example string")
    # TODO: Handle 'response' of type DeleteScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteScheduleErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.delete_schedule("some example string")
    # TODO: Handle 'response' of type DeleteScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteScheduleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteScheduleResponse](amazon_glue_databrew/models/delete_schedule_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DeleteScheduleErrorBody](amazon_glue_databrew/errors/delete_schedule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_schedule(name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeScheduleResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the definition of a specific DataBrew schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.describe_schedule("some example string")
    # TODO: Handle 'response' of type DescribeScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeScheduleErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.describe_schedule("some example string")
    # TODO: Handle 'response' of type DescribeScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeScheduleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule to be described. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeScheduleResponse](amazon_glue_databrew/models/describe_schedule_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[DescribeScheduleErrorBody](amazon_glue_databrew/errors/describe_schedule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_schedules(*, job_name: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSchedulesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the DataBrew schedules that are defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.list_schedules()
    # TODO: Handle 'response' of type ListSchedulesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSchedulesErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.list_schedules()
    # TODO: Handle 'response' of type ListSchedulesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSchedulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_name</code> | <code>str \| None</code> | The name of the job that these schedules apply to.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token returned by a previous call to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSchedulesResponse](amazon_glue_databrew/models/list_schedules_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[ListSchedulesErrorBody](amazon_glue_databrew/errors/list_schedules_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_schedule(name: str, *, body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateScheduleResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the definition of an existing DataBrew schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.update_schedule("some example string")
    # TODO: Handle 'response' of type UpdateScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateScheduleErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.update_schedule("some example string")
    # TODO: Handle 'response' of type UpdateScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateScheduleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule to update. |
| <code>body</code> | <code>[SchedulesRequestUpdateSchedule](amazon_glue_databrew/models/schedules_request_update_schedule.py) \| [SchedulesRequestUpdateScheduleDict](amazon_glue_databrew/models/schedules_request_update_schedule.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateScheduleResponse](amazon_glue_databrew/models/update_schedule_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[UpdateScheduleErrorBody](amazon_glue_databrew/errors/update_schedule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_glue_databrew/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_glue_databrew/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the tags for a DataBrew resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) string that uniquely identifies the DataBrew resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_glue_databrew/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_glue_databrew/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_glue_databrew/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds metadata tags to a DataBrew resource, such as a dataset, project, recipe, job, or schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The DataBrew resource to which tags should be added. The value for this parameter is an Amazon Resource Name (ARN). For DataBrew, you can tag a dataset, a job, a project, or a recipe. |
| <code>body</code> | <code>[TagsRequest](amazon_glue_databrew/models/tags_request.py) \| [TagsRequestDict](amazon_glue_databrew/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_glue_databrew/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_glue_databrew/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes metadata tags from a DataBrew resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | A DataBrew resource from which you want to remove a tag or tags. The value for this parameter is an Amazon Resource Name (ARN). |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys (names) of one or more tags to be removed. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_glue_databrew/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_glue_databrew/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_glue_databrew/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_glue_databrew/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_glue_databrew/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_glue_databrew/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_glue_databrew/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

