# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

import httpx

from typing import List, Union
from datetime import date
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
from ...types.prompt_volumes.intent_on_the_fly_response import IntentOnTheFlyResponse
from ...types.prompt_volumes import intent_on_the_fly_params

__all__ = ["IntentsResource", "AsyncIntentsResource"]


class IntentsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> IntentsResourceWithRawResponse:
        return IntentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IntentsResourceWithStreamingResponse:
        return IntentsResourceWithStreamingResponse(self)

    def on_the_fly(
        self,
        *,
        matching_type: Literal["exact_match", "phrase_match"],
        start_date: Union[str, date],
        end_date: Union[str, date],
        regions: SequenceNotStr[str] | Omit = omit,
        platforms: List[Literal["chatgpt.com", "gemini.google.com", "perplexity.ai"]] | Omit = omit,
        keyword: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> IntentOnTheFlyResponse:
        """
        Intent shares for one keyword across the requested cohort weeks.

        Shares are fractions from 0 to 1. Cohorts with two or fewer matching users
        are omitted for privacy. Doesn't use the daily keyword allowance.

        Args:
            matching_type: phrase_match: all tokens anywhere in the prompt. exact_match: tokens plus the normalized keyword as a contiguous substring. Thai, Japanese and Chinese words, which have no spaces, always match as contiguous character sequences; under phrase_match, a keyword typed without spaces behaves like exact_match, and only space-separated words may appear in any order.
            start_date: Inclusive first event week (YYYY-MM-DD). Must not be after end_date.
            end_date: Inclusive last event week (YYYY-MM-DD). Must not be before start_date.
            regions: ISO 3166-1 alpha-3 country codes (e.g. USA). Omit to include every region.
            platforms: Platforms to restrict to. Omit to include every platform.
            keyword: Keyword or phrase whose matching conversations are classified by intent. One keyword per call.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            IntentOnTheFlyResponse: Successful Response

        Example:
            ```python
            intent = client.prompt_volumes.intents.on_the_fly(
                matching_type="exact_match",
                start_date="2024-01-01",
                end_date="2024-01-01",
                keyword="x",
            )
            ```
        """
        return self._post(
            "/v2/prompt-volumes/intents/on-the-fly",
            body=maybe_transform(
                {
                    "matching_type": matching_type,
                    "start_date": start_date,
                    "end_date": end_date,
                    "regions": regions,
                    "platforms": platforms,
                    "keyword": keyword,
                },
                intent_on_the_fly_params.IntentOnTheFlyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=IntentOnTheFlyResponse,
        )


class AsyncIntentsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncIntentsResourceWithRawResponse:
        return AsyncIntentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIntentsResourceWithStreamingResponse:
        return AsyncIntentsResourceWithStreamingResponse(self)

    async def on_the_fly(
        self,
        *,
        matching_type: Literal["exact_match", "phrase_match"],
        start_date: Union[str, date],
        end_date: Union[str, date],
        regions: SequenceNotStr[str] | Omit = omit,
        platforms: List[Literal["chatgpt.com", "gemini.google.com", "perplexity.ai"]] | Omit = omit,
        keyword: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> IntentOnTheFlyResponse:
        """
        Intent shares for one keyword across the requested cohort weeks.

        Shares are fractions from 0 to 1. Cohorts with two or fewer matching users
        are omitted for privacy. Doesn't use the daily keyword allowance.

        Args:
            matching_type: phrase_match: all tokens anywhere in the prompt. exact_match: tokens plus the normalized keyword as a contiguous substring. Thai, Japanese and Chinese words, which have no spaces, always match as contiguous character sequences; under phrase_match, a keyword typed without spaces behaves like exact_match, and only space-separated words may appear in any order.
            start_date: Inclusive first event week (YYYY-MM-DD). Must not be after end_date.
            end_date: Inclusive last event week (YYYY-MM-DD). Must not be before start_date.
            regions: ISO 3166-1 alpha-3 country codes (e.g. USA). Omit to include every region.
            platforms: Platforms to restrict to. Omit to include every platform.
            keyword: Keyword or phrase whose matching conversations are classified by intent. One keyword per call.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            IntentOnTheFlyResponse: Successful Response

        Example:
            ```python
            intent = await client.prompt_volumes.intents.on_the_fly(
                matching_type="exact_match",
                start_date="2024-01-01",
                end_date="2024-01-01",
                keyword="x",
            )
            ```
        """
        return await self._post(
            "/v2/prompt-volumes/intents/on-the-fly",
            body=await async_maybe_transform(
                {
                    "matching_type": matching_type,
                    "start_date": start_date,
                    "end_date": end_date,
                    "regions": regions,
                    "platforms": platforms,
                    "keyword": keyword,
                },
                intent_on_the_fly_params.IntentOnTheFlyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=IntentOnTheFlyResponse,
        )


class IntentsResourceWithRawResponse:
    def __init__(self, intents: IntentsResource) -> None:
        self._intents = intents

        self.on_the_fly = to_raw_response_wrapper(
            intents.on_the_fly,
        )


class AsyncIntentsResourceWithRawResponse:
    def __init__(self, intents: AsyncIntentsResource) -> None:
        self._intents = intents

        self.on_the_fly = async_to_raw_response_wrapper(
            intents.on_the_fly,
        )


class IntentsResourceWithStreamingResponse:
    def __init__(self, intents: IntentsResource) -> None:
        self._intents = intents

        self.on_the_fly = to_streamed_response_wrapper(
            intents.on_the_fly,
        )


class AsyncIntentsResourceWithStreamingResponse:
    def __init__(self, intents: AsyncIntentsResource) -> None:
        self._intents = intents

        self.on_the_fly = async_to_streamed_response_wrapper(
            intents.on_the_fly,
        )
