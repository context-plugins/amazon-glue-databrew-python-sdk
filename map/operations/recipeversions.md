<!-- Generated file — do not edit; regenerated with the SDK. -->

# Recipeversions — operations

Accessor: `client.recipeversions` · Source: `amazon_glue_databrew/apis/recipeversions.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recipeversions.delete_recipe_version2

- **Route**: `DELETE /recipes/{Name}/recipeVersion/{RecipeVersion}`
- **Auth**: `sigv4`
- **Signature**: `def delete_recipe_version2(name: str, recipe_version: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `recipe_version`
- **Params**: `name` — path `Name` · `recipe_version` — path `RecipeVersion`
- **Returns (parsed)**: `DeleteRecipeVersionResponse`
- **Returns (raw)**: `ApiResult[DeleteRecipeVersionResponse, DeleteRecipeVersion2ErrorBody]`
- **Error**: `DeleteRecipeVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRecipeVersionResponse` | `amazon_glue_databrew/models/delete_recipe_version_response.py` |
| `DeleteRecipeVersion2ErrorBody` | `amazon_glue_databrew/errors/delete_recipe_version2_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.recipeversions.list_recipe_versions

- **Route**: `GET /recipeVersions`
- **Auth**: `sigv4`
- **Signature**: `def list_recipe_versions(name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListRecipeVersionsResponse`
- **Returns (raw)**: `ApiResult[ListRecipeVersionsResponse, ListRecipeVersionsErrorBody]`
- **Error**: `ListRecipeVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRecipeVersionsResponse` | `amazon_glue_databrew/models/list_recipe_versions_response.py` |
| `ListRecipeVersionsErrorBody` | `amazon_glue_databrew/errors/list_recipe_versions_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |

