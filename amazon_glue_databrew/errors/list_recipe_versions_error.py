from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.validation_exception import ValidationException

ListRecipeVersionsErrorBody: TypeAlias = ValidationException | RawError


@dataclass(frozen=True, slots=True)
class _ListRecipeVersionsError:
    def map(self, status_code: int, content: bytes) -> ListRecipeVersionsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case _:
                return RawError(status_code, content)


list_recipe_versions_error_mapper: Final[ErrorMapper[ListRecipeVersionsErrorBody]] = _ListRecipeVersionsError()
