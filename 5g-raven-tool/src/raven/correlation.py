"""Deterministic correlation of evidence by identical input content hash."""

from __future__ import annotations

from dataclasses import dataclass

from raven.database import Database
from raven.models import AnalysisRun, Evidence


@dataclass(frozen=True)
class EvidenceCorrelation:
    sha256: str
    evidence_ids: tuple[str, ...]
    analysis_run_ids: tuple[str, ...]


def correlate(database: Database) -> list[EvidenceCorrelation]:
    """Group evidence and analysis runs that refer to the same SHA-256 digest."""
    groups: dict[str, dict[str, list[str]]] = {}
    for record in database.records():
        if isinstance(record, Evidence) and record.sha256:
            group = groups.setdefault(
                record.sha256, {"evidence": [], "analysis": []}
            )
            group["evidence"].append(record.evidence_id)
        elif isinstance(record, AnalysisRun):
            group = groups.setdefault(
                record.input_sha256, {"evidence": [], "analysis": []}
            )
            group["analysis"].append(record.run_id)

    return [
        EvidenceCorrelation(
            sha256=digest,
            evidence_ids=tuple(sorted(items["evidence"])),
            analysis_run_ids=tuple(sorted(items["analysis"])),
        )
        for digest, items in sorted(groups.items())
        if len(items["evidence"]) + len(items["analysis"]) > 1
    ]
