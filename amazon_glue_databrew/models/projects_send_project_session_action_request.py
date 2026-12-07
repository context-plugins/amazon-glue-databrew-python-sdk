from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recipe_step import RecipeStep, RecipeStepDict
from .view_frame import ViewFrame, ViewFrameDict


class ProjectsSendProjectSessionActionRequest(SdkBaseModel):
    preview: Optional[bool] = Field(default=UNSET, alias="Preview")
    """If true, the result of the recipe step will be returned, but not applied."""

    recipe_step: Optional[RecipeStep] = Field(default=UNSET, alias="RecipeStep")
    step_index: Optional[int] = Field(default=UNSET, alias="StepIndex")
    """The index from which to preview a step. This index is used to preview the result of steps that have already been
    applied, so that the resulting view frame is from earlier in the view frame stack."""

    client_session_id: Optional[str] = Field(default=UNSET, alias="ClientSessionId")
    """A unique identifier for an interactive session that's currently open and ready for work. The action will be
    performed on this session."""

    view_frame: Optional[ViewFrame] = Field(default=UNSET, alias="ViewFrame")


class ProjectsSendProjectSessionActionRequestDict(TypedDict):
    preview: NotRequired[bool]
    recipe_step: NotRequired[RecipeStepDict]
    step_index: NotRequired[int]
    client_session_id: NotRequired[str]
    view_frame: NotRequired[ViewFrameDict]
