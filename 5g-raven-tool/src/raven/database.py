"""SQLite persistence for research records."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Iterable

from raven.models import (
    AnalysisRun,
    Evidence,
    Record,
    Source,
    SpecificationRecord,
    TechniqueRecord,
    VulnerabilityRecord,
    record_from_dict,
    record_to_dict,
    record_type_name,
    supported_record_types,
)

_ID_FIELDS = {
    "source": "source_id",
    "evidence": "evidence_id",
    "vulnerability": "vulnerability_id",
    "specification": "specification_id",
    "technique": "technique_id",
    "analysis_run": "run_id",
}
_TABLES = {
    "source": "sources",
    "evidence": "evidence",
    "vulnerability": "vulnerabilities",
    "specification": "specifications",
    "technique": "techniques",
    "analysis_run": "analysis_runs",
}
_JSON_FIELDS = {
    "vulnerabilities": {"affected_versions", "source_ids"},
    "specifications": {"source_ids"},
    "techniques": {"components", "source_ids"},
    "analysis_runs": {"result", "evidence_ids"},
}
_SCHEMA = """
CREATE TABLE IF NOT EXISTS sources (
    source_id TEXT PRIMARY KEY, title TEXT NOT NULL, url TEXT NOT NULL,
    publisher TEXT NOT NULL, source_type TEXT NOT NULL, published_at TEXT,
    retrieved_at TEXT NOT NULL, notes TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS evidence (
    evidence_id TEXT PRIMARY KEY, description TEXT NOT NULL,
    record_type TEXT NOT NULL, record_id TEXT NOT NULL,
    source_id TEXT REFERENCES sources(source_id), artifact_name TEXT,
    sha256 TEXT, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS vulnerabilities (
    vulnerability_id TEXT PRIMARY KEY, cve_id TEXT UNIQUE, advisory_id TEXT,
    title TEXT NOT NULL, product TEXT NOT NULL, affected_versions TEXT NOT NULL,
    description TEXT NOT NULL, prerequisites TEXT NOT NULL, impact TEXT NOT NULL,
    severity TEXT NOT NULL, patch TEXT NOT NULL, mitigation TEXT NOT NULL,
    status TEXT NOT NULL, source_ids TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS specifications (
    specification_id TEXT PRIMARY KEY, spec_number TEXT NOT NULL,
    title TEXT NOT NULL, release TEXT NOT NULL, version TEXT NOT NULL,
    url TEXT NOT NULL, status TEXT NOT NULL, retrieved_at TEXT NOT NULL,
    notes TEXT NOT NULL, source_ids TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS techniques (
    technique_id TEXT PRIMARY KEY, title TEXT NOT NULL, concept TEXT NOT NULL,
    components TEXT NOT NULL, prerequisites TEXT NOT NULL, mechanism TEXT NOT NULL,
    impact TEXT NOT NULL, detection TEXT NOT NULL, mitigation TEXT NOT NULL,
    status TEXT NOT NULL, source_ids TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS analysis_runs (
    run_id TEXT PRIMARY KEY, analyzer TEXT NOT NULL,
    analyzer_version TEXT NOT NULL, input_name TEXT NOT NULL,
    input_sha256 TEXT NOT NULL, result TEXT NOT NULL,
    timestamp TEXT NOT NULL, evidence_ids TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_evidence_sha256 ON evidence(sha256);
CREATE INDEX IF NOT EXISTS idx_analysis_input_sha256 ON analysis_runs(input_sha256);
"""


class Database:
    """Small SQLite repository for offline research records."""

    def __init__(self, path: str | Path) -> None:
        self.path = str(path)
        if self.path != ":memory:":
            Path(self.path).expanduser().parent.mkdir(parents=True, exist_ok=True)
            self.path = str(Path(self.path).expanduser())
        self._connection = sqlite3.connect(self.path)
        self._connection.row_factory = sqlite3.Row
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.executescript(_SCHEMA)
        self._connection.commit()

    def close(self) -> None:
        """Close the underlying SQLite connection."""
        self._connection.close()

    def __enter__(self) -> Database:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def add(self, record: Record) -> None:
        """Add one record, rejecting duplicate identifiers and missing sources."""
        self.add_many([record])

    def add_many(self, records: Iterable[Record]) -> None:
        """Atomically add records, inserting sources before records that cite them."""
        ordered = list(records)
        ordered.sort(key=lambda item: 0 if isinstance(item, Source) else 1)
        try:
            with self._connection:
                for record in ordered:
                    self._insert(record)
        except sqlite3.IntegrityError as error:
            raise ValueError(f"Could not import research record: {error}") from error

    def _insert(self, record: Record) -> None:
        type_name = record_type_name(record)
        values = record_to_dict(record)
        table = _TABLES[type_name]
        if isinstance(record, Evidence) and record.source_id:
            self._require_source(record.source_id)
        if isinstance(record, (VulnerabilityRecord, SpecificationRecord, TechniqueRecord)):
            for source_id in record.source_ids:
                self._require_source(source_id)
        if isinstance(record, AnalysisRun):
            for evidence_id in record.evidence_ids:
                if self._connection.execute(
                    "SELECT 1 FROM evidence WHERE evidence_id = ?", (evidence_id,)
                ).fetchone() is None:
                    raise ValueError(f"Unknown evidence identifier: {evidence_id}")

        columns = list(values)
        values[_ID_FIELDS[type_name]]  # fail clearly if model and schema drift
        encoded = [
            json.dumps(values[column], ensure_ascii=False, sort_keys=True)
            if column in _JSON_FIELDS.get(table, set())
            else values[column]
            for column in columns
        ]
        placeholders = ", ".join("?" for _ in columns)
        column_sql = ", ".join(columns)
        self._connection.execute(
            f"INSERT INTO {table} ({column_sql}) VALUES ({placeholders})", encoded
        )

    def _require_source(self, source_id: str) -> None:
        if self._connection.execute(
            "SELECT 1 FROM sources WHERE source_id = ?", (source_id,)
        ).fetchone() is None:
            raise ValueError(f"Unknown source identifier: {source_id}")

    def records(self, type_name: str | None = None) -> list[Record]:
        """Return persisted records, optionally restricted to one record type."""
        selected_types = (
            (type_name,) if type_name is not None else supported_record_types()
        )
        result: list[Record] = []
        for selected in selected_types:
            table = _TABLES.get(selected)
            if table is None:
                raise ValueError(f"Unsupported record type: {selected}")
            for row in self._connection.execute(f"SELECT * FROM {table} ORDER BY rowid"):
                values = dict(row)
                for field_name in _JSON_FIELDS.get(table, set()):
                    values[field_name] = json.loads(values[field_name])
                result.append(record_from_dict(selected, values))
        return result

    def record_count(self) -> int:
        """Return the number of records across all tables."""
        return sum(len(self.records(type_name)) for type_name in supported_record_types())
