"""Versioned JSON import and export for research records."""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any

from raven.database import Database
from raven.models import (
    Record,
    record_from_dict,
    record_to_dict,
    record_type_name,
    supported_record_types,
    utc_now,
)

SCHEMA_VERSION = 1


def export_bundle(database: Database) -> dict[str, Any]:
    """Build a JSON-compatible bundle from all stored records."""
    grouped: dict[str, list[dict[str, Any]]] = {
        type_name: [] for type_name in supported_record_types()
    }
    for record in database.records():
        grouped[record_type_name(record)].append(record_to_dict(record))
    return {
        "schema_version": SCHEMA_VERSION,
        "exported_at": utc_now(),
        "records": grouped,
    }


def export_json(database: Database, *, indent: int = 2) -> str:
    """Serialize a complete database bundle as JSON."""
    return json.dumps(export_bundle(database), ensure_ascii=False, indent=indent) + "\n"


def import_json(database: Database, payload: str) -> int:
    """Validate and atomically import a versioned JSON bundle."""
    try:
        bundle = json.loads(payload)
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON: {error}") from error
    if not isinstance(bundle, Mapping):
        raise ValueError("Import bundle must be a JSON object")
    if bundle.get("schema_version") != SCHEMA_VERSION:
        raise ValueError(f"Unsupported schema_version: {bundle.get('schema_version')!r}")
    grouped = bundle.get("records")
    if not isinstance(grouped, Mapping):
        raise ValueError("Import bundle must contain a records object")

    unknown = set(grouped) - set(supported_record_types())
    if unknown:
        raise ValueError(f"Unsupported record group(s): {', '.join(sorted(unknown))}")

    records: list[Record] = []
    for type_name, entries in grouped.items():
        if not isinstance(entries, list):
            raise ValueError(f"records.{type_name} must be an array")
        for item in entries:
            records.append(record_from_dict(type_name, item))

    database.add_many(records)
    return len(records)
