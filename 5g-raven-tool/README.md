# 5G-RAVEN

5G Red-team Assessment & Vulnerability Exploration Network is an offline-first
framework for organizing cited 5G security research and reproducible analysis.

## Status

Foundation v0.1 provides a Python CLI, SQLite-backed research records, basic
search, JSON import/export, analysis provenance, and evidence correlation. It
does not ship with pre-filled vulnerability or specification claims. Records
must be supplied and attributed to their original sources.

This version does not scan networks, contact external APIs, deploy a 5G core,
or execute exploits. The optional document research assistant is not part of
this foundation.

## Requirements and setup

Python 3.11 or newer; there are no runtime dependencies outside the standard
library.

From this directory:

```bash
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.\.venv\Scripts\Activate.ps1     # Windows PowerShell
python -m pip install -e .
python -m raven --help
```

The default SQLite database is stored at `~/.5g-raven/research.sqlite3`. Use
`--db PATH` to select a different database. Database creation is lazy: the
first command that accesses it initializes the schema.

## CLI examples

```text
python -m raven version
python -m raven knowledge search "SUPI"
python -m raven source add --title "Example source" --url "https://example.invalid/research" --publisher "Example publisher" --source-type paper
python -m raven specification add --number TS 23.501 --title "System architecture for the 5G System" --release "17" --version "17.10.0" --url "https://www.3gpp.org/dynareport/23501.htm"
python -m raven techniques list
python -m raven data export research.json
python -m raven data import research.json
```

`example.invalid` is a reserved example domain; it is not a real research
reference. Do not treat the example command as a validated citation.

Use `python -m raven <command> --help` for command-specific options. Import
rejects malformed or duplicate records rather than silently replacing data.
Export includes the current database records; keep exported files protected
according to the sensitivity of the research material they contain.

## Research record quality

Store citations as source records, distinguish confirmed information from
theoretical or unverified claims, and record applicable product/specification
versions. An imported record is not independently verified by this tool.
Analysis records store the input file's SHA-256, analyzer name and version,
timestamp, result, and linked evidence identifiers. Evidence correlation
groups records that reference the same content hash; correlation is not proof
that two observations have the same cause.

The database contains no automatic CVE feed, 3GPP specification catalog, or
generated findings. JSON import/export is intended for offline, user-reviewed
data exchange.

## Development and tests

Run the standard-library test suite from this directory (works on any
platform):

```bash
python -m unittest discover -s tests -v
```
