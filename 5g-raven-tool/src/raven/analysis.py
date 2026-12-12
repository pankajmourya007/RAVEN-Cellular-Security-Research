"""Reproducible analysis-run provenance helpers."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from raven.database import Database
from raven.models import AnalysisRun


def sha256_file(path: str | Path) -> str:
    """Compute a file's SHA-256 digest without loading it all into memory."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def record_analysis(
    database: Database,
    *,
    analyzer: str,
    analyzer_version: str,
    input_path: str | Path,
    result: dict[str, Any],
    evidence_ids: tuple[str, ...] = (),
) -> AnalysisRun:
    """Hash an input and persist its analyzer, result, timestamp, and evidence."""
    path = Path(input_path)
    run = AnalysisRun(
        analyzer=analyzer,
        analyzer_version=analyzer_version,
        input_name=path.name,
        input_sha256=sha256_file(path),
        result=result,
        evidence_ids=evidence_ids,
    )
    database.add(run)
    return run
