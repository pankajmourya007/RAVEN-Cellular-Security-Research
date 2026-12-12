"""Command-line interface for 5G-RAVEN foundation features."""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Sequence

from raven import __version__
from raven.analysis import record_analysis, sha256_file
from raven.correlation import correlate
from raven.database import Database
from raven.knowledge import search
from raven.models import (
    Evidence,
    Source,
    SpecificationRecord,
    TechniqueRecord,
    VulnerabilityRecord,
)
from raven.serialization import export_json, import_json
from raven.specifications import add_reference, list_references
from raven.techniques import add_technique, list_techniques


def _database_path(value: str | None) -> str:
    return value or str(Path.home() / ".5g-raven" / "research.sqlite3")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="raven", description="Offline-first 5G security research framework"
    )
    parser.add_argument("--db", help="SQLite database path")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("version", help="Show framework version")
    commands.add_parser("init", help="Initialize the local research database")

    knowledge = commands.add_parser("knowledge", help="Search local research records")
    knowledge_commands = knowledge.add_subparsers(dest="knowledge_command", required=True)
    knowledge_search = knowledge_commands.add_parser("search", help="Search records")
    knowledge_search.add_argument("query")

    data = commands.add_parser("data", help="Import or export JSON records")
    data_commands = data.add_subparsers(dest="data_command", required=True)
    data_export = data_commands.add_parser("export", help="Export all records")
    data_export.add_argument("path")
    data_import = data_commands.add_parser("import", help="Import a record bundle")
    data_import.add_argument("path")

    source = commands.add_parser("source", help="Manage research sources")
    source_commands = source.add_subparsers(dest="source_command", required=True)
    source_add = source_commands.add_parser("add", help="Add a cited source")
    source_add.add_argument("--title", required=True)
    source_add.add_argument("--url", required=True)
    source_add.add_argument("--publisher", required=True)
    source_add.add_argument("--source-type", required=True)
    source_add.add_argument("--published-at")
    source_add.add_argument("--notes", default="")
    source_commands.add_parser("list", help="List stored sources")

    evidence = commands.add_parser("evidence", help="Manage analysis evidence")
    evidence_commands = evidence.add_subparsers(dest="evidence_command", required=True)
    evidence_add = evidence_commands.add_parser("add", help="Add an evidence reference")
    evidence_add.add_argument("--description", required=True)
    evidence_add.add_argument("--record-type", required=True)
    evidence_add.add_argument("--record-id", required=True)
    evidence_add.add_argument("--source-id")
    evidence_add.add_argument("--artifact")
    evidence_commands.add_parser("list", help="List evidence records")

    specification = commands.add_parser(
        "specification", help="Manage local 3GPP specification references"
    )
    spec_commands = specification.add_subparsers(
        dest="specification_command", required=True
    )
    spec_add = spec_commands.add_parser("add", help="Add a specification reference")
    spec_add.add_argument("--number", required=True)
    spec_add.add_argument("--title", required=True)
    spec_add.add_argument("--release", required=True)
    spec_add.add_argument("--version", required=True)
    spec_add.add_argument("--url", required=True)
    spec_add.add_argument("--status", default="unverified")
    spec_add.add_argument("--notes", default="")
    spec_add.add_argument("--source-id", action="append", default=[])
    spec_commands.add_parser("list", help="List specification references")

    technique = commands.add_parser("technique", help="Manage technique knowledge")
    technique_commands = technique.add_subparsers(dest="technique_command", required=True)
    technique_add = technique_commands.add_parser("add", help="Add a technique record")
    technique_add.add_argument("--title", required=True)
    technique_add.add_argument("--concept", required=True)
    technique_add.add_argument("--component", action="append", default=[])
    technique_add.add_argument("--prerequisites", default="")
    technique_add.add_argument("--mechanism", default="")
    technique_add.add_argument("--impact", default="")
    technique_add.add_argument("--detection", default="")
    technique_add.add_argument("--mitigation", default="")
    technique_add.add_argument("--status", default="theoretical")
    technique_add.add_argument("--source-id", action="append", default=[])
    technique_commands.add_parser("list", help="List technique records")

    vulnerability = commands.add_parser(
        "vulnerability", help="Manage CVE and advisory records"
    )
    vuln_commands = vulnerability.add_subparsers(
        dest="vulnerability_command", required=True
    )
    vuln_add = vuln_commands.add_parser("add", help="Add a vulnerability/advisory record")
    vuln_add.add_argument("--title", required=True)
    vuln_add.add_argument("--product", required=True)
    vuln_add.add_argument("--description", required=True)
    vuln_add.add_argument("--cve-id")
    vuln_add.add_argument("--advisory-id")
    vuln_add.add_argument("--affected-version", action="append", default=[])
    vuln_add.add_argument("--prerequisites", default="")
    vuln_add.add_argument("--impact", default="")
    vuln_add.add_argument("--severity", default="unknown")
    vuln_add.add_argument("--patch", default="")
    vuln_add.add_argument("--mitigation", default="")
    vuln_add.add_argument("--status", default="unverified")
    vuln_add.add_argument("--source-id", action="append", default=[])
    vuln_commands.add_parser("list", help="List vulnerability records")

    analysis = commands.add_parser("analysis", help="Track reproducible analyses")
    analysis_commands = analysis.add_subparsers(dest="analysis_command", required=True)
    analysis_record = analysis_commands.add_parser("record", help="Record an analysis run")
    analysis_record.add_argument("--analyzer", required=True)
    analysis_record.add_argument("--analyzer-version", required=True)
    analysis_record.add_argument("--input", required=True)
    analysis_record.add_argument("--result-json", required=True)
    analysis_record.add_argument("--evidence-id", action="append", default=[])
    analysis_commands.add_parser("list", help="List analysis runs")

    commands.add_parser("correlate", help="Correlate records by identical input hash")
    return parser


def _json_print(value: object) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2, default=str))


def _json_records(records: Sequence[object]) -> None:
    _json_print([asdict(item) for item in records])


def _handle_source(database: Database, args: argparse.Namespace) -> int:
    if args.source_command == "add":
        source = Source(
            title=args.title,
            url=args.url,
            publisher=args.publisher,
            source_type=args.source_type,
            published_at=args.published_at,
            notes=args.notes,
        )
        database.add(source)
        _json_print(asdict(source))
    else:
        _json_records(database.records("source"))
    return 0


def _handle_evidence(database: Database, args: argparse.Namespace) -> int:
    if args.evidence_command == "add":
        artifact = Path(args.artifact) if args.artifact else None
        evidence = Evidence(
            description=args.description,
            record_type=args.record_type,
            record_id=args.record_id,
            source_id=args.source_id,
            artifact_name=artifact.name if artifact else None,
            sha256=sha256_file(artifact) if artifact else None,
        )
        database.add(evidence)
        _json_print(asdict(evidence))
    else:
        _json_records(database.records("evidence"))
    return 0


def _handle_specification(database: Database, args: argparse.Namespace) -> int:
    if args.specification_command == "add":
        record = SpecificationRecord(
            spec_number=args.number,
            title=args.title,
            release=args.release,
            version=args.version,
            url=args.url,
            status=args.status,
            notes=args.notes,
            source_ids=tuple(args.source_id),
        )
        add_reference(database, record)
        _json_print(asdict(record))
    else:
        _json_records(list_references(database))
    return 0


def _handle_technique(database: Database, args: argparse.Namespace) -> int:
    if args.technique_command == "add":
        record = TechniqueRecord(
            title=args.title,
            concept=args.concept,
            components=tuple(args.component),
            prerequisites=args.prerequisites,
            mechanism=args.mechanism,
            impact=args.impact,
            detection=args.detection,
            mitigation=args.mitigation,
            status=args.status,
            source_ids=tuple(args.source_id),
        )
        add_technique(database, record)
        _json_print(asdict(record))
    else:
        _json_records(list_techniques(database))
    return 0


def _handle_vulnerability(database: Database, args: argparse.Namespace) -> int:
    if args.vulnerability_command == "add":
        record = VulnerabilityRecord(
            title=args.title,
            product=args.product,
            description=args.description,
            cve_id=args.cve_id,
            advisory_id=args.advisory_id,
            affected_versions=tuple(args.affected_version),
            prerequisites=args.prerequisites,
            impact=args.impact,
            severity=args.severity,
            patch=args.patch,
            mitigation=args.mitigation,
            status=args.status,
            source_ids=tuple(args.source_id),
        )
        database.add(record)
        _json_print(asdict(record))
    else:
        _json_records(database.records("vulnerability"))
    return 0


def _handle_analysis(database: Database, args: argparse.Namespace) -> int:
    if args.analysis_command == "record":
        try:
            result = json.loads(args.result_json)
        except json.JSONDecodeError as error:
            raise ValueError(f"Invalid --result-json: {error}") from error
        if not isinstance(result, dict):
            raise ValueError("--result-json must decode to a JSON object")
        run = record_analysis(
            database,
            analyzer=args.analyzer,
            analyzer_version=args.analyzer_version,
            input_path=args.input,
            result=result,
            evidence_ids=tuple(args.evidence_id),
        )
        _json_print(asdict(run))
    else:
        _json_records(database.records("analysis_run"))
    return 0


def _handle_data(database: Database, args: argparse.Namespace) -> int:
    if args.data_command == "export":
        Path(args.path).write_text(export_json(database), encoding="utf-8")
        print(f"Exported records to {args.path}")
    else:
        count = import_json(database, Path(args.path).read_text(encoding="utf-8"))
        print(f"Imported {count} record(s)")
    return 0


def _run(args: argparse.Namespace) -> int:
    if args.command == "version":
        print(__version__)
        return 0

    with Database(_database_path(args.db)) as database:
        if args.command == "init":
            print(f"Initialized research database: {database.path}")
        elif args.command == "knowledge":
            _json_records(search(database, args.query))
        elif args.command == "data":
            _handle_data(database, args)
        elif args.command == "source":
            _handle_source(database, args)
        elif args.command == "evidence":
            _handle_evidence(database, args)
        elif args.command == "specification":
            _handle_specification(database, args)
        elif args.command == "technique":
            _handle_technique(database, args)
        elif args.command == "vulnerability":
            _handle_vulnerability(database, args)
        elif args.command == "analysis":
            _handle_analysis(database, args)
        elif args.command == "correlate":
            _json_records(correlate(database))
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    try:
        return _run(args)
    except (OSError, sqlite3.Error, ValueError) as error:
        print(f"raven: error: {error}", file=sys.stderr)
        return 1
