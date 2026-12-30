# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

import httpx

from typing import Optional
from typing_extensions import Literal

from .._types import Body, Omit, Query, Headers, NotGiven, NoneType, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.document_create_response import DocumentCreateResponse
from ..types import (
    document_create_params,
    document_list_params,
    document_retrieve_params,
    document_update_params,
    document_delete_params,
    document_replace_content_params,
)
from ..types.document_list_response import DocumentListResponse
from ..types.document_retrieve_response import DocumentRetrieveResponse
from ..types.document_update_response import DocumentUpdateResponse
from ..types.document_replace_content_response import DocumentReplaceContentResponse

__all__ = ["DocumentsResource", "AsyncDocumentsResource"]


class DocumentsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> DocumentsResourceWithRawResponse:
        return DocumentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DocumentsResourceWithStreamingResponse:
        return DocumentsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        id: str,
        organization_id: str,
        name: str,
        content_markdown: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentCreateResponse:
        """
        Create a document with markdown content.

        You choose the document's `id`, and you must be a member of `organization_id`.
        Repeating a request with the same `id` is safe: it returns the existing document
        unchanged, also with a `201`, so a `201` does not confirm that a new document was
        created.

        New documents are visible only to their creator. To share one, open it in the
        Profound app with the `url` in the response.

        Args:
            id: ID for the new document, chosen by you. Creation is idempotent on this ID: repeating a request with the same ID returns the existing document instead of creating a second one, so a retry after a network error is safe.
            organization_id: ID of the organization that will own the document. Required — Profound API keys are user-scoped, so the owning organization must be chosen explicitly. The caller must be a member of this organization.
            name: Title for the document. Must be non-empty.
            content_markdown: Initial document body as markdown. Must be non-empty. Rendered into the collaborative editor, so the result is real editable content, not a stored blob.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentCreateResponse: Successful Response

        Example:
            ```python
            document = client.documents.create(
                id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                name="x",
                content_markdown="x",
            )
            ```
        """
        return self._post(
            "/v1/documents",
            body=maybe_transform(
                {
                    "id": id,
                    "organization_id": organization_id,
                    "name": name,
                    "content_markdown": content_markdown,
                },
                document_create_params.DocumentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=DocumentCreateResponse,
        )

    def list(
        self,
        *,
        organization_id: str,
        limit: int | Omit = omit,
        next_cursor: Optional[str] | Omit = omit,
        q: Optional[str] | Omit = omit,
        sort: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentListResponse:
        """
        List the documents you can access in an organization, most recently modified first.

        To get every document, follow `pagination.next_cursor` until it is `null`. A page
        can be short or empty while later pages still have documents. A document modified
        while you are paging can appear twice or, rarely, be skipped. The response does not
        include a total count.

        Args:
            organization_id: ID of the organization whose documents to list. You must be a member of it.
            limit: Maximum number of documents to return. Default is 20, maximum is 50. Ignored when you send `next_cursor`, which keeps the original page size.
            next_cursor: Token from the previous response's `pagination.next_cursor`. Omit it to get the first page. It keeps the `limit` and `q` of the first request, and expires 1 hour after it was issued. An expired or invalid token returns a `422`.
            q: Return only documents whose name contains this text, ignoring case. Does not search document content. Ignored when you send `next_cursor`, which keeps the original filter.
            sort: `recency` is the only accepted value. Documents are always sorted by most recently modified first.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentListResponse: Successful Response

        Example:
            ```python
            documents = client.documents.list(
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                limit=20,
            )
            ```
        """
        return self._get(
            "/v1/documents",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {
                        "organization_id": organization_id,
                        "limit": limit,
                        "next_cursor": next_cursor,
                        "q": q,
                        "sort": sort,
                    },
                    document_list_params.DocumentListParams,
                ),
            ),
            cast_to=DocumentListResponse,
        )

    def retrieve(
        self,
        document_id: str,
        *,
        organization_id: str,
        include_tabs: bool | Omit = omit,
        include_comments: bool | Omit = omit,
        preview: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentRetrieveResponse:
        """
        Read a document's content, tabs, comments, and metadata.

        You can read any document you can access in the Profound app. By default, the
        response is a preview with long text cut short. Pass `preview=false` to get the
        full text and the `version_hash`.

        Args:
            document_id: ID of the document.
            organization_id: ID of the organization that owns the document. You must be a member of it.
            include_tabs: Include the document's other tabs. When `false`, `additional_tabs` is omitted from the response.
            include_comments: Include the document's comments. When `false`, `comments` is omitted from the response.
            preview: Cut `content_markdown` and each tab's text to 2,000 bytes, set `content_truncated` if anything was cut, and omit `version_hash`. Pass `false` to get the full text and the hash, for example before you replace the content.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentRetrieveResponse: Successful Response

        Example:
            ```python
            document = client.documents.retrieve(
                document_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                include_tabs=True,
                include_comments=True,
                preview=True,
            )
            ```
        """
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return self._get(
            path_template("/v1/documents/{document_id}", **{"document_id": document_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {
                        "organization_id": organization_id,
                        "include_tabs": include_tabs,
                        "include_comments": include_comments,
                        "preview": preview,
                    },
                    document_retrieve_params.DocumentRetrieveParams,
                ),
            ),
            cast_to=DocumentRetrieveResponse,
        )

    def update(
        self,
        document_id: str,
        *,
        organization_id: str,
        name: Optional[str] | Omit = omit,
        visibility: Optional[Literal["invited_only", "organization"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentUpdateResponse:
        """
        Rename a document, change who can see it, or both.

        Renaming permanently locks the title, and changing visibility can change who has
        access. Check the `name` and `visibility` field descriptions before you use them.

        Renaming needs edit access. Only the creator can change visibility. You can update a
        document created through this API or one you created yourself, but not one that is
        only shared with you.

        Args:
            document_id: ID of the document.
            organization_id: ID of the organization that owns the document. Required — Profound API keys are user-scoped, so the owning organization must be named explicitly. The caller must be a member of this organization.
            name: New title for the document. Renaming sets a permanent lock: once a document is renamed through this route, its title stops following the first heading of its content, for the rest of the document's life, and no route can undo the lock. Omit to leave the title as it is.
            visibility: New sharing scope: `invited_only` for only the people invited to the document, or `organization` for everyone in the owning organization. Only the document's creator can change this; omit to leave sharing as it is. Three things worth knowing before you set it: `organization` visibility grants view only — there is no value here that grants the organization edit access. Setting `invited_only` removes the organization's access entirely. And re-asserting `organization` on a document whose organization grant is already `edit` silently downgrades the whole organization to view — upstream replays the access sync whenever this field is sent, and that sync always upserts view, even when the value you sent matches the one already stored.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentUpdateResponse: Successful Response

        Example:
            ```python
            document = client.documents.update(
                document_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return self._patch(
            path_template("/v1/documents/{document_id}", **{"document_id": document_id}),
            body=maybe_transform(
                {
                    "organization_id": organization_id,
                    "name": name,
                    "visibility": visibility,
                },
                document_update_params.DocumentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=DocumentUpdateResponse,
        )

    def delete(
        self,
        document_id: str,
        *,
        organization_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Delete a document created through this integration.

        Deleting is creator-only. A document created in the Profound app can't be deleted
        here, even by the person who owns it. The delete is soft, but there is no restore
        through any API, so treat it as final.

        - `404`: the document is not visible to you. It never existed, was already deleted,
          or you don't have access to it. Deleting the same document twice returns a `404`,
          not a second 204.
        - `403`: the document is visible to you, but you can't delete it here. The message
          says why.

        Args:
            document_id: ID of the document.
            organization_id: ID of the organization that owns the document. You must be a member of it.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Successful Response

        Example:
            ```python
            client.documents.delete(
                document_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v1/documents/{document_id}", **{"document_id": document_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {"organization_id": organization_id}, document_delete_params.DocumentDeleteParams
                ),
            ),
            cast_to=NoneType,
        )

    def replace_content(
        self,
        document_id: str,
        *,
        organization_id: str,
        content_markdown: str,
        skip_title_sync: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentReplaceContentResponse:
        """
        Replace a document's entire body with new markdown.

        Send the complete text every time. An empty `content_markdown` clears the document.

        Every call also:

        - Deletes every tab except the default one, and clears the comments on **all** tabs.
        - Renames the document to match the first heading in the new content, unless
          `skip_title_sync` is `true`.

        The last write wins. There is no version check, and sending a `working_version_hash`
        returns a `400`.

        You can replace a document created through this API or one you created yourself, but
        not one that is only shared with you.

        Args:
            document_id: ID of the document.
            organization_id: ID of the organization that owns the document. Required — Profound API keys are user-scoped, so the owning organization must be chosen explicitly. The caller must be a member of this organization.
            content_markdown: New markdown body for the document, replacing everything it held before. An empty string is valid and clears the document — nothing else warns you before that happens, so treat sending one as deliberate. Whole-body replace only: send the complete new text, not just the part that changed. Capped at 1,000,000 bytes; the upstream router separately caps the entire request at 2 MiB, so a body near this cap can still be refused in transit rather than by this field.
            skip_title_sync: Off by default, matching the Profound app: the document's title follows the new content's first heading, so a replace silently renames the document whenever that heading differs from the current title. Set true to keep the current title regardless of what the new content's first heading says.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentReplaceContentResponse: Successful Response

        Example:
            ```python
            document = client.documents.replace_content(
                document_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                content_markdown="",
                skip_title_sync=False,
            )
            ```
        """
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return self._post(
            path_template("/v1/documents/{document_id}/content", **{"document_id": document_id}),
            body=maybe_transform(
                {
                    "organization_id": organization_id,
                    "content_markdown": content_markdown,
                    "skip_title_sync": skip_title_sync,
                },
                document_replace_content_params.DocumentReplaceContentParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=DocumentReplaceContentResponse,
        )


class AsyncDocumentsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncDocumentsResourceWithRawResponse:
        return AsyncDocumentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDocumentsResourceWithStreamingResponse:
        return AsyncDocumentsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        id: str,
        organization_id: str,
        name: str,
        content_markdown: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentCreateResponse:
        """
        Create a document with markdown content.

        You choose the document's `id`, and you must be a member of `organization_id`.
        Repeating a request with the same `id` is safe: it returns the existing document
        unchanged, also with a `201`, so a `201` does not confirm that a new document was
        created.

        New documents are visible only to their creator. To share one, open it in the
        Profound app with the `url` in the response.

        Args:
            id: ID for the new document, chosen by you. Creation is idempotent on this ID: repeating a request with the same ID returns the existing document instead of creating a second one, so a retry after a network error is safe.
            organization_id: ID of the organization that will own the document. Required — Profound API keys are user-scoped, so the owning organization must be chosen explicitly. The caller must be a member of this organization.
            name: Title for the document. Must be non-empty.
            content_markdown: Initial document body as markdown. Must be non-empty. Rendered into the collaborative editor, so the result is real editable content, not a stored blob.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentCreateResponse: Successful Response

        Example:
            ```python
            document = await client.documents.create(
                id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                name="x",
                content_markdown="x",
            )
            ```
        """
        return await self._post(
            "/v1/documents",
            body=await async_maybe_transform(
                {
                    "id": id,
                    "organization_id": organization_id,
                    "name": name,
                    "content_markdown": content_markdown,
                },
                document_create_params.DocumentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=DocumentCreateResponse,
        )

    async def list(
        self,
        *,
        organization_id: str,
        limit: int | Omit = omit,
        next_cursor: Optional[str] | Omit = omit,
        q: Optional[str] | Omit = omit,
        sort: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentListResponse:
        """
        List the documents you can access in an organization, most recently modified first.

        To get every document, follow `pagination.next_cursor` until it is `null`. A page
        can be short or empty while later pages still have documents. A document modified
        while you are paging can appear twice or, rarely, be skipped. The response does not
        include a total count.

        Args:
            organization_id: ID of the organization whose documents to list. You must be a member of it.
            limit: Maximum number of documents to return. Default is 20, maximum is 50. Ignored when you send `next_cursor`, which keeps the original page size.
            next_cursor: Token from the previous response's `pagination.next_cursor`. Omit it to get the first page. It keeps the `limit` and `q` of the first request, and expires 1 hour after it was issued. An expired or invalid token returns a `422`.
            q: Return only documents whose name contains this text, ignoring case. Does not search document content. Ignored when you send `next_cursor`, which keeps the original filter.
            sort: `recency` is the only accepted value. Documents are always sorted by most recently modified first.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentListResponse: Successful Response

        Example:
            ```python
            documents = await client.documents.list(
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                limit=20,
            )
            ```
        """
        return await self._get(
            "/v1/documents",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {
                        "organization_id": organization_id,
                        "limit": limit,
                        "next_cursor": next_cursor,
                        "q": q,
                        "sort": sort,
                    },
                    document_list_params.DocumentListParams,
                ),
            ),
            cast_to=DocumentListResponse,
        )

    async def retrieve(
        self,
        document_id: str,
        *,
        organization_id: str,
        include_tabs: bool | Omit = omit,
        include_comments: bool | Omit = omit,
        preview: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentRetrieveResponse:
        """
        Read a document's content, tabs, comments, and metadata.

        You can read any document you can access in the Profound app. By default, the
        response is a preview with long text cut short. Pass `preview=false` to get the
        full text and the `version_hash`.

        Args:
            document_id: ID of the document.
            organization_id: ID of the organization that owns the document. You must be a member of it.
            include_tabs: Include the document's other tabs. When `false`, `additional_tabs` is omitted from the response.
            include_comments: Include the document's comments. When `false`, `comments` is omitted from the response.
            preview: Cut `content_markdown` and each tab's text to 2,000 bytes, set `content_truncated` if anything was cut, and omit `version_hash`. Pass `false` to get the full text and the hash, for example before you replace the content.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentRetrieveResponse: Successful Response

        Example:
            ```python
            document = await client.documents.retrieve(
                document_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                include_tabs=True,
                include_comments=True,
                preview=True,
            )
            ```
        """
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return await self._get(
            path_template("/v1/documents/{document_id}", **{"document_id": document_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {
                        "organization_id": organization_id,
                        "include_tabs": include_tabs,
                        "include_comments": include_comments,
                        "preview": preview,
                    },
                    document_retrieve_params.DocumentRetrieveParams,
                ),
            ),
            cast_to=DocumentRetrieveResponse,
        )

    async def update(
        self,
        document_id: str,
        *,
        organization_id: str,
        name: Optional[str] | Omit = omit,
        visibility: Optional[Literal["invited_only", "organization"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentUpdateResponse:
        """
        Rename a document, change who can see it, or both.

        Renaming permanently locks the title, and changing visibility can change who has
        access. Check the `name` and `visibility` field descriptions before you use them.

        Renaming needs edit access. Only the creator can change visibility. You can update a
        document created through this API or one you created yourself, but not one that is
        only shared with you.

        Args:
            document_id: ID of the document.
            organization_id: ID of the organization that owns the document. Required — Profound API keys are user-scoped, so the owning organization must be named explicitly. The caller must be a member of this organization.
            name: New title for the document. Renaming sets a permanent lock: once a document is renamed through this route, its title stops following the first heading of its content, for the rest of the document's life, and no route can undo the lock. Omit to leave the title as it is.
            visibility: New sharing scope: `invited_only` for only the people invited to the document, or `organization` for everyone in the owning organization. Only the document's creator can change this; omit to leave sharing as it is. Three things worth knowing before you set it: `organization` visibility grants view only — there is no value here that grants the organization edit access. Setting `invited_only` removes the organization's access entirely. And re-asserting `organization` on a document whose organization grant is already `edit` silently downgrades the whole organization to view — upstream replays the access sync whenever this field is sent, and that sync always upserts view, even when the value you sent matches the one already stored.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentUpdateResponse: Successful Response

        Example:
            ```python
            document = await client.documents.update(
                document_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return await self._patch(
            path_template("/v1/documents/{document_id}", **{"document_id": document_id}),
            body=await async_maybe_transform(
                {
                    "organization_id": organization_id,
                    "name": name,
                    "visibility": visibility,
                },
                document_update_params.DocumentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=DocumentUpdateResponse,
        )

    async def delete(
        self,
        document_id: str,
        *,
        organization_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Delete a document created through this integration.

        Deleting is creator-only. A document created in the Profound app can't be deleted
        here, even by the person who owns it. The delete is soft, but there is no restore
        through any API, so treat it as final.

        - `404`: the document is not visible to you. It never existed, was already deleted,
          or you don't have access to it. Deleting the same document twice returns a `404`,
          not a second 204.
        - `403`: the document is visible to you, but you can't delete it here. The message
          says why.

        Args:
            document_id: ID of the document.
            organization_id: ID of the organization that owns the document. You must be a member of it.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            Successful Response

        Example:
            ```python
            await client.documents.delete(
                document_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            )
            ```
        """
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v1/documents/{document_id}", **{"document_id": document_id}),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {"organization_id": organization_id}, document_delete_params.DocumentDeleteParams
                ),
            ),
            cast_to=NoneType,
        )

    async def replace_content(
        self,
        document_id: str,
        *,
        organization_id: str,
        content_markdown: str,
        skip_title_sync: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> DocumentReplaceContentResponse:
        """
        Replace a document's entire body with new markdown.

        Send the complete text every time. An empty `content_markdown` clears the document.

        Every call also:

        - Deletes every tab except the default one, and clears the comments on **all** tabs.
        - Renames the document to match the first heading in the new content, unless
          `skip_title_sync` is `true`.

        The last write wins. There is no version check, and sending a `working_version_hash`
        returns a `400`.

        You can replace a document created through this API or one you created yourself, but
        not one that is only shared with you.

        Args:
            document_id: ID of the document.
            organization_id: ID of the organization that owns the document. Required — Profound API keys are user-scoped, so the owning organization must be chosen explicitly. The caller must be a member of this organization.
            content_markdown: New markdown body for the document, replacing everything it held before. An empty string is valid and clears the document — nothing else warns you before that happens, so treat sending one as deliberate. Whole-body replace only: send the complete new text, not just the part that changed. Capped at 1,000,000 bytes; the upstream router separately caps the entire request at 2 MiB, so a body near this cap can still be refused in transit rather than by this field.
            skip_title_sync: Off by default, matching the Profound app: the document's title follows the new content's first heading, so a replace silently renames the document whenever that heading differs from the current title. Set true to keep the current title regardless of what the new content's first heading says.
            extra_headers: Send extra headers with the request.
            extra_query: Send extra query parameters with the request.
            extra_body: Send extra JSON properties with the request.
            timeout: Override the client-level default timeout for this request, in seconds.
            max_retries: Override the client-level retry count for this request.

        Returns:
            DocumentReplaceContentResponse: Successful Response

        Example:
            ```python
            document = await client.documents.replace_content(
                document_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                content_markdown="",
                skip_title_sync=False,
            )
            ```
        """
        if document_id is None or (isinstance(document_id, str) and not document_id):
            raise ValueError(f"Expected a non-empty value for `document_id` but received {document_id!r}")
        return await self._post(
            path_template("/v1/documents/{document_id}/content", **{"document_id": document_id}),
            body=await async_maybe_transform(
                {
                    "organization_id": organization_id,
                    "content_markdown": content_markdown,
                    "skip_title_sync": skip_title_sync,
                },
                document_replace_content_params.DocumentReplaceContentParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=DocumentReplaceContentResponse,
        )


class DocumentsResourceWithRawResponse:
    def __init__(self, documents: DocumentsResource) -> None:
        self._documents = documents

        self.create = to_raw_response_wrapper(
            documents.create,
        )
        self.list = to_raw_response_wrapper(
            documents.list,
        )
        self.retrieve = to_raw_response_wrapper(
            documents.retrieve,
        )
        self.update = to_raw_response_wrapper(
            documents.update,
        )
        self.delete = to_raw_response_wrapper(
            documents.delete,
        )
        self.replace_content = to_raw_response_wrapper(
            documents.replace_content,
        )


class AsyncDocumentsResourceWithRawResponse:
    def __init__(self, documents: AsyncDocumentsResource) -> None:
        self._documents = documents

        self.create = async_to_raw_response_wrapper(
            documents.create,
        )
        self.list = async_to_raw_response_wrapper(
            documents.list,
        )
        self.retrieve = async_to_raw_response_wrapper(
            documents.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            documents.update,
        )
        self.delete = async_to_raw_response_wrapper(
            documents.delete,
        )
        self.replace_content = async_to_raw_response_wrapper(
            documents.replace_content,
        )


class DocumentsResourceWithStreamingResponse:
    def __init__(self, documents: DocumentsResource) -> None:
        self._documents = documents

        self.create = to_streamed_response_wrapper(
            documents.create,
        )
        self.list = to_streamed_response_wrapper(
            documents.list,
        )
        self.retrieve = to_streamed_response_wrapper(
            documents.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            documents.update,
        )
        self.delete = to_streamed_response_wrapper(
            documents.delete,
        )
        self.replace_content = to_streamed_response_wrapper(
            documents.replace_content,
        )


class AsyncDocumentsResourceWithStreamingResponse:
    def __init__(self, documents: AsyncDocumentsResource) -> None:
        self._documents = documents

        self.create = async_to_streamed_response_wrapper(
            documents.create,
        )
        self.list = async_to_streamed_response_wrapper(
            documents.list,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            documents.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            documents.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            documents.delete,
        )
        self.replace_content = async_to_streamed_response_wrapper(
            documents.replace_content,
        )
