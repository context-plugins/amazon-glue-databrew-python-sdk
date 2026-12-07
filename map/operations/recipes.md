<!-- Generated file — do not edit; regenerated with the SDK. -->

# Recipes — operations

Accessor: `client.recipes` · Source: `amazon_glue_databrew/apis/recipes.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recipes.batch_delete_recipe_version

- **Route**: `POST /recipes/{Name}/batchDeleteRecipeVersion`
- **Auth**: `sigv4`
- **Signature**: `def batch_delete_recipe_version(name: str, *, body: RecipesBatchDeleteRecipeVersionRequest | RecipesBatchDeleteRecipeVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `BatchDeleteRecipeVersionResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteRecipeVersionResponse, BatchDeleteRecipeVersionErrorBody]`
- **Error**: `BatchDeleteRecipeVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecipesBatchDeleteRecipeVersionRequest` | `amazon_glue_databrew/models/recipes_batch_delete_recipe_version_request.py` |
| `RecipesBatchDeleteRecipeVersionRequestDict` | `amazon_glue_databrew/models/recipes_batch_delete_recipe_version_request.py` |
| `BatchDeleteRecipeVersionResponse` | `amazon_glue_databrew/models/batch_delete_recipe_version_response.py` |
| `BatchDeleteRecipeVersionErrorBody` | `amazon_glue_databrew/errors/batch_delete_recipe_version_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.recipes.create_recipe

- **Route**: `POST /recipes`
- **Auth**: `sigv4`
- **Signature**: `def create_recipe(*, body: RecipesRequest | RecipesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRecipeResponse`
- **Returns (raw)**: `ApiResult[CreateRecipeResponse, CreateRecipeErrorBody]`
- **Error**: `CreateRecipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecipesRequest` | `amazon_glue_databrew/models/recipes_request.py` |
| `RecipesRequestDict` | `amazon_glue_databrew/models/recipes_request.py` |
| `CreateRecipeResponse` | `amazon_glue_databrew/models/create_recipe_response.py` |
| `CreateRecipeErrorBody` | `amazon_glue_databrew/errors/create_recipe_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.recipes.delete_recipe_version

- **Route**: `DELETE /recipes/{Name}/recipeVersion/{RecipeVersion}`
- **Auth**: `sigv4`
- **Signature**: `def delete_recipe_version(name: str, recipe_version: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `recipe_version`
- **Params**: `name` — path `Name` · `recipe_version` — path `RecipeVersion`
- **Returns (parsed)**: `DeleteRecipeVersionResponse`
- **Returns (raw)**: `ApiResult[DeleteRecipeVersionResponse, DeleteRecipeVersionErrorBody]`
- **Error**: `DeleteRecipeVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRecipeVersionResponse` | `amazon_glue_databrew/models/delete_recipe_version_response.py` |
| `DeleteRecipeVersionErrorBody` | `amazon_glue_databrew/errors/delete_recipe_version_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_glue_databrew/models/conflict_exception.py` |

### client.recipes.describe_recipe

- **Route**: `GET /recipes/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def describe_recipe(name: str, *, recipe_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `recipe_version` — query `recipeVersion`
- **Returns (parsed)**: `DescribeRecipeResponse`
- **Returns (raw)**: `ApiResult[DescribeRecipeResponse, DescribeRecipeErrorBody]`
- **Error**: `DescribeRecipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeRecipeResponse` | `amazon_glue_databrew/models/describe_recipe_response.py` |
| `DescribeRecipeErrorBody` | `amazon_glue_databrew/errors/describe_recipe_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.recipes.list_recipes

- **Route**: `GET /recipes`
- **Auth**: `sigv4`
- **Signature**: `def list_recipes(*, max_results: int | None = None, next_token: str | None = None, recipe_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `recipe_version` — query `recipeVersion`
- **Returns (parsed)**: `ListRecipesResponse`
- **Returns (raw)**: `ApiResult[ListRecipesResponse, ListRecipesErrorBody]`
- **Error**: `ListRecipesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRecipesResponse` | `amazon_glue_databrew/models/list_recipes_response.py` |
| `ListRecipesErrorBody` | `amazon_glue_databrew/errors/list_recipes_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |

### client.recipes.publish_recipe

- **Route**: `POST /recipes/{Name}/publishRecipe`
- **Auth**: `sigv4`
- **Signature**: `def publish_recipe(name: str, *, body: RecipesPublishRecipeRequest | RecipesPublishRecipeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `PublishRecipeResponse`
- **Returns (raw)**: `ApiResult[PublishRecipeResponse, PublishRecipeErrorBody]`
- **Error**: `PublishRecipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecipesPublishRecipeRequest` | `amazon_glue_databrew/models/recipes_publish_recipe_request.py` |
| `RecipesPublishRecipeRequestDict` | `amazon_glue_databrew/models/recipes_publish_recipe_request.py` |
| `PublishRecipeResponse` | `amazon_glue_databrew/models/publish_recipe_response.py` |
| `PublishRecipeErrorBody` | `amazon_glue_databrew/errors/publish_recipe_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_glue_databrew/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

### client.recipes.update_recipe

- **Route**: `PUT /recipes/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def update_recipe(name: str, *, body: RecipesRequestUpdateRecipe | RecipesRequestUpdateRecipeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdateRecipeResponse`
- **Returns (raw)**: `ApiResult[UpdateRecipeResponse, UpdateRecipeErrorBody]`
- **Error**: `UpdateRecipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecipesRequestUpdateRecipe` | `amazon_glue_databrew/models/recipes_request_update_recipe.py` |
| `RecipesRequestUpdateRecipeDict` | `amazon_glue_databrew/models/recipes_request_update_recipe.py` |
| `UpdateRecipeResponse` | `amazon_glue_databrew/models/update_recipe_response.py` |
| `UpdateRecipeErrorBody` | `amazon_glue_databrew/errors/update_recipe_error.py` |
| `ValidationException` | `amazon_glue_databrew/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_glue_databrew/models/resource_not_found_exception.py` |

