from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.datasets import Datasets
from .apis.jobs import Jobs
from .apis.profile_jobs import ProfileJobs
from .apis.projects import Projects
from .apis.recipe_jobs import RecipeJobs
from .apis.recipes import Recipes
from .apis.recipeversions import Recipeversions
from .apis.rulesets import Rulesets
from .apis.schedules import Schedules
from .apis.tags import Tags
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonGlueDatabrewClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonGlueDatabrewClient(BaseAmazonGlueDatabrewClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonGlueDatabrewClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_GLUE_DATABREW_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def datasets(self) -> Datasets:
        return Datasets(self._raw_client, self._server, self._auth)

    @cached_property
    def jobs(self) -> Jobs:
        return Jobs(self._raw_client, self._server, self._auth)

    @cached_property
    def profile_jobs(self) -> ProfileJobs:
        return ProfileJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def projects(self) -> Projects:
        return Projects(self._raw_client, self._server, self._auth)

    @cached_property
    def recipe_jobs(self) -> RecipeJobs:
        return RecipeJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def recipes(self) -> Recipes:
        return Recipes(self._raw_client, self._server, self._auth)

    @cached_property
    def recipeversions(self) -> Recipeversions:
        return Recipeversions(self._raw_client, self._server, self._auth)

    @cached_property
    def rulesets(self) -> Rulesets:
        return Rulesets(self._raw_client, self._server, self._auth)

    @cached_property
    def schedules(self) -> Schedules:
        return Schedules(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonGlueDatabrewClient
