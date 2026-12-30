# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["DocumentListParams"]


class DocumentListParams(TypedDict, total=False):
    organization_id: Required[str]
    """ID of the organization whose documents to list. You must be a member of it."""

    limit: int
    """Maximum number of documents to return. Default is 20, maximum is 50. Ignored when you send `next_cursor`, which keeps the original page size."""

    next_cursor: Optional[str]
    """Token from the previous response's `pagination.next_cursor`. Omit it to get the first page. It keeps the `limit` and `q` of the first request, and expires 1 hour after it was issued. An expired or invalid token returns a `422`."""

    q: Optional[str]
    """Return only documents whose name contains this text, ignoring case. Does not search document content. Ignored when you send `next_cursor`, which keeps the original filter."""

    sort: Optional[str]
    """`recency` is the only accepted value. Documents are always sorted by most recently modified first."""
