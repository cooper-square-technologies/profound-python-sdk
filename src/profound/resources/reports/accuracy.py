# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

import httpx

from typing import Iterable, List, Optional
from typing_extensions import Literal
from ..._types import SequenceNotStr

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.reports.accuracy_create_overview_response import AccuracyCreateOverviewResponse
from ...types.reports import (
    accuracy_create_overview_params,
    accuracy_create_breakdown_params,
    accuracy_create_citation_analysis_params,
    accuracy_create_topic_ids_params,
    accuracy_create_inaccurate_themes_params,
    accuracy_create_inaccurate_clusters_params,
    accuracy_create_inaccuracy_drivers_params,
    accuracy_create_top_inaccurate_claims_params,
    accuracy_create_claim_breakdown_params,
    accuracy_create_claim_citations_params,
    accuracy_create_cluster_example_runs_params,
    accuracy_create_cluster_verification_pairs_params,
    accuracy_create_factcheck_setup_status_params,
)
from ...types.reports.accuracy_create_breakdown_response import AccuracyCreateBreakdownResponse
from ...types.reports.accuracy_create_citation_analysis_response import AccuracyCreateCitationAnalysisResponse
from ...types.reports.accuracy_create_topic_ids_response import AccuracyCreateTopicIDsResponse
from ...types.reports.accuracy_create_inaccurate_themes_response import AccuracyCreateInaccurateThemesResponse
from ...types.reports.accuracy_create_inaccurate_clusters_response import AccuracyCreateInaccurateClustersResponse
from ...types.reports.accuracy_create_inaccuracy_drivers_response import AccuracyCreateInaccuracyDriversResponse
from ...types.reports.accuracy_create_top_inaccurate_claims_response import AccuracyCreateTopInaccurateClaimsResponse
from ...types.reports.accuracy_create_claim_breakdown_response import AccuracyCreateClaimBreakdownResponse
from ...types.reports.accuracy_create_claim_citations_response import AccuracyCreateClaimCitationsResponse
from ...types.reports.accuracy_create_cluster_example_runs_response import AccuracyCreateClusterExampleRunsResponse
from ...types.reports.accuracy_create_cluster_verification_pairs_response import (
    AccuracyCreateClusterVerificationPairsResponse,
)
from ...types.reports.accuracy_create_factcheck_setup_status_response import AccuracyCreateFactcheckSetupStatusResponse

__all__ = ["AccuracyResource", "AsyncAccuracyResource"]


class AccuracyResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AccuracyResourceWithRawResponse:
        return AccuracyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AccuracyResourceWithStreamingResponse:
        return AccuracyResourceWithStreamingResponse(self)

    def create_overview(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        date_bucket: Optional[str] | Omit = omit,
        group_by: Literal["period", "theme"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateOverviewResponse:
        """
        Accuracy Overview

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            date_bucket: Body parameter.
            group_by: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateOverviewResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_overview(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                group_by="period",
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/overview",
            body=maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "date_bucket": date_bucket,
                    "group_by": group_by,
                },
                accuracy_create_overview_params.AccuracyCreateOverviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateOverviewResponse,
        )

    def create_breakdown(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        breakdown_by: Literal["citation", "platform", "topic", "prompt", "tag", "region", "persona", "theme"]
        | Omit = omit,
        group_by: Optional[List[Literal["platform", "topic", "prompt", "tag", "region", "persona", "theme", "date"]]]
        | Omit = omit,
        date_bucket: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        search_query: Optional[str] | Omit = omit,
        sort_by: Literal["citationShare", "accuracy"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        pagination: Optional[accuracy_create_breakdown_params.Pagination] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateBreakdownResponse:
        """
        Accuracy Breakdown

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            breakdown_by: Body parameter.
            group_by: Body parameter.
            date_bucket: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            search_query: Body parameter.
            sort_by: Body parameter.
            sort_order: Body parameter.
            pagination: Canonical grouped pagination plan for Accuracy Breakdown rows.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateBreakdownResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_breakdown(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                breakdown_by="citation",
                limit=10,
                offset=0,
                sort_by="citationShare",
                sort_order="desc",
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/breakdown",
            body=maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "breakdown_by": breakdown_by,
                    "group_by": group_by,
                    "date_bucket": date_bucket,
                    "limit": limit,
                    "offset": offset,
                    "search_query": search_query,
                    "sort_by": sort_by,
                    "sort_order": sort_order,
                    "pagination": pagination,
                },
                accuracy_create_breakdown_params.AccuracyCreateBreakdownParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateBreakdownResponse,
        )

    def create_citation_analysis(
        self,
        *,
        category_id: str,
        clean_href: str,
        start_date: str,
        end_date: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateCitationAnalysisResponse:
        """
        Accuracy Citation Analysis

        Args:
            category_id: Body parameter.
            clean_href: Body parameter.
            start_date: Body parameter.
            end_date: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateCitationAnalysisResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_citation_analysis(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                clean_href="x",
                start_date="",
                end_date="",
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/citation-analysis",
            body=maybe_transform(
                {
                    "category_id": category_id,
                    "clean_href": clean_href,
                    "start_date": start_date,
                    "end_date": end_date,
                },
                accuracy_create_citation_analysis_params.AccuracyCreateCitationAnalysisParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateCitationAnalysisResponse,
        )

    def create_topic_ids(
        self,
        *,
        category_id: str,
        start_date: str,
        end_date: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateTopicIDsResponse:
        """
        Accuracy Topic Ids

        Args:
            category_id: Body parameter.
            start_date: Body parameter.
            end_date: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateTopicIDsResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_topic_ids(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                start_date="",
                end_date="",
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/topic-ids",
            body=maybe_transform(
                {
                    "category_id": category_id,
                    "start_date": start_date,
                    "end_date": end_date,
                },
                accuracy_create_topic_ids_params.AccuracyCreateTopicIDsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateTopicIDsResponse,
        )

    def create_inaccurate_themes(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        verification_status: Literal["inaccurate", "not_enough_data"] | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        sort_by: Literal["response_share"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        search_query: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateInaccurateThemesResponse:
        """
        Accuracy Inaccurate Themes

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            verification_status: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            sort_by: Body parameter.
            sort_order: Body parameter.
            search_query: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateInaccurateThemesResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_inaccurate_themes(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                verification_status="inaccurate",
                limit=10,
                offset=0,
                sort_by="response_share",
                sort_order="desc",
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/inaccurate-themes",
            body=maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "verification_status": verification_status,
                    "limit": limit,
                    "offset": offset,
                    "sort_by": sort_by,
                    "sort_order": sort_order,
                    "search_query": search_query,
                },
                accuracy_create_inaccurate_themes_params.AccuracyCreateInaccurateThemesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateInaccurateThemesResponse,
        )

    def create_inaccurate_clusters(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        verification_status: Literal["inaccurate", "not_enough_data"] | Omit = omit,
        theme_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        search_query: Optional[str] | Omit = omit,
        include_models: bool | Omit = omit,
        include_citations: bool | Omit = omit,
        include_citation_hostnames: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateInaccurateClustersResponse:
        """
        Accuracy Inaccurate Clusters

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            verification_status: Body parameter.
            theme_id: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            search_query: Body parameter.
            include_models: Body parameter.
            include_citations: Include citation URLs and optional legacy hostnames.
            include_citation_hostnames: Include legacy run-wide citation hostnames. Disable to skip this lookup; cited page URLs remain included.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateInaccurateClustersResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_inaccurate_clusters(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                verification_status="inaccurate",
                limit=5000,
                offset=0,
                include_models=False,
                include_citations=True,
                include_citation_hostnames=True,
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/inaccurate-clusters",
            body=maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "verification_status": verification_status,
                    "theme_id": theme_id,
                    "limit": limit,
                    "offset": offset,
                    "search_query": search_query,
                    "include_models": include_models,
                    "include_citations": include_citations,
                    "include_citation_hostnames": include_citation_hostnames,
                },
                accuracy_create_inaccurate_clusters_params.AccuracyCreateInaccurateClustersParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateInaccurateClustersResponse,
        )

    def create_inaccuracy_drivers(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateInaccuracyDriversResponse:
        """
        Accuracy Inaccuracy Drivers

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            limit: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateInaccuracyDriversResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_inaccuracy_drivers(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                limit=5,
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/inaccuracy-drivers",
            body=maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "limit": limit,
                },
                accuracy_create_inaccuracy_drivers_params.AccuracyCreateInaccuracyDriversParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateInaccuracyDriversResponse,
        )

    def create_top_inaccurate_claims(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateTopInaccurateClaimsResponse:
        """
        Accuracy Top Inaccurate Claims

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            limit: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateTopInaccurateClaimsResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_top_inaccurate_claims(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                limit=5,
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/top-inaccurate-claims",
            body=maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "limit": limit,
                },
                accuracy_create_top_inaccurate_claims_params.AccuracyCreateTopInaccurateClaimsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateTopInaccurateClaimsResponse,
        )

    def create_claim_breakdown(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        cluster_id: str,
        verification_status: Literal["inaccurate", "not_enough_data"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateClaimBreakdownResponse:
        """
        Accuracy Claim Breakdown

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            cluster_id: Body parameter.
            verification_status: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateClaimBreakdownResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_claim_breakdown(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                cluster_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                verification_status="inaccurate",
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/claim-breakdown",
            body=maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "cluster_id": cluster_id,
                    "verification_status": verification_status,
                },
                accuracy_create_claim_breakdown_params.AccuracyCreateClaimBreakdownParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateClaimBreakdownResponse,
        )

    def create_claim_citations(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        cluster_id: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        search_query: Optional[str] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateClaimCitationsResponse:
        """
        Accuracy Claim Citations

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            cluster_id: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            search_query: Body parameter.
            sort_order: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateClaimCitationsResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_claim_citations(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                cluster_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                limit=10,
                offset=0,
                sort_order="desc",
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/claim-citations",
            body=maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "cluster_id": cluster_id,
                    "limit": limit,
                    "offset": offset,
                    "search_query": search_query,
                    "sort_order": sort_order,
                },
                accuracy_create_claim_citations_params.AccuracyCreateClaimCitationsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateClaimCitationsResponse,
        )

    def create_cluster_example_runs(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        cluster_id: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateClusterExampleRunsResponse:
        """
        Accuracy Cluster Example Runs

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            cluster_id: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateClusterExampleRunsResponse: Successful Response

        Example:
            ```python
            cluster_example_runs = client.reports.accuracy.create_cluster_example_runs(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                cluster_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                limit=20,
                offset=0,
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/cluster-example-runs",
            body=maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "cluster_id": cluster_id,
                    "limit": limit,
                    "offset": offset,
                },
                accuracy_create_cluster_example_runs_params.AccuracyCreateClusterExampleRunsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateClusterExampleRunsResponse,
        )

    def create_cluster_verification_pairs(
        self,
        *,
        category_id: str,
        cluster_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateClusterVerificationPairsResponse:
        """
        Accuracy Cluster Verification Pairs

        Args:
            category_id: Category UUID. Access is enforced before the tool runs.
            cluster_id: Claim cluster UUID returned by a FactCheck table.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateClusterVerificationPairsResponse: Successful Response

        Example:
            ```python
            cluster_verification_pairs = client.reports.accuracy.create_cluster_verification_pairs(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                cluster_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/cluster-verification-pairs",
            body=maybe_transform(
                {
                    "category_id": category_id,
                    "cluster_id": cluster_id,
                },
                accuracy_create_cluster_verification_pairs_params.AccuracyCreateClusterVerificationPairsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateClusterVerificationPairsResponse,
        )

    def create_factcheck_setup_status(
        self,
        *,
        category_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateFactcheckSetupStatusResponse:
        """
        Accuracy Factcheck Setup Status

        Args:
            category_id: Category UUID. Access is enforced before the tool runs.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateFactcheckSetupStatusResponse: Successful Response

        Example:
            ```python
            accuracy = client.reports.accuracy.create_factcheck_setup_status(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        return self._post(
            "/v1/reports/accuracy/factcheck-setup-status",
            body=maybe_transform(
                {"category_id": category_id},
                accuracy_create_factcheck_setup_status_params.AccuracyCreateFactcheckSetupStatusParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateFactcheckSetupStatusResponse,
        )


class AsyncAccuracyResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAccuracyResourceWithRawResponse:
        return AsyncAccuracyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAccuracyResourceWithStreamingResponse:
        return AsyncAccuracyResourceWithStreamingResponse(self)

    async def create_overview(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        date_bucket: Optional[str] | Omit = omit,
        group_by: Literal["period", "theme"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateOverviewResponse:
        """
        Accuracy Overview

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            date_bucket: Body parameter.
            group_by: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateOverviewResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_overview(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                group_by="period",
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/overview",
            body=await async_maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "date_bucket": date_bucket,
                    "group_by": group_by,
                },
                accuracy_create_overview_params.AccuracyCreateOverviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateOverviewResponse,
        )

    async def create_breakdown(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        breakdown_by: Literal["citation", "platform", "topic", "prompt", "tag", "region", "persona", "theme"]
        | Omit = omit,
        group_by: Optional[List[Literal["platform", "topic", "prompt", "tag", "region", "persona", "theme", "date"]]]
        | Omit = omit,
        date_bucket: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        search_query: Optional[str] | Omit = omit,
        sort_by: Literal["citationShare", "accuracy"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        pagination: Optional[accuracy_create_breakdown_params.Pagination] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateBreakdownResponse:
        """
        Accuracy Breakdown

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            breakdown_by: Body parameter.
            group_by: Body parameter.
            date_bucket: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            search_query: Body parameter.
            sort_by: Body parameter.
            sort_order: Body parameter.
            pagination: Canonical grouped pagination plan for Accuracy Breakdown rows.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateBreakdownResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_breakdown(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                breakdown_by="citation",
                limit=10,
                offset=0,
                sort_by="citationShare",
                sort_order="desc",
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/breakdown",
            body=await async_maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "breakdown_by": breakdown_by,
                    "group_by": group_by,
                    "date_bucket": date_bucket,
                    "limit": limit,
                    "offset": offset,
                    "search_query": search_query,
                    "sort_by": sort_by,
                    "sort_order": sort_order,
                    "pagination": pagination,
                },
                accuracy_create_breakdown_params.AccuracyCreateBreakdownParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateBreakdownResponse,
        )

    async def create_citation_analysis(
        self,
        *,
        category_id: str,
        clean_href: str,
        start_date: str,
        end_date: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateCitationAnalysisResponse:
        """
        Accuracy Citation Analysis

        Args:
            category_id: Body parameter.
            clean_href: Body parameter.
            start_date: Body parameter.
            end_date: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateCitationAnalysisResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_citation_analysis(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                clean_href="x",
                start_date="",
                end_date="",
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/citation-analysis",
            body=await async_maybe_transform(
                {
                    "category_id": category_id,
                    "clean_href": clean_href,
                    "start_date": start_date,
                    "end_date": end_date,
                },
                accuracy_create_citation_analysis_params.AccuracyCreateCitationAnalysisParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateCitationAnalysisResponse,
        )

    async def create_topic_ids(
        self,
        *,
        category_id: str,
        start_date: str,
        end_date: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateTopicIDsResponse:
        """
        Accuracy Topic Ids

        Args:
            category_id: Body parameter.
            start_date: Body parameter.
            end_date: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateTopicIDsResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_topic_ids(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                start_date="",
                end_date="",
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/topic-ids",
            body=await async_maybe_transform(
                {
                    "category_id": category_id,
                    "start_date": start_date,
                    "end_date": end_date,
                },
                accuracy_create_topic_ids_params.AccuracyCreateTopicIDsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateTopicIDsResponse,
        )

    async def create_inaccurate_themes(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        verification_status: Literal["inaccurate", "not_enough_data"] | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        sort_by: Literal["response_share"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        search_query: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateInaccurateThemesResponse:
        """
        Accuracy Inaccurate Themes

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            verification_status: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            sort_by: Body parameter.
            sort_order: Body parameter.
            search_query: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateInaccurateThemesResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_inaccurate_themes(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                verification_status="inaccurate",
                limit=10,
                offset=0,
                sort_by="response_share",
                sort_order="desc",
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/inaccurate-themes",
            body=await async_maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "verification_status": verification_status,
                    "limit": limit,
                    "offset": offset,
                    "sort_by": sort_by,
                    "sort_order": sort_order,
                    "search_query": search_query,
                },
                accuracy_create_inaccurate_themes_params.AccuracyCreateInaccurateThemesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateInaccurateThemesResponse,
        )

    async def create_inaccurate_clusters(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        verification_status: Literal["inaccurate", "not_enough_data"] | Omit = omit,
        theme_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        search_query: Optional[str] | Omit = omit,
        include_models: bool | Omit = omit,
        include_citations: bool | Omit = omit,
        include_citation_hostnames: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateInaccurateClustersResponse:
        """
        Accuracy Inaccurate Clusters

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            verification_status: Body parameter.
            theme_id: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            search_query: Body parameter.
            include_models: Body parameter.
            include_citations: Include citation URLs and optional legacy hostnames.
            include_citation_hostnames: Include legacy run-wide citation hostnames. Disable to skip this lookup; cited page URLs remain included.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateInaccurateClustersResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_inaccurate_clusters(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                verification_status="inaccurate",
                limit=5000,
                offset=0,
                include_models=False,
                include_citations=True,
                include_citation_hostnames=True,
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/inaccurate-clusters",
            body=await async_maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "verification_status": verification_status,
                    "theme_id": theme_id,
                    "limit": limit,
                    "offset": offset,
                    "search_query": search_query,
                    "include_models": include_models,
                    "include_citations": include_citations,
                    "include_citation_hostnames": include_citation_hostnames,
                },
                accuracy_create_inaccurate_clusters_params.AccuracyCreateInaccurateClustersParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateInaccurateClustersResponse,
        )

    async def create_inaccuracy_drivers(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateInaccuracyDriversResponse:
        """
        Accuracy Inaccuracy Drivers

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            limit: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateInaccuracyDriversResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_inaccuracy_drivers(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                limit=5,
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/inaccuracy-drivers",
            body=await async_maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "limit": limit,
                },
                accuracy_create_inaccuracy_drivers_params.AccuracyCreateInaccuracyDriversParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateInaccuracyDriversResponse,
        )

    async def create_top_inaccurate_claims(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateTopInaccurateClaimsResponse:
        """
        Accuracy Top Inaccurate Claims

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            limit: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateTopInaccurateClaimsResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_top_inaccurate_claims(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                limit=5,
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/top-inaccurate-claims",
            body=await async_maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "limit": limit,
                },
                accuracy_create_top_inaccurate_claims_params.AccuracyCreateTopInaccurateClaimsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateTopInaccurateClaimsResponse,
        )

    async def create_claim_breakdown(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        cluster_id: str,
        verification_status: Literal["inaccurate", "not_enough_data"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateClaimBreakdownResponse:
        """
        Accuracy Claim Breakdown

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            cluster_id: Body parameter.
            verification_status: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateClaimBreakdownResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_claim_breakdown(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                cluster_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                verification_status="inaccurate",
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/claim-breakdown",
            body=await async_maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "cluster_id": cluster_id,
                    "verification_status": verification_status,
                },
                accuracy_create_claim_breakdown_params.AccuracyCreateClaimBreakdownParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateClaimBreakdownResponse,
        )

    async def create_claim_citations(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        cluster_id: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        search_query: Optional[str] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateClaimCitationsResponse:
        """
        Accuracy Claim Citations

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            cluster_id: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            search_query: Body parameter.
            sort_order: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateClaimCitationsResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_claim_citations(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                cluster_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                limit=10,
                offset=0,
                sort_order="desc",
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/claim-citations",
            body=await async_maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "cluster_id": cluster_id,
                    "limit": limit,
                    "offset": offset,
                    "search_query": search_query,
                    "sort_order": sort_order,
                },
                accuracy_create_claim_citations_params.AccuracyCreateClaimCitationsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateClaimCitationsResponse,
        )

    async def create_cluster_example_runs(
        self,
        *,
        citation_categories: Optional[SequenceNotStr[str]] | Omit = omit,
        citation_category_taxonomy: Literal["legacy", "v2"] | Omit = omit,
        citation_category_pairs: Optional[Iterable[Iterable[object]]] | Omit = omit,
        start_date: str,
        end_date: str,
        comparison_start_date: Optional[str] | Omit = omit,
        comparison_end_date: Optional[str] | Omit = omit,
        category_id: str,
        languages: Optional[SequenceNotStr[str]] | Omit = omit,
        topic_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_topic_ids: bool | Omit = omit,
        tag_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tag_filter_type: Literal["all", "any"] | Omit = omit,
        include_no_tag: bool | Omit = omit,
        region_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        platform_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        persona_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include_no_persona: bool | Omit = omit,
        prompt_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        cluster_id: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateClusterExampleRunsResponse:
        """
        Accuracy Cluster Example Runs

        Args:
            citation_categories: Legacy category names or V2 classification/custom names. ORed with citation_category_pairs.
            citation_category_taxonomy: Dataset used for category assignments and filters. V2 leaf group values are JSON [classification, subcategory] pairs.
            citation_category_pairs: V2-only exact [classification, subcategory] selections, ORed with citation_categories. An empty subcategory matches only the leaf with no subcategory under that classification.
            start_date: Body parameter.
            end_date: Body parameter.
            comparison_start_date: Body parameter.
            comparison_end_date: Body parameter.
            category_id: Body parameter.
            languages: Body parameter.
            topic_ids: Body parameter.
            exclude_topic_ids: Body parameter.
            tag_ids: Body parameter.
            tag_filter_type: Body parameter.
            include_no_tag: Body parameter.
            region_ids: Body parameter.
            platform_ids: Body parameter.
            persona_ids: Body parameter.
            include_no_persona: Body parameter.
            prompt_ids: Body parameter.
            cluster_id: Body parameter.
            limit: Body parameter.
            offset: Body parameter.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateClusterExampleRunsResponse: Successful Response

        Example:
            ```python
            cluster_example_runs = await client.reports.accuracy.create_cluster_example_runs(
                citation_category_taxonomy="legacy",
                start_date="",
                end_date="",
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                exclude_topic_ids=False,
                tag_filter_type="any",
                include_no_tag=True,
                include_no_persona=True,
                cluster_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                limit=20,
                offset=0,
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/cluster-example-runs",
            body=await async_maybe_transform(
                {
                    "citation_categories": citation_categories,
                    "citation_category_taxonomy": citation_category_taxonomy,
                    "citation_category_pairs": citation_category_pairs,
                    "start_date": start_date,
                    "end_date": end_date,
                    "comparison_start_date": comparison_start_date,
                    "comparison_end_date": comparison_end_date,
                    "category_id": category_id,
                    "languages": languages,
                    "topic_ids": topic_ids,
                    "exclude_topic_ids": exclude_topic_ids,
                    "tag_ids": tag_ids,
                    "tag_filter_type": tag_filter_type,
                    "include_no_tag": include_no_tag,
                    "region_ids": region_ids,
                    "platform_ids": platform_ids,
                    "persona_ids": persona_ids,
                    "include_no_persona": include_no_persona,
                    "prompt_ids": prompt_ids,
                    "cluster_id": cluster_id,
                    "limit": limit,
                    "offset": offset,
                },
                accuracy_create_cluster_example_runs_params.AccuracyCreateClusterExampleRunsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateClusterExampleRunsResponse,
        )

    async def create_cluster_verification_pairs(
        self,
        *,
        category_id: str,
        cluster_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateClusterVerificationPairsResponse:
        """
        Accuracy Cluster Verification Pairs

        Args:
            category_id: Category UUID. Access is enforced before the tool runs.
            cluster_id: Claim cluster UUID returned by a FactCheck table.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateClusterVerificationPairsResponse: Successful Response

        Example:
            ```python
            cluster_verification_pairs = await client.reports.accuracy.create_cluster_verification_pairs(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                cluster_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/cluster-verification-pairs",
            body=await async_maybe_transform(
                {
                    "category_id": category_id,
                    "cluster_id": cluster_id,
                },
                accuracy_create_cluster_verification_pairs_params.AccuracyCreateClusterVerificationPairsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateClusterVerificationPairsResponse,
        )

    async def create_factcheck_setup_status(
        self,
        *,
        category_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AccuracyCreateFactcheckSetupStatusResponse:
        """
        Accuracy Factcheck Setup Status

        Args:
            category_id: Category UUID. Access is enforced before the tool runs.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            AccuracyCreateFactcheckSetupStatusResponse: Successful Response

        Example:
            ```python
            accuracy = await client.reports.accuracy.create_factcheck_setup_status(
                category_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        return await self._post(
            "/v1/reports/accuracy/factcheck-setup-status",
            body=await async_maybe_transform(
                {"category_id": category_id},
                accuracy_create_factcheck_setup_status_params.AccuracyCreateFactcheckSetupStatusParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AccuracyCreateFactcheckSetupStatusResponse,
        )


class AccuracyResourceWithRawResponse:
    def __init__(self, accuracy: AccuracyResource) -> None:
        self._accuracy = accuracy

        self.create_overview = to_raw_response_wrapper(
            accuracy.create_overview,
        )
        self.create_breakdown = to_raw_response_wrapper(
            accuracy.create_breakdown,
        )
        self.create_citation_analysis = to_raw_response_wrapper(
            accuracy.create_citation_analysis,
        )
        self.create_topic_ids = to_raw_response_wrapper(
            accuracy.create_topic_ids,
        )
        self.create_inaccurate_themes = to_raw_response_wrapper(
            accuracy.create_inaccurate_themes,
        )
        self.create_inaccurate_clusters = to_raw_response_wrapper(
            accuracy.create_inaccurate_clusters,
        )
        self.create_inaccuracy_drivers = to_raw_response_wrapper(
            accuracy.create_inaccuracy_drivers,
        )
        self.create_top_inaccurate_claims = to_raw_response_wrapper(
            accuracy.create_top_inaccurate_claims,
        )
        self.create_claim_breakdown = to_raw_response_wrapper(
            accuracy.create_claim_breakdown,
        )
        self.create_claim_citations = to_raw_response_wrapper(
            accuracy.create_claim_citations,
        )
        self.create_cluster_example_runs = to_raw_response_wrapper(
            accuracy.create_cluster_example_runs,
        )
        self.create_cluster_verification_pairs = to_raw_response_wrapper(
            accuracy.create_cluster_verification_pairs,
        )
        self.create_factcheck_setup_status = to_raw_response_wrapper(
            accuracy.create_factcheck_setup_status,
        )


class AsyncAccuracyResourceWithRawResponse:
    def __init__(self, accuracy: AsyncAccuracyResource) -> None:
        self._accuracy = accuracy

        self.create_overview = async_to_raw_response_wrapper(
            accuracy.create_overview,
        )
        self.create_breakdown = async_to_raw_response_wrapper(
            accuracy.create_breakdown,
        )
        self.create_citation_analysis = async_to_raw_response_wrapper(
            accuracy.create_citation_analysis,
        )
        self.create_topic_ids = async_to_raw_response_wrapper(
            accuracy.create_topic_ids,
        )
        self.create_inaccurate_themes = async_to_raw_response_wrapper(
            accuracy.create_inaccurate_themes,
        )
        self.create_inaccurate_clusters = async_to_raw_response_wrapper(
            accuracy.create_inaccurate_clusters,
        )
        self.create_inaccuracy_drivers = async_to_raw_response_wrapper(
            accuracy.create_inaccuracy_drivers,
        )
        self.create_top_inaccurate_claims = async_to_raw_response_wrapper(
            accuracy.create_top_inaccurate_claims,
        )
        self.create_claim_breakdown = async_to_raw_response_wrapper(
            accuracy.create_claim_breakdown,
        )
        self.create_claim_citations = async_to_raw_response_wrapper(
            accuracy.create_claim_citations,
        )
        self.create_cluster_example_runs = async_to_raw_response_wrapper(
            accuracy.create_cluster_example_runs,
        )
        self.create_cluster_verification_pairs = async_to_raw_response_wrapper(
            accuracy.create_cluster_verification_pairs,
        )
        self.create_factcheck_setup_status = async_to_raw_response_wrapper(
            accuracy.create_factcheck_setup_status,
        )


class AccuracyResourceWithStreamingResponse:
    def __init__(self, accuracy: AccuracyResource) -> None:
        self._accuracy = accuracy

        self.create_overview = to_streamed_response_wrapper(
            accuracy.create_overview,
        )
        self.create_breakdown = to_streamed_response_wrapper(
            accuracy.create_breakdown,
        )
        self.create_citation_analysis = to_streamed_response_wrapper(
            accuracy.create_citation_analysis,
        )
        self.create_topic_ids = to_streamed_response_wrapper(
            accuracy.create_topic_ids,
        )
        self.create_inaccurate_themes = to_streamed_response_wrapper(
            accuracy.create_inaccurate_themes,
        )
        self.create_inaccurate_clusters = to_streamed_response_wrapper(
            accuracy.create_inaccurate_clusters,
        )
        self.create_inaccuracy_drivers = to_streamed_response_wrapper(
            accuracy.create_inaccuracy_drivers,
        )
        self.create_top_inaccurate_claims = to_streamed_response_wrapper(
            accuracy.create_top_inaccurate_claims,
        )
        self.create_claim_breakdown = to_streamed_response_wrapper(
            accuracy.create_claim_breakdown,
        )
        self.create_claim_citations = to_streamed_response_wrapper(
            accuracy.create_claim_citations,
        )
        self.create_cluster_example_runs = to_streamed_response_wrapper(
            accuracy.create_cluster_example_runs,
        )
        self.create_cluster_verification_pairs = to_streamed_response_wrapper(
            accuracy.create_cluster_verification_pairs,
        )
        self.create_factcheck_setup_status = to_streamed_response_wrapper(
            accuracy.create_factcheck_setup_status,
        )


class AsyncAccuracyResourceWithStreamingResponse:
    def __init__(self, accuracy: AsyncAccuracyResource) -> None:
        self._accuracy = accuracy

        self.create_overview = async_to_streamed_response_wrapper(
            accuracy.create_overview,
        )
        self.create_breakdown = async_to_streamed_response_wrapper(
            accuracy.create_breakdown,
        )
        self.create_citation_analysis = async_to_streamed_response_wrapper(
            accuracy.create_citation_analysis,
        )
        self.create_topic_ids = async_to_streamed_response_wrapper(
            accuracy.create_topic_ids,
        )
        self.create_inaccurate_themes = async_to_streamed_response_wrapper(
            accuracy.create_inaccurate_themes,
        )
        self.create_inaccurate_clusters = async_to_streamed_response_wrapper(
            accuracy.create_inaccurate_clusters,
        )
        self.create_inaccuracy_drivers = async_to_streamed_response_wrapper(
            accuracy.create_inaccuracy_drivers,
        )
        self.create_top_inaccurate_claims = async_to_streamed_response_wrapper(
            accuracy.create_top_inaccurate_claims,
        )
        self.create_claim_breakdown = async_to_streamed_response_wrapper(
            accuracy.create_claim_breakdown,
        )
        self.create_claim_citations = async_to_streamed_response_wrapper(
            accuracy.create_claim_citations,
        )
        self.create_cluster_example_runs = async_to_streamed_response_wrapper(
            accuracy.create_cluster_example_runs,
        )
        self.create_cluster_verification_pairs = async_to_streamed_response_wrapper(
            accuracy.create_cluster_verification_pairs,
        )
        self.create_factcheck_setup_status = async_to_streamed_response_wrapper(
            accuracy.create_factcheck_setup_status,
        )
