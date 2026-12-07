from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.validation_exception import ValidationException

DescribeRulesetErrorBody: TypeAlias = ValidationException | ResourceNotFoundException | RawError


@dataclass(frozen=True, slots=True)
class _DescribeRulesetError:
    def map(self, status_code: int, content: bytes) -> DescribeRulesetErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


describe_ruleset_error_mapper: Final[ErrorMapper[DescribeRulesetErrorBody]] = _DescribeRulesetError()
