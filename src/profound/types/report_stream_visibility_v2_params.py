# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import Iterable, List, Optional, Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict
from .._types import SequenceNotStr

__all__ = ["ReportStreamVisibilityV2Params", "Assets", "AssetsEntityFilterClause", "Filter", "Sort"]


class ReportStreamVisibilityV2Params(TypedDict, total=False):
    category_id: Required[str]

    start_date: Required[str]
    """YYYY-MM-DD, ET, inclusive"""

    end_date: Required[str]
    """YYYY-MM-DD, ET, inclusive"""

    group_by: List[Literal["date", "model", "topic", "region", "prompt", "persona", "tag"]]
    """`tag` returns one row per prompt tag. A prompt counts in every tag it carries, so tag rows must not be added together. Prompts without a tag are left out. Filtering to specific tags returns only those tags; a negated tag filter, or an `or` that mixes tags with other fields, does not limit the tags returned."""

    metrics: Optional[List[Literal["visibility_score", "share_of_voice", "average_position"]]]

    interval: Literal["day", "week", "month"]

    scope: Literal["owned", "all"]
    """Assets to return when `assets` is not set. Like the dashboard, both leave out sub-brands below the hierarchy level of the category's main brand."""

    assets: Optional[Assets]
    """A name (`is`), a list (`in`), or {op,value} with op `is`/`in`/`not_in`. Every selected asset is returned. A selected sub-brand below the main brand's level has no rank. In categories that count share of voice only at the main brand's level, selecting such a sub-brand gets a 422, because it has no share of its own at that level. `/v1/reports/visibility` gives it a share of 0."""

    filter: Optional[Filter]
    """A leaf (`field`/`op`/`value`) or an `and`/`or`/`not` group."""

    sort: Sort

    limit: Optional[int]
    """Page size; default 10, max 50."""

    max_results: Optional[int]
    """Stream endpoint only: cap the number of streamed rows (default: all)."""

    cursor: Optional[str]


class Sort(TypedDict, total=False):
    field: Literal["visibility_score", "share_of_voice", "average_position"]


_FilterReservedKeywords = TypedDict(
    "_FilterReservedKeywords",
    {
        "and": Optional[Iterable["Filter"]],
        "or": Optional[Iterable["Filter"]],
        "not": Optional["Filter"],
    },
    total=False,
)


class Filter(_FilterReservedKeywords, total=False):
    """A leaf (`field`/`op`/`value`) or an `and`/`or`/`not` group."""

    field: Optional[str]

    op: Optional[str]

    value: object


class AssetsEntityFilterClause(TypedDict, total=False):
    """Select/exclude the entity, applied outside the data `filter` tree."""

    op: Required[
        Literal[
            "is",
            "not_is",
            "in",
            "not_in",
            "contains",
            "not_contains",
            "matches",
            "contains_case_insensitive",
            "not_contains_case_insensitive",
        ]
    ]

    value: Required[Union[str, SequenceNotStr[str]]]


Assets: TypeAlias = Union[str, SequenceNotStr[str], AssetsEntityFilterClause]
