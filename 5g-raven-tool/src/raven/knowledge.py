"""Basic local search over stored research records."""

from __future__ import annotations

import json
from dataclasses import dataclass

from raven.database import Database
from raven.models import Record, record_to_dict, record_type_name


@dataclass(frozen=True)
class SearchResult:
    record_type: str
    record_id: str
    title: str
    excerpt: str


def search(database: Database, query: str) -> list[SearchResult]:
    """Search stored records by case-insensitive substring."""
    needle = query.strip().casefold()
    if not needle:
        raise ValueError("Search query must not be empty")

    matches: list[SearchResult] = []
    for record in database.records():
        values = record_to_dict(record)
        text = json.dumps(values, ensure_ascii=False, sort_keys=True)
        position = text.casefold().find(needle)
        if position < 0:
            continue
        matches.append(
            SearchResult(
                record_type=record_type_name(record),
                record_id=_record_id(record),
                title=_title(record),
                excerpt=text[max(0, position - 60) : position + len(needle) + 100],
            )
        )
    return matches


def _record_id(record: Record) -> str:
    for name in (
        "source_id",
        "evidence_id",
        "vulnerability_id",
        "specification_id",
        "technique_id",
        "run_id",
    ):
        value = getattr(record, name, None)
        if value is not None:
            return value
    raise TypeError(f"Record has no identifier: {type(record).__name__}")


def _title(record: Record) -> str:
    return str(getattr(record, "title", getattr(record, "description", "Analysis run")))
