from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    """A value that determines whether the profile job is run on the entire dataset or a specified number of rows. This
    value must be one of the following: FULL_DATASET - The profile job is run on the entire dataset. CUSTOM_ROWS - The
    profile job is run on the number of rows specified in the Size parameter."""

    FULL_DATASET = "FULL_DATASET"
    CUSTOM_ROWS = "CUSTOM_ROWS"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
