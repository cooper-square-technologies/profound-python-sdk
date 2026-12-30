# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import Dict, List, Optional, TYPE_CHECKING, Union
from typing_extensions import TypeAlias

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = [
    "ClaimQueryClaimsResponse",
    "Info",
    "Data",
    "DataModel",
    "DataEvidence",
    "DataCitationSource",
    "DataRegion",
    "DataPersona",
    "DataPrompt",
    "DataTopic",
    "DataTag",
    "DataTheme",
    "DataThemeDimensionRef",
    "DataClaim",
    "DataClaimModel",
    "DataClaimEvidence",
    "DataClaimCitationSource",
]


class DataClaimCitationSource(BaseModel):
    href: Optional[str] = None

    hostname: Optional[str] = None

    citation_category: Optional[str] = None

    domain_category: Optional[str] = None

    snippet: Optional[str] = None

    citation_share: Optional[float] = None


class DataClaimEvidence(BaseModel):
    id: Optional[str] = None

    kb_path: Optional[str] = None

    kb_snippet: Optional[str] = None

    source_updated_at: Optional[str] = None


class DataClaimModel(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None

    occurrence: Optional[float] = None
    """Only populated for entries in `models`; omitted from grouped-section `model`."""


class DataClaim(BaseModel):
    cluster_id: Optional[str] = None

    claim: Optional[str] = None

    occurrence: Optional[float] = None

    theme: Optional[str] = None

    reasoning: Optional[str] = None

    models: Optional[List[DataClaimModel]] = None

    evidence: Optional[List[DataClaimEvidence]] = None

    citation_sources: Optional[List[DataClaimCitationSource]] = None

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...

    else:
        __pydantic_extra__: Dict[str, object]


class DataThemeDimensionRef(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


DataTheme: TypeAlias = Union[str, DataThemeDimensionRef, None]


class DataTag(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


class DataTopic(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


class DataPrompt(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


class DataPersona(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


class DataRegion(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


class DataCitationSource(BaseModel):
    href: Optional[str] = None

    hostname: Optional[str] = None

    citation_category: Optional[str] = None

    domain_category: Optional[str] = None

    snippet: Optional[str] = None

    citation_share: Optional[float] = None


class DataEvidence(BaseModel):
    id: Optional[str] = None

    kb_path: Optional[str] = None

    kb_snippet: Optional[str] = None

    source_updated_at: Optional[str] = None


class DataModel(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None

    occurrence: Optional[float] = None
    """Only populated for entries in `models`; omitted from grouped-section `model`."""


class Data(BaseModel):
    cluster_id: Optional[str] = None

    claim: Optional[str] = None

    occurrence: Optional[float] = None

    reasoning: Optional[str] = None

    models: Optional[List[DataModel]] = None

    evidence: Optional[List[DataEvidence]] = None

    citation_sources: Optional[List[DataCitationSource]] = None

    model: Optional[DataModel] = None

    region: Optional[DataRegion] = None
    """An ``{id, name}`` reference for a grouped dimension value."""

    persona: Optional[DataPersona] = None
    """An ``{id, name}`` reference for a grouped dimension value."""

    prompt: Optional[DataPrompt] = None
    """An ``{id, name}`` reference for a grouped dimension value."""

    topic: Optional[DataTopic] = None
    """An ``{id, name}`` reference for a grouped dimension value."""

    tag: Optional[DataTag] = None
    """An ``{id, name}`` reference for a grouped dimension value."""

    theme: Optional[DataTheme] = None
    """Claim theme (string), or an `{id, name}` ref when sectioning by `theme`."""

    accuracy: Optional[float] = None

    accurate: Optional[int] = None

    inaccurate: Optional[int] = None

    total_claims: Optional[int] = None

    claims: Optional[List[DataClaim]] = None

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...

    else:
        __pydantic_extra__: Dict[str, object]


class Info(BaseModel):
    total_results: Optional[int] = None
    """Total rows matching the query before pagination (null when not computed)."""

    count: int
    """Number of rows returned in `data` for this page."""

    next_cursor: Optional[str] = None
    """Opaque cursor for the next page; null on the last page."""

    models: List[str]
    """Display names of the models the report covers."""

    start_date: str
    """Echoed request start date (YYYY-MM-DD, ET)."""

    end_date: str
    """Echoed request end date (YYYY-MM-DD, ET)."""

    filter: Optional[Dict[str, object]] = None
    """Echoed normalized filter tree, or null when no filter was sent."""

    group_by: List[str]
    """Dimension the claims are sectioned by (empty → one flat list)."""

    include: Optional[List[str]] = None
    """Per-claim detail fields requested."""

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...

    else:
        __pydantic_extra__: Dict[str, object]


class ClaimQueryClaimsResponse(BaseModel):
    info: Info

    data: List[Data]
