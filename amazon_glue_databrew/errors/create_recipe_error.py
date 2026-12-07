from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.validation_exception import ValidationException

CreateRecipeErrorBody: TypeAlias = ValidationException | ServiceQuotaExceededException | ConflictException | RawError


@dataclass(frozen=True, slots=True)
class _CreateRecipeError:
    def map(self, status_code: int, content: bytes) -> CreateRecipeErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


create_recipe_error_mapper: Final[ErrorMapper[CreateRecipeErrorBody]] = _CreateRecipeError()
