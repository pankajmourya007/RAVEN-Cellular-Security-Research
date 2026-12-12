"""Validated data models used by the local research database."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field, fields
from datetime import datetime, timezone
import re
from typing import Any, TypeVar
from uuid import uuid4


def utc_now() -> str:
    """Return a timezone-aware UTC timestamp in ISO 8601 format."""
    return datetime.now(timezone.utc).isoformat()


def _required(value: str, field_name: str) -> None:
    if not value.strip():
        raise ValueError(f"{field_name} must not be empty")


def _validate_source_ids(source_ids: tuple[str, ...]) -> None:
    if any(not source_id.strip() for source_id in source_ids):
        raise ValueError("source_ids must not contain empty identifiers")


def _validate_status(status: str, allowed: set[str], field_name: str = "status") -> None:
    if status not in allowed:
        raise ValueError(
            f"{field_name} must be one of: {', '.join(sorted(allowed))}"
        )


@dataclass(frozen=True)
class Source:
    title: str
    url: str
    publisher: str
    source_type: str
    source_id: str = field(default_factory=lambda: str(uuid4()))
    published_at: str | None = None
    retrieved_at: str = field(default_factory=utc_now)
    notes: str = ""

    def __post_init__(self) -> None:
        for name in ("title", "url", "publisher", "source_type", "source_id"):
            _required(getattr(self, name), name)


@dataclass(frozen=True)
class Evidence:
    description: str
    record_type: str
    record_id: str
    evidence_id: str = field(default_factory=lambda: str(uuid4()))
    source_id: str | None = None
    artifact_name: str | None = None
    sha256: str | None = None
    created_at: str = field(default_factory=utc_now)

    def __post_init__(self) -> None:
        for name in ("description", "record_type", "record_id", "evidence_id"):
            _required(getattr(self, name), name)
        if self.sha256 is not None and (
            len(self.sha256) != 64
            or any(character not in "0123456789abcdefABCDEF" for character in self.sha256)
        ):
            raise ValueError("sha256 must be a 64-character hexadecimal digest")


@dataclass(frozen=True)
class VulnerabilityRecord:
    title: str
    product: str
    description: str
    vulnerability_id: str = field(default_factory=lambda: str(uuid4()))
    cve_id: str | None = None
    advisory_id: str | None = None
    affected_versions: tuple[str, ...] = ()
    prerequisites: str = ""
    impact: str = ""
    severity: str = "unknown"
    patch: str = ""
    mitigation: str = ""
    status: str = "unverified"
    source_ids: tuple[str, ...] = ()
    created_at: str = field(default_factory=utc_now)

    def __post_init__(self) -> None:
        for name in ("title", "product", "description", "vulnerability_id"):
            _required(getattr(self, name), name)
        _validate_source_ids(self.source_ids)
        if self.cve_id is not None and not re.fullmatch(
            r"CVE-\d{4}-\d{4,}", self.cve_id
        ):
            raise ValueError("cve_id must use the format CVE-YYYY-NNNN")
        _validate_status(
            self.status,
            {"confirmed", "disputed", "outdated", "theoretical", "unverified"},
        )
        _validate_status(
            self.severity,
            {"critical", "high", "medium", "low", "informational", "unknown"},
            "severity",
        )


@dataclass(frozen=True)
class SpecificationRecord:
    spec_number: str
    title: str
    release: str
    version: str
    url: str
    specification_id: str = field(default_factory=lambda: str(uuid4()))
    status: str = "unverified"
    retrieved_at: str = field(default_factory=utc_now)
    notes: str = ""
    source_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for name in (
            "spec_number",
            "title",
            "release",
            "version",
            "url",
            "specification_id",
        ):
            _required(getattr(self, name), name)
        _validate_source_ids(self.source_ids)
        _validate_status(
            self.status,
            {"current", "superseded", "outdated", "withdrawn", "unverified"},
        )


@dataclass(frozen=True)
class TechniqueRecord:
    title: str
    concept: str
    technique_id: str = field(default_factory=lambda: str(uuid4()))
    components: tuple[str, ...] = ()
    prerequisites: str = ""
    mechanism: str = ""
    impact: str = ""
    detection: str = ""
    mitigation: str = ""
    status: str = "theoretical"
    source_ids: tuple[str, ...] = ()
    created_at: str = field(default_factory=utc_now)

    def __post_init__(self) -> None:
        for name in ("title", "concept", "technique_id"):
            _required(getattr(self, name), name)
        _validate_source_ids(self.source_ids)
        _validate_status(
            self.status,
            {"confirmed", "disputed", "outdated", "theoretical", "unverified"},
        )


@dataclass(frozen=True)
class AnalysisRun:
    analyzer: str
    analyzer_version: str
    input_name: str
    input_sha256: str
    result: dict[str, Any]
    run_id: str = field(default_factory=lambda: str(uuid4()))
    timestamp: str = field(default_factory=utc_now)
    evidence_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for name in ("analyzer", "analyzer_version", "input_name", "run_id"):
            _required(getattr(self, name), name)
        if len(self.input_sha256) != 64 or any(
            character not in "0123456789abcdefABCDEF"
            for character in self.input_sha256
        ):
            raise ValueError("input_sha256 must be a 64-character hexadecimal digest")
        if not isinstance(self.result, dict):
            raise ValueError("result must be a JSON object")
        if any(not evidence_id.strip() for evidence_id in self.evidence_ids):
            raise ValueError("evidence_ids must not contain empty identifiers")


Record = (
    Source
    | Evidence
    | VulnerabilityRecord
    | SpecificationRecord
    | TechniqueRecord
    | AnalysisRun
)
RecordT = TypeVar("RecordT", bound=Record)

_RECORD_TYPES: dict[str, type[Record]] = {
    "source": Source,
    "evidence": Evidence,
    "vulnerability": VulnerabilityRecord,
    "specification": SpecificationRecord,
    "technique": TechniqueRecord,
    "analysis_run": AnalysisRun,
}
_TUPLE_FIELDS = {
    "affected_versions",
    "source_ids",
    "components",
    "evidence_ids",
}


def record_type_name(record: Record) -> str:
    """Return the stable serialization name for a record model."""
    for type_name, model_type in _RECORD_TYPES.items():
        if isinstance(record, model_type):
            return type_name
    raise TypeError(f"Unsupported research record type: {type(record).__name__}")


def record_to_dict(record: Record) -> dict[str, Any]:
    """Convert a record to JSON-compatible values."""
    return asdict(record)


def record_from_dict(type_name: str, values: dict[str, Any]) -> Record:
    """Validate and construct a record from a JSON object."""
    model_type = _RECORD_TYPES.get(type_name)
    if model_type is None:
        raise ValueError(f"Unsupported record type: {type_name}")
    if not isinstance(values, dict):
        raise ValueError(f"{type_name} record must be a JSON object")

    allowed = {item.name for item in fields(model_type)}
    unknown = set(values) - allowed
    if unknown:
        raise ValueError(f"Unknown {type_name} field(s): {', '.join(sorted(unknown))}")

    normalized = dict(values)
    for name in _TUPLE_FIELDS & normalized.keys():
        value = normalized[name]
        if not isinstance(value, list):
            raise ValueError(f"{type_name}.{name} must be a JSON array")
        normalized[name] = tuple(value)

    try:
        return model_type(**normalized)
    except TypeError as error:
        raise ValueError(f"Invalid {type_name} record: {error}") from error


def supported_record_types() -> tuple[str, ...]:
    """Return supported record names in stable order."""
    return tuple(_RECORD_TYPES)
