# Changelog

All notable changes to this repository are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions apply to the
`raven` toolkit.

## [Unreleased]

### Added

- Root `README.md`, `LICENSE` (MIT), `CONTRIBUTING.md`, `SECURITY.md` and this
  changelog.
- `.gitattributes` normalizing text files to LF line endings.
- Python, database and editor exclusions in `.gitignore`.

### Changed

- The Python package directory was renamed from `5G-RAVEN(S)` to
  `5g-raven-tool`.

## [0.1.0] - 2026-12

### Added

- `raven` CLI with a SQLite-backed local research database.
- Record types for sources, evidence, specifications, techniques,
  vulnerability advisories and analysis runs.
- JSON import/export with schema versioning and atomic imports.
- Analysis provenance by SHA-256 and evidence correlation.
- Unit test suite (11 tests).
