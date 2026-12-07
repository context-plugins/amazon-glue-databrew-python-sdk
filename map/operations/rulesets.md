<!-- Generated file — do not edit; regenerated with the SDK. -->

# Rulesets — operations

Accessor: `client.rulesets` · Source: `amazon_glue_databrew/apis/rulesets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rulesets.create_ruleset

- **Route**: `POST /rulesets`
- **Auth**: `sigv4`
- **Signature**: `def create_ruleset(*, body: RulesetsRequest | RulesetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRulesetResponse`
- **Returns (raw)**: `ApiResult[CreateRulesetResponse, CreateRulesetErrorBody]`
- **Error**: `CreateRulesetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RulesetsRequest` | `amazon_glue_databrew/models/rulesets_request.py` |
| `RulesetsRequestDict` | `amazon_glue_databrew/models/rulesets_request.py` |
| `CreateRulesetResponse` | `amazon_glue_databrew/models/create_ruleset_response.py` |
| `CreateRulesetErrorBody` | `amazon_glue_databrew/errors/create_ruleset_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.rulesets.delete_ruleset

- **Route**: `DELETE /rulesets/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_ruleset(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DeleteRulesetResponse`
- **Returns (raw)**: `ApiResult[DeleteRulesetResponse, DeleteRulesetErrorBody]`
- **Error**: `DeleteRulesetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRulesetResponse` | `amazon_glue_databrew/models/delete_ruleset_response.py` |
| `DeleteRulesetErrorBody` | `amazon_glue_databrew/errors/delete_ruleset_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.rulesets.describe_ruleset

- **Route**: `GET /rulesets/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def describe_ruleset(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DescribeRulesetResponse`
- **Returns (raw)**: `ApiResult[DescribeRulesetResponse, DescribeRulesetErrorBody]`
- **Error**: `DescribeRulesetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeRulesetResponse` | `amazon_glue_databrew/models/describe_ruleset_response.py` |
| `DescribeRulesetErrorBody` | `amazon_glue_databrew/errors/describe_ruleset_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.rulesets.list_rulesets

- **Route**: `GET /rulesets`
- **Auth**: `sigv4`
- **Signature**: `def list_rulesets(*, target_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `target_arn` — query `targetArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListRulesetsResponse`
- **Returns (raw)**: `ApiResult[ListRulesetsResponse, ListRulesetsErrorBody]`
- **Error**: `ListRulesetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRulesetsResponse` | `amazon_glue_databrew/models/list_rulesets_response.py` |
| `ListRulesetsErrorBody` | `amazon_glue_databrew/errors/list_rulesets_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.rulesets.update_ruleset

- **Route**: `PUT /rulesets/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def update_ruleset(name: str, *, body: RulesetsRequestUpdateRuleset | RulesetsRequestUpdateRulesetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdateRulesetResponse`
- **Returns (raw)**: `ApiResult[UpdateRulesetResponse, UpdateRulesetErrorBody]`
- **Error**: `UpdateRulesetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RulesetsRequestUpdateRuleset` | `amazon_glue_databrew/models/rulesets_request_update_ruleset.py` |
| `RulesetsRequestUpdateRulesetDict` | `amazon_glue_databrew/models/rulesets_request_update_ruleset.py` |
| `UpdateRulesetResponse` | `amazon_glue_databrew/models/update_ruleset_response.py` |
| `UpdateRulesetErrorBody` | `amazon_glue_databrew/errors/update_ruleset_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

