# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

from .shared.cursor_pagination import CursorPagination

__all__ = ["KnowledgeBaseListResponse", "Data"]


class Data(BaseModel):
    id: str
    """Unique knowledge base ID."""

    name: str
    """Knowledge base name."""

    slug: Optional[str] = None
    """Knowledge base slug."""

    description: Optional[str] = None
    """Knowledge base description."""

    brand_context_sync: Optional[bool] = None
    """Whether the knowledge base syncs its documents to Brand Context."""

    category_scope: Optional[Literal["all", "categories"]] = None
    """Categories the knowledge base covers."""

    category_ids: Optional[List[str]] = None
    """Category IDs when the scope is `categories`."""

    created_at: datetime
    """Creation timestamp."""


class KnowledgeBaseListResponse(BaseModel):
    data: List[Data]
    """Knowledge bases accessible to the API key."""

    pagination: Optional[CursorPagination] = None
    """Pagination metadata."""
