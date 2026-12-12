"""Local 3GPP specification reference intelligence."""

from __future__ import annotations

from raven.database import Database
from raven.models import SpecificationRecord


def add_reference(database: Database, record: SpecificationRecord) -> None:
    """Store a user-supplied specification reference without external lookup."""
    database.add(record)


def list_references(database: Database) -> list[SpecificationRecord]:
    """Return locally stored specification references."""
    return [
        record
        for record in database.records("specification")
        if isinstance(record, SpecificationRecord)
    ]
