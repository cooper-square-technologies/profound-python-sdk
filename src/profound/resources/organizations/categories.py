# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

import httpx

from typing import Iterable, List, Optional
from typing_extensions import Literal
from ..._types import SequenceNotStr

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.organizations.category_list_response import CategoryListResponse
from ...types.organizations import (
    category_list_params,
    category_prompts_params,
    category_create_prompts_params,
    category_update_prompts_params,
    category_update_prompt_status_params,
)
from ...types.organizations.category_topics_response import CategoryTopicsResponse
from ...types.organizations.category_tags_response import CategoryTagsResponse
from ...types.organizations.category_prompts_response import CategoryPromptsResponse
from ...types.organizations.category_assets_response import CategoryAssetsResponse
from ...types.organizations.category_get_category_personas_response import CategoryGetCategoryPersonasResponse
from ...types.organizations.category_create_prompts_response import CategoryCreatePromptsResponse
from ...types.organizations.category_update_prompts_response import CategoryUpdatePromptsResponse
from ...types.organizations.category_update_prompt_status_response import CategoryUpdatePromptStatusResponse
from ...types.organizations.category_retrieve_regions_response import CategoryRetrieveRegionsResponse
from ...types.organizations.category_get_citation_categories_response import CategoryGetCitationCategoriesResponse

__all__ = ["CategoriesResource", "AsyncCategoriesResource"]


class CategoriesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CategoriesResourceWithRawResponse:
        return CategoriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CategoriesResourceWithStreamingResponse:
        return CategoriesResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        organization_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryListResponse:
        """
        Get categories, one row per (category, organization) pair.

        Super-org members discover all categories regardless of organization_ids, including
        categories with no organization association (organization is null).

        Args:
            organization_ids: Restrict results to one or more organizations the caller belongs to. Repeat the parameter to target multiple orgs (e.g. `?organization_ids=<id1>&organization_ids=<id2>`). Omit to return data from every organization the caller has access to.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryListResponse: Successful Response

        Example:
            ```python
            category = client.organizations.categories.list()
            ```
        """
        return self._get(
            "/v1/org/categories",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform({"organization_ids": organization_ids}, category_list_params.CategoryListParams),
            ),
            cast_to=CategoryListResponse,
        )

    def topics(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryTopicsResponse:
        """
        Get the topics for a specific category.

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryTopicsResponse: Successful Response

        Example:
            ```python
            category = client.organizations.categories.topics(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._get(
            path_template("/v1/org/categories/{category_id}/topics", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryTopicsResponse,
        )

    def tags(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryTagsResponse:
        """
        Get the tags for a specific category.

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryTagsResponse: Successful Response

        Example:
            ```python
            category = client.organizations.categories.tags(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._get(
            path_template("/v1/org/categories/{category_id}/tags", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryTagsResponse,
        )

    def prompts(
        self,
        category_id: str,
        *,
        limit: int | Omit = omit,
        cursor: Optional[str] | Omit = omit,
        order_by: Literal["created_at", "prompt"] | Omit = omit,
        order_dir: Literal["asc", "desc"] | Omit = omit,
        analysis_type: List[Literal["visibility", "sentiment", "accuracy"]] | Omit = omit,
        prompt_type: List[Literal["visibility", "sentiment"]] | Omit = omit,
        status: List[Literal["active", "disabled"]] | Omit = omit,
        topic_id: SequenceNotStr[str] | Omit = omit,
        tag_id: SequenceNotStr[str] | Omit = omit,
        region_id: SequenceNotStr[str] | Omit = omit,
        platform_id: SequenceNotStr[str] | Omit = omit,
        persona_id: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryPromptsResponse:
        """
        Retrieve prompts in a category with optional filtering by type, topic, tag, region, platform, or persona. Supports cursor-based pagination.

        Args:
            category_id: Path parameter.
            limit: Maximum number of prompts to return.
            cursor: Pagination cursor from a previous response.
            order_by: Field used to order prompts.
            order_dir: Sort direction for the selected order field.
            analysis_type: Filter by analysis type (visibility, sentiment, accuracy).
            prompt_type: Deprecated. Use analysis_type instead.
            status: Filter by prompt status. Defaults to `active` only.
            topic_id: Filter by topic IDs.
            tag_id: Filter by tag IDs.
            region_id: Filter by region IDs.
            platform_id: Filter by platform IDs.
            persona_id: Filter by persona IDs.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryPromptsResponse: Successful Response

        Example:
            ```python
            category = client.organizations.categories.prompts(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                limit=10000,
                order_by="created_at",
                order_dir="desc",
                status=["active"],
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._get(
            path_template("/v1/org/categories/{category_id}/prompts", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "cursor": cursor,
                        "order_by": order_by,
                        "order_dir": order_dir,
                        "analysis_type": analysis_type,
                        "prompt_type": prompt_type,
                        "status": status,
                        "topic_id": topic_id,
                        "tag_id": tag_id,
                        "region_id": region_id,
                        "platform_id": platform_id,
                        "persona_id": persona_id,
                    },
                    category_prompts_params.CategoryPromptsParams,
                ),
            ),
            cast_to=CategoryPromptsResponse,
        )

    def assets(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryAssetsResponse:
        """
        Get Category Assets

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryAssetsResponse: Successful Response

        Example:
            ```python
            category = client.organizations.categories.assets(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._get(
            path_template("/v1/org/categories/{category_id}/assets", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryAssetsResponse,
        )

    def get_category_personas(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryGetCategoryPersonasResponse:
        """
        Get Category Personas

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryGetCategoryPersonasResponse: Successful Response

        Example:
            ```python
            category_personas = client.organizations.categories.get_category_personas(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._get(
            path_template("/v1/org/categories/{category_id}/personas", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryGetCategoryPersonasResponse,
        )

    def create_prompts(
        self,
        category_id: str,
        *,
        prompts: Iterable[category_create_prompts_params.Prompt],
        dry_run: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryCreatePromptsResponse:
        """
        Create one or more prompts in a category. Topics and tags are auto-created if referenced by name and not yet existing. Use dry_run to preview without persisting.

        Args:
            category_id: Path parameter.
            prompts: List of prompts to create.
            dry_run: When true, validate and preview changes without persisting them.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryCreatePromptsResponse: Successful Response

        Example:
            ```python
            category = client.organizations.categories.create_prompts(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                prompts=[
                    {"prompt": "x", "topic": {}, "language": "", "tags": [], "regions": [{}], "platforms": [{}], "personas": []}
                ],
                dry_run=False,
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._post(
            path_template("/v1/org/categories/{category_id}/prompts", **{"category_id": category_id}),
            body=maybe_transform(
                {
                    "prompts": prompts,
                    "dry_run": dry_run,
                },
                category_create_prompts_params.CategoryCreatePromptsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryCreatePromptsResponse,
        )

    def update_prompts(
        self,
        category_id: str,
        *,
        prompts: Iterable[category_update_prompts_params.Prompt],
        dry_run: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryUpdatePromptsResponse:
        """
        Update one or more existing prompts. Only provided fields are changed. Dimension fields (regions, platforms, personas, tags) replace the full set when provided. Use dry_run to preview without persisting.

        Args:
            category_id: Path parameter.
            prompts: List of prompt updates. Each entry must include an `id` and at least one field to change.
            dry_run: When true, validate and preview changes without persisting them.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryUpdatePromptsResponse: Successful Response

        Example:
            ```python
            category = client.organizations.categories.update_prompts(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                prompts=[{"id": ""}],
                dry_run=False,
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._patch(
            path_template("/v1/org/categories/{category_id}/prompts", **{"category_id": category_id}),
            body=maybe_transform(
                {
                    "prompts": prompts,
                    "dry_run": dry_run,
                },
                category_update_prompts_params.CategoryUpdatePromptsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryUpdatePromptsResponse,
        )

    def update_prompt_status(
        self,
        category_id: str,
        *,
        prompt_ids: SequenceNotStr[str],
        status: Literal["active", "disabled", "deleted"],
        dry_run: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryUpdatePromptStatusResponse:
        """
        Bulk-update the status of one or more prompts. Prompts already in the target status are skipped. Use dry_run to preview without persisting.

        Status options:
        - 'active': Prompts will run daily.
        - 'disabled': Prompts will not run moving forward, but historical data is preserved.
        - 'deleted': Prompts are deleted along with historical data

        Args:
            category_id: Path parameter.
            prompt_ids: IDs of the prompts to update.
            status: Target status: 'active', 'disabled', or 'deleted'.
            dry_run: When true, validate and preview changes without persisting them.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryUpdatePromptStatusResponse: Successful Response

        Example:
            ```python
            category = client.organizations.categories.update_prompt_status(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                prompt_ids=["7c9e6679-7425-40de-944b-e07fc1f90ae7"],
                status="active",
                dry_run=False,
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._patch(
            path_template("/v1/org/categories/{category_id}/prompts/status", **{"category_id": category_id}),
            body=maybe_transform(
                {
                    "prompt_ids": prompt_ids,
                    "status": status,
                    "dry_run": dry_run,
                },
                category_update_prompt_status_params.CategoryUpdatePromptStatusParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryUpdatePromptStatusResponse,
        )

    def retrieve_regions(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryRetrieveRegionsResponse:
        """
        Get the regions for a specific category.

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryRetrieveRegionsResponse: Successful Response

        Example:
            ```python
            category = client.organizations.categories.retrieve_regions(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._get(
            path_template("/v1/org/categories/{category_id}/regions", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryRetrieveRegionsResponse,
        )

    def get_citation_categories(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryGetCitationCategoriesResponse:
        """
        Get the citation categories for a category: the built-in buckets plus any custom categories.

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryGetCitationCategoriesResponse: Successful Response

        Example:
            ```python
            citation_categories = client.organizations.categories.get_citation_categories(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return self._get(
            path_template("/v1/org/categories/{category_id}/citation-categories", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryGetCitationCategoriesResponse,
        )


class AsyncCategoriesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCategoriesResourceWithRawResponse:
        return AsyncCategoriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCategoriesResourceWithStreamingResponse:
        return AsyncCategoriesResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        organization_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryListResponse:
        """
        Get categories, one row per (category, organization) pair.

        Super-org members discover all categories regardless of organization_ids, including
        categories with no organization association (organization is null).

        Args:
            organization_ids: Restrict results to one or more organizations the caller belongs to. Repeat the parameter to target multiple orgs (e.g. `?organization_ids=<id1>&organization_ids=<id2>`). Omit to return data from every organization the caller has access to.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryListResponse: Successful Response

        Example:
            ```python
            category = await client.organizations.categories.list()
            ```
        """
        return await self._get(
            "/v1/org/categories",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {"organization_ids": organization_ids}, category_list_params.CategoryListParams
                ),
            ),
            cast_to=CategoryListResponse,
        )

    async def topics(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryTopicsResponse:
        """
        Get the topics for a specific category.

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryTopicsResponse: Successful Response

        Example:
            ```python
            category = await client.organizations.categories.topics(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._get(
            path_template("/v1/org/categories/{category_id}/topics", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryTopicsResponse,
        )

    async def tags(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryTagsResponse:
        """
        Get the tags for a specific category.

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryTagsResponse: Successful Response

        Example:
            ```python
            category = await client.organizations.categories.tags(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._get(
            path_template("/v1/org/categories/{category_id}/tags", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryTagsResponse,
        )

    async def prompts(
        self,
        category_id: str,
        *,
        limit: int | Omit = omit,
        cursor: Optional[str] | Omit = omit,
        order_by: Literal["created_at", "prompt"] | Omit = omit,
        order_dir: Literal["asc", "desc"] | Omit = omit,
        analysis_type: List[Literal["visibility", "sentiment", "accuracy"]] | Omit = omit,
        prompt_type: List[Literal["visibility", "sentiment"]] | Omit = omit,
        status: List[Literal["active", "disabled"]] | Omit = omit,
        topic_id: SequenceNotStr[str] | Omit = omit,
        tag_id: SequenceNotStr[str] | Omit = omit,
        region_id: SequenceNotStr[str] | Omit = omit,
        platform_id: SequenceNotStr[str] | Omit = omit,
        persona_id: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryPromptsResponse:
        """
        Retrieve prompts in a category with optional filtering by type, topic, tag, region, platform, or persona. Supports cursor-based pagination.

        Args:
            category_id: Path parameter.
            limit: Maximum number of prompts to return.
            cursor: Pagination cursor from a previous response.
            order_by: Field used to order prompts.
            order_dir: Sort direction for the selected order field.
            analysis_type: Filter by analysis type (visibility, sentiment, accuracy).
            prompt_type: Deprecated. Use analysis_type instead.
            status: Filter by prompt status. Defaults to `active` only.
            topic_id: Filter by topic IDs.
            tag_id: Filter by tag IDs.
            region_id: Filter by region IDs.
            platform_id: Filter by platform IDs.
            persona_id: Filter by persona IDs.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryPromptsResponse: Successful Response

        Example:
            ```python
            category = await client.organizations.categories.prompts(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                limit=10000,
                order_by="created_at",
                order_dir="desc",
                status=["active"],
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._get(
            path_template("/v1/org/categories/{category_id}/prompts", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "cursor": cursor,
                        "order_by": order_by,
                        "order_dir": order_dir,
                        "analysis_type": analysis_type,
                        "prompt_type": prompt_type,
                        "status": status,
                        "topic_id": topic_id,
                        "tag_id": tag_id,
                        "region_id": region_id,
                        "platform_id": platform_id,
                        "persona_id": persona_id,
                    },
                    category_prompts_params.CategoryPromptsParams,
                ),
            ),
            cast_to=CategoryPromptsResponse,
        )

    async def assets(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryAssetsResponse:
        """
        Get Category Assets

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryAssetsResponse: Successful Response

        Example:
            ```python
            category = await client.organizations.categories.assets(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._get(
            path_template("/v1/org/categories/{category_id}/assets", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryAssetsResponse,
        )

    async def get_category_personas(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryGetCategoryPersonasResponse:
        """
        Get Category Personas

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryGetCategoryPersonasResponse: Successful Response

        Example:
            ```python
            category_personas = await client.organizations.categories.get_category_personas(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._get(
            path_template("/v1/org/categories/{category_id}/personas", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryGetCategoryPersonasResponse,
        )

    async def create_prompts(
        self,
        category_id: str,
        *,
        prompts: Iterable[category_create_prompts_params.Prompt],
        dry_run: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryCreatePromptsResponse:
        """
        Create one or more prompts in a category. Topics and tags are auto-created if referenced by name and not yet existing. Use dry_run to preview without persisting.

        Args:
            category_id: Path parameter.
            prompts: List of prompts to create.
            dry_run: When true, validate and preview changes without persisting them.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryCreatePromptsResponse: Successful Response

        Example:
            ```python
            category = await client.organizations.categories.create_prompts(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                prompts=[
                    {"prompt": "x", "topic": {}, "language": "", "tags": [], "regions": [{}], "platforms": [{}], "personas": []}
                ],
                dry_run=False,
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._post(
            path_template("/v1/org/categories/{category_id}/prompts", **{"category_id": category_id}),
            body=await async_maybe_transform(
                {
                    "prompts": prompts,
                    "dry_run": dry_run,
                },
                category_create_prompts_params.CategoryCreatePromptsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryCreatePromptsResponse,
        )

    async def update_prompts(
        self,
        category_id: str,
        *,
        prompts: Iterable[category_update_prompts_params.Prompt],
        dry_run: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryUpdatePromptsResponse:
        """
        Update one or more existing prompts. Only provided fields are changed. Dimension fields (regions, platforms, personas, tags) replace the full set when provided. Use dry_run to preview without persisting.

        Args:
            category_id: Path parameter.
            prompts: List of prompt updates. Each entry must include an `id` and at least one field to change.
            dry_run: When true, validate and preview changes without persisting them.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryUpdatePromptsResponse: Successful Response

        Example:
            ```python
            category = await client.organizations.categories.update_prompts(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                prompts=[{"id": ""}],
                dry_run=False,
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._patch(
            path_template("/v1/org/categories/{category_id}/prompts", **{"category_id": category_id}),
            body=await async_maybe_transform(
                {
                    "prompts": prompts,
                    "dry_run": dry_run,
                },
                category_update_prompts_params.CategoryUpdatePromptsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryUpdatePromptsResponse,
        )

    async def update_prompt_status(
        self,
        category_id: str,
        *,
        prompt_ids: SequenceNotStr[str],
        status: Literal["active", "disabled", "deleted"],
        dry_run: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryUpdatePromptStatusResponse:
        """
        Bulk-update the status of one or more prompts. Prompts already in the target status are skipped. Use dry_run to preview without persisting.

        Status options:
        - 'active': Prompts will run daily.
        - 'disabled': Prompts will not run moving forward, but historical data is preserved.
        - 'deleted': Prompts are deleted along with historical data

        Args:
            category_id: Path parameter.
            prompt_ids: IDs of the prompts to update.
            status: Target status: 'active', 'disabled', or 'deleted'.
            dry_run: When true, validate and preview changes without persisting them.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryUpdatePromptStatusResponse: Successful Response

        Example:
            ```python
            category = await client.organizations.categories.update_prompt_status(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                prompt_ids=["7c9e6679-7425-40de-944b-e07fc1f90ae7"],
                status="active",
                dry_run=False,
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._patch(
            path_template("/v1/org/categories/{category_id}/prompts/status", **{"category_id": category_id}),
            body=await async_maybe_transform(
                {
                    "prompt_ids": prompt_ids,
                    "status": status,
                    "dry_run": dry_run,
                },
                category_update_prompt_status_params.CategoryUpdatePromptStatusParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryUpdatePromptStatusResponse,
        )

    async def retrieve_regions(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryRetrieveRegionsResponse:
        """
        Get the regions for a specific category.

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryRetrieveRegionsResponse: Successful Response

        Example:
            ```python
            category = await client.organizations.categories.retrieve_regions(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._get(
            path_template("/v1/org/categories/{category_id}/regions", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryRetrieveRegionsResponse,
        )

    async def get_citation_categories(
        self,
        category_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CategoryGetCitationCategoriesResponse:
        """
        Get the citation categories for a category: the built-in buckets plus any custom categories.

        Args:
            category_id: Path parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            CategoryGetCitationCategoriesResponse: Successful Response

        Example:
            ```python
            citation_categories = await client.organizations.categories.get_citation_categories(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if category_id is None or (isinstance(category_id, str) and not category_id):
            raise ValueError(f"Expected a non-empty value for `category_id` but received {category_id!r}")
        return await self._get(
            path_template("/v1/org/categories/{category_id}/citation-categories", **{"category_id": category_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CategoryGetCitationCategoriesResponse,
        )


class CategoriesResourceWithRawResponse:
    def __init__(self, categories: CategoriesResource) -> None:
        self._categories = categories

        self.list = to_raw_response_wrapper(
            categories.list,
        )
        self.topics = to_raw_response_wrapper(
            categories.topics,
        )
        self.tags = to_raw_response_wrapper(
            categories.tags,
        )
        self.prompts = to_raw_response_wrapper(
            categories.prompts,
        )
        self.assets = to_raw_response_wrapper(
            categories.assets,
        )
        self.get_category_personas = to_raw_response_wrapper(
            categories.get_category_personas,
        )
        self.create_prompts = to_raw_response_wrapper(
            categories.create_prompts,
        )
        self.update_prompts = to_raw_response_wrapper(
            categories.update_prompts,
        )
        self.update_prompt_status = to_raw_response_wrapper(
            categories.update_prompt_status,
        )
        self.retrieve_regions = to_raw_response_wrapper(
            categories.retrieve_regions,
        )
        self.get_citation_categories = to_raw_response_wrapper(
            categories.get_citation_categories,
        )


class AsyncCategoriesResourceWithRawResponse:
    def __init__(self, categories: AsyncCategoriesResource) -> None:
        self._categories = categories

        self.list = async_to_raw_response_wrapper(
            categories.list,
        )
        self.topics = async_to_raw_response_wrapper(
            categories.topics,
        )
        self.tags = async_to_raw_response_wrapper(
            categories.tags,
        )
        self.prompts = async_to_raw_response_wrapper(
            categories.prompts,
        )
        self.assets = async_to_raw_response_wrapper(
            categories.assets,
        )
        self.get_category_personas = async_to_raw_response_wrapper(
            categories.get_category_personas,
        )
        self.create_prompts = async_to_raw_response_wrapper(
            categories.create_prompts,
        )
        self.update_prompts = async_to_raw_response_wrapper(
            categories.update_prompts,
        )
        self.update_prompt_status = async_to_raw_response_wrapper(
            categories.update_prompt_status,
        )
        self.retrieve_regions = async_to_raw_response_wrapper(
            categories.retrieve_regions,
        )
        self.get_citation_categories = async_to_raw_response_wrapper(
            categories.get_citation_categories,
        )


class CategoriesResourceWithStreamingResponse:
    def __init__(self, categories: CategoriesResource) -> None:
        self._categories = categories

        self.list = to_streamed_response_wrapper(
            categories.list,
        )
        self.topics = to_streamed_response_wrapper(
            categories.topics,
        )
        self.tags = to_streamed_response_wrapper(
            categories.tags,
        )
        self.prompts = to_streamed_response_wrapper(
            categories.prompts,
        )
        self.assets = to_streamed_response_wrapper(
            categories.assets,
        )
        self.get_category_personas = to_streamed_response_wrapper(
            categories.get_category_personas,
        )
        self.create_prompts = to_streamed_response_wrapper(
            categories.create_prompts,
        )
        self.update_prompts = to_streamed_response_wrapper(
            categories.update_prompts,
        )
        self.update_prompt_status = to_streamed_response_wrapper(
            categories.update_prompt_status,
        )
        self.retrieve_regions = to_streamed_response_wrapper(
            categories.retrieve_regions,
        )
        self.get_citation_categories = to_streamed_response_wrapper(
            categories.get_citation_categories,
        )


class AsyncCategoriesResourceWithStreamingResponse:
    def __init__(self, categories: AsyncCategoriesResource) -> None:
        self._categories = categories

        self.list = async_to_streamed_response_wrapper(
            categories.list,
        )
        self.topics = async_to_streamed_response_wrapper(
            categories.topics,
        )
        self.tags = async_to_streamed_response_wrapper(
            categories.tags,
        )
        self.prompts = async_to_streamed_response_wrapper(
            categories.prompts,
        )
        self.assets = async_to_streamed_response_wrapper(
            categories.assets,
        )
        self.get_category_personas = async_to_streamed_response_wrapper(
            categories.get_category_personas,
        )
        self.create_prompts = async_to_streamed_response_wrapper(
            categories.create_prompts,
        )
        self.update_prompts = async_to_streamed_response_wrapper(
            categories.update_prompts,
        )
        self.update_prompt_status = async_to_streamed_response_wrapper(
            categories.update_prompt_status,
        )
        self.retrieve_regions = async_to_streamed_response_wrapper(
            categories.retrieve_regions,
        )
        self.get_citation_categories = async_to_streamed_response_wrapper(
            categories.get_citation_categories,
        )
