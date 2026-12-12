"""Local attack-technique knowledge base."""

from __future__ import annotations

from raven.database import Database
from raven.models import TechniqueRecord


def add_technique(database: Database, record: TechniqueRecord) -> None:
    """Store a sourced or explicitly theoretical technique record."""
    database.add(record)


def list_techniques(database: Database) -> list[TechniqueRecord]:
    """Return locally stored technique records."""
    return [
        record
        for record in database.records("technique")
        if isinstance(record, TechniqueRecord)
    ]
