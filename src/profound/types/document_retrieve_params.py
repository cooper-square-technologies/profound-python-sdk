# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["DocumentRetrieveParams"]


class DocumentRetrieveParams(TypedDict, total=False):
    organization_id: Required[str]
    """ID of the organization that owns the document. You must be a member of it."""

    include_tabs: bool
    """Include the document's other tabs. When `false`, `additional_tabs` is omitted from the response."""

    include_comments: bool
    """Include the document's comments. When `false`, `comments` is omitted from the response."""

    preview: bool
    """Cut `content_markdown` and each tab's text to 2,000 bytes, set `content_truncated` if anything was cut, and omit `version_hash`. Pass `false` to get the full text and the hash, for example before you replace the content."""
