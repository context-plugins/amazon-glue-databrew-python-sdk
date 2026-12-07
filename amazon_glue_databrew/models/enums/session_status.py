from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SessionStatus(str, Enum):
    """Describes the current state of the session: PROVISIONING - allocating resources for the session. INITIALIZING -
    getting the session ready for first use. ASSIGNED - the session is ready for use."""

    ASSIGNED = "ASSIGNED"
    FAILED = "FAILED"
    INITIALIZING = "INITIALIZING"
    PROVISIONING = "PROVISIONING"
    READY = "READY"
    RECYCLING = "RECYCLING"
    ROTATING = "ROTATING"
    TERMINATED = "TERMINATED"
    TERMINATING = "TERMINATING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


SessionStatusOrStr: TypeAlias = Annotated[SessionStatus | str, open_enum_validator(SessionStatus)]
