# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

import os
import threading
from typing import TYPE_CHECKING, Any, Mapping, cast
from typing_extensions import Literal, Self, override

import httpx

from . import _exceptions
from ._qs import Querystring
from ._types import (
    Omit,
    Headers,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
    AuthTokenProvider,
    not_given,
)
from ._utils import is_given, is_mapping_t, get_async_library
from ._compat import cached_property
from ._exceptions import APIStatusError
from ._models import SecurityOptions
from ._base_client import (
    AuthLocations,
    SchemeCredentials,
    SyncAPIClient,
    AsyncAPIClient,
)
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._version import __version__

if TYPE_CHECKING:
    from .resources import (
        organizations,
        prompts,
        reports,
        content,
        agents,
        knowledge_bases,
        projects,
        integrations,
        documents,
        ads,
        prompt_volumes,
    )
    from .resources.organizations import OrganizationsResource, AsyncOrganizationsResource
    from .resources.prompts import PromptsResource, AsyncPromptsResource
    from .resources.reports import ReportsResource, AsyncReportsResource
    from .resources.content import ContentResource, AsyncContentResource
    from .resources.agents import AgentsResource, AsyncAgentsResource
    from .resources.knowledge_bases import KnowledgeBasesResource, AsyncKnowledgeBasesResource
    from .resources.projects import ProjectsResource, AsyncProjectsResource
    from .resources.integrations import IntegrationsResource, AsyncIntegrationsResource
    from .resources.documents import DocumentsResource, AsyncDocumentsResource
    from .resources.ads import AdsResource, AsyncAdsResource
    from .resources.prompt_volumes import PromptVolumesResource, AsyncPromptVolumesResource

# Serializes lazy resource imports so concurrent cold access from multiple
# threads cannot deadlock on CPython import locks (see CPython 3.14).
_RESOURCE_IMPORT_LOCK = threading.RLock()

ENVIRONMENTS: dict[str, str] = {
    "production": "https://api.tryprofound.com",
    "development": "https://dev.api.tryprofound.com",
}

__all__ = [
    "ENVIRONMENTS",
    "Profound",
    "AsyncProfound",
    "Client",
    "AsyncClient",
    "Timeout",
    "Transport",
    "ProxiesTypes",
    "RequestOptions",
]


class Profound(SyncAPIClient):
    # client options
    _access_token_credential: str | AuthTokenProvider | None
    _api_key_credential: str | AuthTokenProvider | None

    _environment: Literal["production", "development"] | NotGiven

    def __init__(
        self,
        *,
        access_token: str | AuthTokenProvider | None = None,
        api_key: str | AuthTokenProvider | None = None,
        environment: Literal["production", "development"] | NotGiven = not_given,
        base_url: str | httpx.URL | None | NotGiven = not_given,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str | Omit] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultHttpxClient` class that you can pass to retain the default values we use for `limits` & `timeout`.
        # The SDK follows redirects itself, whatever the client's `follow_redirects` says.
        # `send` is called with `stream=True` and returns a response whose body is not read yet: a `send` override
        # that reads `.text` or `.json()` fails every request with an `APIConnectionError` caused by
        # `httpx.ResponseNotRead`. To log or inspect traffic, pass
        # `event_hooks={"response": [...]}` and read only the status and headers there.
        # See the [httpx documentation](https://www.python-httpx.org/api/#client) for more details.
        http_client: httpx.Client | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new synchronous Profound client instance.

        This automatically infers the following arguments from their corresponding environment variables if they are not provided:
        - `access_token` from `PROFOUND_ACCESS_TOKEN`
        - `api_key` from `PROFOUND_API_KEY`
        """
        if access_token is None:
            access_token = os.environ.get("PROFOUND_ACCESS_TOKEN")
        self._access_token_credential = access_token
        if api_key is None:
            api_key = os.environ.get("PROFOUND_API_KEY")
        self._api_key_credential = api_key
        self._environment = environment
        base_url_env = os.environ.get("PROFOUND_BASE_URL")
        if is_given(base_url) and base_url is not None:
            # An explicit `base_url` wins over `environment` so callers can point a
            # pinned-environment client at a proxy or mock, and so `copy()` can pass
            # both the inherited host and the inherited environment without conflict.
            base_url = cast("str | httpx.URL", base_url)
        elif is_given(environment):
            if base_url_env and base_url is not None:
                raise ValueError(
                    "Ambiguous URL; the base URL environment variable and the `environment` argument are both set. Pass base_url=None to use the environment.",
                )
            try:
                base_url = ENVIRONMENTS[environment]
            except KeyError as exc:
                raise ValueError(f"Unknown environment: {environment}") from exc
        elif base_url_env is not None:
            base_url = base_url_env
        else:
            self._environment = environment = "production"
            try:
                base_url = ENVIRONMENTS[environment]
            except KeyError as exc:
                raise ValueError(f"Unknown environment: {environment}") from exc
        custom_headers_env = os.environ.get("PROFOUND_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            given = default_headers if is_mapping_t(default_headers) else {}
            given_names = {name.lower() for name in given}
            default_headers = {**{k: v for k, v in parsed.items() if k.lower() not in given_names}, **given}
        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )
        self._idempotency_header = None
        self._default_stream_cls = Stream

    @cached_property
    def organizations(self) -> "OrganizationsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.organizations import OrganizationsResource
        return OrganizationsResource(self)

    @cached_property
    def prompts(self) -> "PromptsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompts import PromptsResource
        return PromptsResource(self)

    @cached_property
    def reports(self) -> "ReportsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.reports import ReportsResource
        return ReportsResource(self)

    @cached_property
    def content(self) -> "ContentResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.content import ContentResource
        return ContentResource(self)

    @cached_property
    def agents(self) -> "AgentsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.agents import AgentsResource
        return AgentsResource(self)

    @cached_property
    def knowledge_bases(self) -> "KnowledgeBasesResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.knowledge_bases import KnowledgeBasesResource
        return KnowledgeBasesResource(self)

    @cached_property
    def projects(self) -> "ProjectsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.projects import ProjectsResource
        return ProjectsResource(self)

    @cached_property
    def integrations(self) -> "IntegrationsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.integrations import IntegrationsResource
        return IntegrationsResource(self)

    @cached_property
    def documents(self) -> "DocumentsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.documents import DocumentsResource
        return DocumentsResource(self)

    @cached_property
    def ads(self) -> "AdsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.ads import AdsResource
        return AdsResource(self)

    @cached_property
    def prompt_volumes(self) -> "PromptVolumesResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompt_volumes import PromptVolumesResource
        return PromptVolumesResource(self)

    @cached_property
    def with_raw_response(self) -> ProfoundWithRawResponse:
        return ProfoundWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ProfoundWithStreamedResponse:
        return ProfoundWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="repeat")

    @property
    def access_token(self) -> str | None:
        """The `access_token` credential: the string given, or what its token provider returns now."""
        return self._resolve_credential("access_token", self._access_token_credential)

    @access_token.setter
    def access_token(self, value: str | AuthTokenProvider | None) -> None:
        self._access_token_credential = value

    @access_token.deleter
    def access_token(self) -> None:
        del self._access_token_credential

    @property
    def api_key(self) -> str | None:
        """The `api_key` credential: the string given, or what its token provider returns now."""
        return self._resolve_credential("api_key", self._api_key_credential)

    @api_key.setter
    def api_key(self, value: str | AuthTokenProvider | None) -> None:
        self._api_key_credential = value

    @api_key.deleter
    def api_key(self) -> None:
        del self._api_key_credential

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        return {
            **self._access_token_header_auth,
            **self._api_key_header_auth,
        }

    @override
    def _auth_query(self, security: SecurityOptions | None) -> dict[str, str]:
        if security is not None:
            return self._select_auth(security).query
        return {}

    @override
    def _auth_cookies(self, security: SecurityOptions | None) -> dict[str, str]:
        if security is not None:
            return self._select_auth(security).cookies
        return {}

    @property
    @override
    def _auth_by_scheme(self) -> dict[str, SchemeCredentials]:
        return {
            "BearerAuth": SchemeCredentials(headers=self._access_token_header_auth),
            "APIKeyHeader": SchemeCredentials(headers=self._api_key_header_auth),
        }

    @property
    @override
    def _auth_locations(self) -> AuthLocations:
        return AuthLocations(
            headers=frozenset({"authorization", "x-api-key"}),
            scheme_headers={"BearerAuth": frozenset({"authorization"}), "APIKeyHeader": frozenset({"x-api-key"})},
        )

    @property
    def _access_token_header_auth(self) -> dict[str, str]:
        value = self._resolve_credential("access_token", self._access_token_credential)
        if value is None:
            return {}
        return {"Authorization": f"Bearer {value}"}

    @property
    def _api_key_header_auth(self) -> dict[str, str]:
        value = self._resolve_credential("api_key", self._api_key_credential)
        if value is None:
            return {}
        return {"X-API-Key": value}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Scalar-Async": "false",
            **self._custom_headers,
        }

    @override
    def _validate_headers(
        self,
        headers: Headers,
        custom_headers: Headers,
        params: Mapping[str, object],
        cookies: Mapping[str, str],
    ) -> None:
        if self._header_given("Authorization", headers, custom_headers):
            return
        if self._header_given("X-API-Key", headers, custom_headers):
            return
        raise TypeError(
            '"Could not resolve authentication method. Expected either access_token or api_key to be set. Or for one of the `Authorization` or `X-API-Key` headers to be explicitly omitted"'
        )

    def copy(
        self,
        *,
        access_token: str | AuthTokenProvider | None = None,
        api_key: str | AuthTokenProvider | None = None,
        environment: Literal["production", "development"] | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str | Omit] | None = None,
        set_default_headers: Mapping[str, str | Omit] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """Create a new client reusing this client's options with optional overrides."""
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")
        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")
        headers = self._custom_headers
        if default_headers is not None:
            replaced = {name.lower() for name in default_headers}
            headers = {**{k: v for k, v in headers.items() if k.lower() not in replaced}, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers
        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query
        http_client = http_client or self._client
        copied_base_url: str | httpx.URL | None = base_url if base_url is not None else self.base_url
        # Environment overrides must resolve their own URL instead of reusing this client's host.
        if environment is not None and base_url is None:
            copied_base_url = None
        return self.__class__(
            access_token=access_token or self._access_token_credential,
            api_key=api_key or self._api_key_credential,
            environment=environment if environment is not None else self._environment,
            base_url=copied_base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries
            if is_given(max_retries)
            else (self.max_retries if self._max_retries_given else not_given),
            default_headers=headers,
            default_query=params,
            _strict_response_validation=self._strict_response_validation,
            **_extra_kwargs,
        )

    with_options = copy

    @override
    def _make_status_error(self, err_msg: str, *, body: object, response: httpx.Response) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)
        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)
        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)
        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)
        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)
        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)
        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)
        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class AsyncProfound(AsyncAPIClient):
    # client options
    _access_token_credential: str | AuthTokenProvider | None
    _api_key_credential: str | AuthTokenProvider | None

    _environment: Literal["production", "development"] | NotGiven

    def __init__(
        self,
        *,
        access_token: str | AuthTokenProvider | None = None,
        api_key: str | AuthTokenProvider | None = None,
        environment: Literal["production", "development"] | NotGiven = not_given,
        base_url: str | httpx.URL | None | NotGiven = not_given,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str | Omit] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultAsyncHttpxClient` class that you can pass to retain the default values we use for `limits` & `timeout`.
        # The SDK follows redirects itself, whatever the client's `follow_redirects` says.
        # `send` is called with `stream=True` and returns a response whose body is not read yet: a `send` override
        # that reads `.text` or `.json()` fails every request with an `APIConnectionError` caused by
        # `httpx.ResponseNotRead`. To log or inspect traffic, pass
        # `event_hooks={"response": [...]}` and read only the status and headers there.
        # See the [httpx documentation](https://www.python-httpx.org/api/#asyncclient) for more details.
        http_client: httpx.AsyncClient | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new async AsyncProfound client instance.

        This automatically infers the following arguments from their corresponding environment variables if they are not provided:
        - `access_token` from `PROFOUND_ACCESS_TOKEN`
        - `api_key` from `PROFOUND_API_KEY`
        """
        if access_token is None:
            access_token = os.environ.get("PROFOUND_ACCESS_TOKEN")
        self._access_token_credential = access_token
        if api_key is None:
            api_key = os.environ.get("PROFOUND_API_KEY")
        self._api_key_credential = api_key
        self._environment = environment
        base_url_env = os.environ.get("PROFOUND_BASE_URL")
        if is_given(base_url) and base_url is not None:
            # An explicit `base_url` wins over `environment` so callers can point a
            # pinned-environment client at a proxy or mock, and so `copy()` can pass
            # both the inherited host and the inherited environment without conflict.
            base_url = cast("str | httpx.URL", base_url)
        elif is_given(environment):
            if base_url_env and base_url is not None:
                raise ValueError(
                    "Ambiguous URL; the base URL environment variable and the `environment` argument are both set. Pass base_url=None to use the environment.",
                )
            try:
                base_url = ENVIRONMENTS[environment]
            except KeyError as exc:
                raise ValueError(f"Unknown environment: {environment}") from exc
        elif base_url_env is not None:
            base_url = base_url_env
        else:
            self._environment = environment = "production"
            try:
                base_url = ENVIRONMENTS[environment]
            except KeyError as exc:
                raise ValueError(f"Unknown environment: {environment}") from exc
        custom_headers_env = os.environ.get("PROFOUND_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            given = default_headers if is_mapping_t(default_headers) else {}
            given_names = {name.lower() for name in given}
            default_headers = {**{k: v for k, v in parsed.items() if k.lower() not in given_names}, **given}
        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )
        self._idempotency_header = None
        self._default_stream_cls = AsyncStream

    @cached_property
    def organizations(self) -> "AsyncOrganizationsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.organizations import AsyncOrganizationsResource
        return AsyncOrganizationsResource(self)

    @cached_property
    def prompts(self) -> "AsyncPromptsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompts import AsyncPromptsResource
        return AsyncPromptsResource(self)

    @cached_property
    def reports(self) -> "AsyncReportsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.reports import AsyncReportsResource
        return AsyncReportsResource(self)

    @cached_property
    def content(self) -> "AsyncContentResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.content import AsyncContentResource
        return AsyncContentResource(self)

    @cached_property
    def agents(self) -> "AsyncAgentsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.agents import AsyncAgentsResource
        return AsyncAgentsResource(self)

    @cached_property
    def knowledge_bases(self) -> "AsyncKnowledgeBasesResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.knowledge_bases import AsyncKnowledgeBasesResource
        return AsyncKnowledgeBasesResource(self)

    @cached_property
    def projects(self) -> "AsyncProjectsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.projects import AsyncProjectsResource
        return AsyncProjectsResource(self)

    @cached_property
    def integrations(self) -> "AsyncIntegrationsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.integrations import AsyncIntegrationsResource
        return AsyncIntegrationsResource(self)

    @cached_property
    def documents(self) -> "AsyncDocumentsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.documents import AsyncDocumentsResource
        return AsyncDocumentsResource(self)

    @cached_property
    def ads(self) -> "AsyncAdsResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.ads import AsyncAdsResource
        return AsyncAdsResource(self)

    @cached_property
    def prompt_volumes(self) -> "AsyncPromptVolumesResource":
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompt_volumes import AsyncPromptVolumesResource
        return AsyncPromptVolumesResource(self)

    @cached_property
    def with_raw_response(self) -> AsyncProfoundWithRawResponse:
        return AsyncProfoundWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncProfoundWithStreamedResponse:
        return AsyncProfoundWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="repeat")

    @property
    def access_token(self) -> str | None:
        """The `access_token` credential: the string given, or what its token provider returns now."""
        return self._resolve_credential("access_token", self._access_token_credential)

    @access_token.setter
    def access_token(self, value: str | AuthTokenProvider | None) -> None:
        self._access_token_credential = value

    @access_token.deleter
    def access_token(self) -> None:
        del self._access_token_credential

    @property
    def api_key(self) -> str | None:
        """The `api_key` credential: the string given, or what its token provider returns now."""
        return self._resolve_credential("api_key", self._api_key_credential)

    @api_key.setter
    def api_key(self, value: str | AuthTokenProvider | None) -> None:
        self._api_key_credential = value

    @api_key.deleter
    def api_key(self) -> None:
        del self._api_key_credential

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        return {
            **self._access_token_header_auth,
            **self._api_key_header_auth,
        }

    @override
    def _auth_query(self, security: SecurityOptions | None) -> dict[str, str]:
        if security is not None:
            return self._select_auth(security).query
        return {}

    @override
    def _auth_cookies(self, security: SecurityOptions | None) -> dict[str, str]:
        if security is not None:
            return self._select_auth(security).cookies
        return {}

    @property
    @override
    def _auth_by_scheme(self) -> dict[str, SchemeCredentials]:
        return {
            "BearerAuth": SchemeCredentials(headers=self._access_token_header_auth),
            "APIKeyHeader": SchemeCredentials(headers=self._api_key_header_auth),
        }

    @property
    @override
    def _auth_locations(self) -> AuthLocations:
        return AuthLocations(
            headers=frozenset({"authorization", "x-api-key"}),
            scheme_headers={"BearerAuth": frozenset({"authorization"}), "APIKeyHeader": frozenset({"x-api-key"})},
        )

    @property
    def _access_token_header_auth(self) -> dict[str, str]:
        value = self._resolve_credential("access_token", self._access_token_credential)
        if value is None:
            return {}
        return {"Authorization": f"Bearer {value}"}

    @property
    def _api_key_header_auth(self) -> dict[str, str]:
        value = self._resolve_credential("api_key", self._api_key_credential)
        if value is None:
            return {}
        return {"X-API-Key": value}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Scalar-Async": f"async:{get_async_library()}",
            **self._custom_headers,
        }

    @override
    def _validate_headers(
        self,
        headers: Headers,
        custom_headers: Headers,
        params: Mapping[str, object],
        cookies: Mapping[str, str],
    ) -> None:
        if self._header_given("Authorization", headers, custom_headers):
            return
        if self._header_given("X-API-Key", headers, custom_headers):
            return
        raise TypeError(
            '"Could not resolve authentication method. Expected either access_token or api_key to be set. Or for one of the `Authorization` or `X-API-Key` headers to be explicitly omitted"'
        )

    def copy(
        self,
        *,
        access_token: str | AuthTokenProvider | None = None,
        api_key: str | AuthTokenProvider | None = None,
        environment: Literal["production", "development"] | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str | Omit] | None = None,
        set_default_headers: Mapping[str, str | Omit] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """Create a new client reusing this client's options with optional overrides."""
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")
        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")
        headers = self._custom_headers
        if default_headers is not None:
            replaced = {name.lower() for name in default_headers}
            headers = {**{k: v for k, v in headers.items() if k.lower() not in replaced}, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers
        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query
        http_client = http_client or self._client
        copied_base_url: str | httpx.URL | None = base_url if base_url is not None else self.base_url
        # Environment overrides must resolve their own URL instead of reusing this client's host.
        if environment is not None and base_url is None:
            copied_base_url = None
        return self.__class__(
            access_token=access_token or self._access_token_credential,
            api_key=api_key or self._api_key_credential,
            environment=environment if environment is not None else self._environment,
            base_url=copied_base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries
            if is_given(max_retries)
            else (self.max_retries if self._max_retries_given else not_given),
            default_headers=headers,
            default_query=params,
            _strict_response_validation=self._strict_response_validation,
            **_extra_kwargs,
        )

    with_options = copy

    @override
    def _make_status_error(self, err_msg: str, *, body: object, response: httpx.Response) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)
        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)
        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)
        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)
        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)
        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)
        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)
        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class ProfoundWithRawResponse:
    _client: Profound

    def __init__(self, client: Profound) -> None:
        self._client = client

    @cached_property
    def organizations(self) -> organizations.OrganizationsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.organizations import OrganizationsResourceWithRawResponse
        return OrganizationsResourceWithRawResponse(self._client.organizations)

    @cached_property
    def prompts(self) -> prompts.PromptsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompts import PromptsResourceWithRawResponse
        return PromptsResourceWithRawResponse(self._client.prompts)

    @cached_property
    def reports(self) -> reports.ReportsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.reports import ReportsResourceWithRawResponse
        return ReportsResourceWithRawResponse(self._client.reports)

    @cached_property
    def content(self) -> content.ContentResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.content import ContentResourceWithRawResponse
        return ContentResourceWithRawResponse(self._client.content)

    @cached_property
    def agents(self) -> agents.AgentsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.agents import AgentsResourceWithRawResponse
        return AgentsResourceWithRawResponse(self._client.agents)

    @cached_property
    def knowledge_bases(self) -> knowledge_bases.KnowledgeBasesResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.knowledge_bases import KnowledgeBasesResourceWithRawResponse
        return KnowledgeBasesResourceWithRawResponse(self._client.knowledge_bases)

    @cached_property
    def projects(self) -> projects.ProjectsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.projects import ProjectsResourceWithRawResponse
        return ProjectsResourceWithRawResponse(self._client.projects)

    @cached_property
    def integrations(self) -> integrations.IntegrationsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.integrations import IntegrationsResourceWithRawResponse
        return IntegrationsResourceWithRawResponse(self._client.integrations)

    @cached_property
    def documents(self) -> documents.DocumentsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.documents import DocumentsResourceWithRawResponse
        return DocumentsResourceWithRawResponse(self._client.documents)

    @cached_property
    def ads(self) -> ads.AdsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.ads import AdsResourceWithRawResponse
        return AdsResourceWithRawResponse(self._client.ads)

    @cached_property
    def prompt_volumes(self) -> prompt_volumes.PromptVolumesResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompt_volumes import PromptVolumesResourceWithRawResponse
        return PromptVolumesResourceWithRawResponse(self._client.prompt_volumes)


class AsyncProfoundWithRawResponse:
    _client: AsyncProfound

    def __init__(self, client: AsyncProfound) -> None:
        self._client = client

    @cached_property
    def organizations(self) -> organizations.AsyncOrganizationsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.organizations import AsyncOrganizationsResourceWithRawResponse
        return AsyncOrganizationsResourceWithRawResponse(self._client.organizations)

    @cached_property
    def prompts(self) -> prompts.AsyncPromptsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompts import AsyncPromptsResourceWithRawResponse
        return AsyncPromptsResourceWithRawResponse(self._client.prompts)

    @cached_property
    def reports(self) -> reports.AsyncReportsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.reports import AsyncReportsResourceWithRawResponse
        return AsyncReportsResourceWithRawResponse(self._client.reports)

    @cached_property
    def content(self) -> content.AsyncContentResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.content import AsyncContentResourceWithRawResponse
        return AsyncContentResourceWithRawResponse(self._client.content)

    @cached_property
    def agents(self) -> agents.AsyncAgentsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.agents import AsyncAgentsResourceWithRawResponse
        return AsyncAgentsResourceWithRawResponse(self._client.agents)

    @cached_property
    def knowledge_bases(self) -> knowledge_bases.AsyncKnowledgeBasesResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.knowledge_bases import AsyncKnowledgeBasesResourceWithRawResponse
        return AsyncKnowledgeBasesResourceWithRawResponse(self._client.knowledge_bases)

    @cached_property
    def projects(self) -> projects.AsyncProjectsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.projects import AsyncProjectsResourceWithRawResponse
        return AsyncProjectsResourceWithRawResponse(self._client.projects)

    @cached_property
    def integrations(self) -> integrations.AsyncIntegrationsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.integrations import AsyncIntegrationsResourceWithRawResponse
        return AsyncIntegrationsResourceWithRawResponse(self._client.integrations)

    @cached_property
    def documents(self) -> documents.AsyncDocumentsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.documents import AsyncDocumentsResourceWithRawResponse
        return AsyncDocumentsResourceWithRawResponse(self._client.documents)

    @cached_property
    def ads(self) -> ads.AsyncAdsResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.ads import AsyncAdsResourceWithRawResponse
        return AsyncAdsResourceWithRawResponse(self._client.ads)

    @cached_property
    def prompt_volumes(self) -> prompt_volumes.AsyncPromptVolumesResourceWithRawResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompt_volumes import AsyncPromptVolumesResourceWithRawResponse
        return AsyncPromptVolumesResourceWithRawResponse(self._client.prompt_volumes)


class ProfoundWithStreamedResponse:
    _client: Profound

    def __init__(self, client: Profound) -> None:
        self._client = client

    @cached_property
    def organizations(self) -> organizations.OrganizationsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.organizations import OrganizationsResourceWithStreamingResponse
        return OrganizationsResourceWithStreamingResponse(self._client.organizations)

    @cached_property
    def prompts(self) -> prompts.PromptsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompts import PromptsResourceWithStreamingResponse
        return PromptsResourceWithStreamingResponse(self._client.prompts)

    @cached_property
    def reports(self) -> reports.ReportsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.reports import ReportsResourceWithStreamingResponse
        return ReportsResourceWithStreamingResponse(self._client.reports)

    @cached_property
    def content(self) -> content.ContentResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.content import ContentResourceWithStreamingResponse
        return ContentResourceWithStreamingResponse(self._client.content)

    @cached_property
    def agents(self) -> agents.AgentsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.agents import AgentsResourceWithStreamingResponse
        return AgentsResourceWithStreamingResponse(self._client.agents)

    @cached_property
    def knowledge_bases(self) -> knowledge_bases.KnowledgeBasesResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.knowledge_bases import KnowledgeBasesResourceWithStreamingResponse
        return KnowledgeBasesResourceWithStreamingResponse(self._client.knowledge_bases)

    @cached_property
    def projects(self) -> projects.ProjectsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.projects import ProjectsResourceWithStreamingResponse
        return ProjectsResourceWithStreamingResponse(self._client.projects)

    @cached_property
    def integrations(self) -> integrations.IntegrationsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.integrations import IntegrationsResourceWithStreamingResponse
        return IntegrationsResourceWithStreamingResponse(self._client.integrations)

    @cached_property
    def documents(self) -> documents.DocumentsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.documents import DocumentsResourceWithStreamingResponse
        return DocumentsResourceWithStreamingResponse(self._client.documents)

    @cached_property
    def ads(self) -> ads.AdsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.ads import AdsResourceWithStreamingResponse
        return AdsResourceWithStreamingResponse(self._client.ads)

    @cached_property
    def prompt_volumes(self) -> prompt_volumes.PromptVolumesResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompt_volumes import PromptVolumesResourceWithStreamingResponse
        return PromptVolumesResourceWithStreamingResponse(self._client.prompt_volumes)


class AsyncProfoundWithStreamedResponse:
    _client: AsyncProfound

    def __init__(self, client: AsyncProfound) -> None:
        self._client = client

    @cached_property
    def organizations(self) -> organizations.AsyncOrganizationsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.organizations import AsyncOrganizationsResourceWithStreamingResponse
        return AsyncOrganizationsResourceWithStreamingResponse(self._client.organizations)

    @cached_property
    def prompts(self) -> prompts.AsyncPromptsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompts import AsyncPromptsResourceWithStreamingResponse
        return AsyncPromptsResourceWithStreamingResponse(self._client.prompts)

    @cached_property
    def reports(self) -> reports.AsyncReportsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.reports import AsyncReportsResourceWithStreamingResponse
        return AsyncReportsResourceWithStreamingResponse(self._client.reports)

    @cached_property
    def content(self) -> content.AsyncContentResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.content import AsyncContentResourceWithStreamingResponse
        return AsyncContentResourceWithStreamingResponse(self._client.content)

    @cached_property
    def agents(self) -> agents.AsyncAgentsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.agents import AsyncAgentsResourceWithStreamingResponse
        return AsyncAgentsResourceWithStreamingResponse(self._client.agents)

    @cached_property
    def knowledge_bases(self) -> knowledge_bases.AsyncKnowledgeBasesResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.knowledge_bases import AsyncKnowledgeBasesResourceWithStreamingResponse
        return AsyncKnowledgeBasesResourceWithStreamingResponse(self._client.knowledge_bases)

    @cached_property
    def projects(self) -> projects.AsyncProjectsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.projects import AsyncProjectsResourceWithStreamingResponse
        return AsyncProjectsResourceWithStreamingResponse(self._client.projects)

    @cached_property
    def integrations(self) -> integrations.AsyncIntegrationsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.integrations import AsyncIntegrationsResourceWithStreamingResponse
        return AsyncIntegrationsResourceWithStreamingResponse(self._client.integrations)

    @cached_property
    def documents(self) -> documents.AsyncDocumentsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.documents import AsyncDocumentsResourceWithStreamingResponse
        return AsyncDocumentsResourceWithStreamingResponse(self._client.documents)

    @cached_property
    def ads(self) -> ads.AsyncAdsResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.ads import AsyncAdsResourceWithStreamingResponse
        return AsyncAdsResourceWithStreamingResponse(self._client.ads)

    @cached_property
    def prompt_volumes(self) -> prompt_volumes.AsyncPromptVolumesResourceWithStreamingResponse:
        with _RESOURCE_IMPORT_LOCK:
            from .resources.prompt_volumes import AsyncPromptVolumesResourceWithStreamingResponse
        return AsyncPromptVolumesResourceWithStreamingResponse(self._client.prompt_volumes)


# Alias names for the documented `Client` / `AsyncClient` symbols.
Client = Profound
AsyncClient = AsyncProfound
