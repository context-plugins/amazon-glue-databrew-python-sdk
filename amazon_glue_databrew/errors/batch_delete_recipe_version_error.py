from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.validation_exception import ValidationException

BatchDeleteRecipeVersionErrorBody: TypeAlias = (
    ValidationException | ResourceNotFoundException | ConflictException | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchDeleteRecipeVersionError:
    def map(self, status_code: int, content: bytes) -> BatchDeleteRecipeVersionErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


batch_delete_recipe_version_error_mapper: Final[
    ErrorMapper[BatchDeleteRecipeVersionErrorBody]
] = _BatchDeleteRecipeVersionError()
