# IMSI-RAVEN: 5G and Cellular Security Research

This repository collects three complete cellular security courses and a small
offline research toolkit:

| Directory | Contents |
| --- | --- |
| [`5G-Network-Security/`](5G-Network-Security/README.md) | 5G fundamentals, architecture, protocols, subscriber identity, call tracing, forensics, lab setup, detection and defense |
| [`5G-RAVEN/`](5G-RAVEN/README.md) | 5G red-team research: trust boundaries, protocol security, service-based architecture, attack-surface research, assessment methodology |
| [`IMSI-RAVEN/`](IMSI-RAVEN/README.md) | IMSI catcher and rogue base station research across 2G to 5G: identity, authentication, privacy, detection, case studies |
| [`5g-raven-tool/`](5g-raven-tool/README.md) | The `raven` Python CLI: a local SQLite knowledge base for cited sources, specifications, techniques, vulnerabilities, evidence and analysis provenance |

The courses share a common approach: normal operation is explained before
weaknesses, every claim is graded by evidence level, and practical work stays
inside isolated simulations with synthetic data.

## Objectives

- Teach cellular network security from architecture and standards rather than
  from tool recipes.
- Separate what a specification requires from what an implementation does, and
  from what published research has demonstrated.
- Support defensive work: detection engineering, forensic analysis, and
  evidence handling.
- Provide a reproducible, offline way to organize research records and cite
  them honestly.

## Repository structure

```text
.
├── .gitattributes          # LF line endings for all text files
├── .gitignore              # drafts, nested repo data, Python artifacts
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
├── README.md
├── SECURITY.md
├── 5G-Network-Security/    # course: 5G security, tracing, forensics
│   ├── COURSE-ROADMAP.md
│   ├── GLOSSARY.md
│   ├── REFERENCES.md
│   └── 01-5G-Fundamentals/ … 13-Mentor-Research-Track/
├── 5G-RAVEN/               # course: 5G red-team research
│   ├── COURSE-ROADMAP.md
│   ├── GLOSSARY.md
│   ├── REFERENCES.md
│   ├── RESEARCH-METHODOLOGY.md
│   ├── ATTACK-SURFACE-MAP.md
│   └── 01-5G-Red-Team-Fundamentals/ … 15-Research-Case-Studies/
├── IMSI-RAVEN/             # course: IMSI catcher research
│   ├── INDEX.md
│   ├── COURSE-ROADMAP.md
│   ├── SAFETY-AND-ETHICS.md
│   ├── RESEARCH-METHODOLOGY.md
│   └── 01-Cellular-Network-Fundamentals/ … 15-Research-Case-Studies/
└── 5g-raven-tool/          # Python package
    ├── pyproject.toml
    ├── src/raven/
    └── tests/
```

`5G-Network-Security/` also contains its own `.git` directory from an earlier
independent publication. It keeps its own remote and history and is excluded
from this repository's tracking; the course files around it are tracked here.

## Prerequisites

The courses are plain Markdown and need only a text editor or Markdown viewer.
[`IMSI-RAVEN/INDEX.md`](IMSI-RAVEN/INDEX.md) links every lesson.

The toolkit needs Python 3.11 or newer and nothing outside the standard
library.

## Installation and usage

Reading a course requires no installation. Open its `README.md` first, then
follow `COURSE-ROADMAP.md` in order.

For the toolkit:

```bash
cd 5g-raven-tool
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.\.venv\Scripts\Activate.ps1     # Windows PowerShell
python -m pip install -e .
python -m raven --help
```

`5g-raven-tool/README.md` documents the CLI commands and the database location.

## Testing

```bash
cd 5g-raven-tool
python -m unittest discover -s tests -v
```

The tests run offline against in-memory SQLite databases and temporary files.

## Safety and ethical boundaries

This material is for education, authorized research, defenders and standards
study. The courses do not provide procedures for tracking people, intercepting
private communications, deploying rogue cellular infrastructure, or disrupting
public networks. Practical exercises use fictional operators, synthetic
subscriber identities, simulated architectures, offline captures and isolated
authorized labs.

Transmitting cellular signals that impersonate a network, or collecting real
subscriber identities, can be unlawful and can disrupt critical
infrastructure. See [`IMSI-RAVEN/SAFETY-AND-ETHICS.md`](IMSI-RAVEN/SAFETY-AND-ETHICS.md)
for the detailed policy.

## Known limitations

- The material is educational and analytical; it has not been validated
  against live commercial networks and does not claim to be.
- Standards change: 3GPP references are pinned to a release where possible,
  but later revisions may supersede them. Verify against the current
  specification before relying on a detail.
- The toolkit is an offline record-keeping tool. It does not scan networks,
  contact external services, or verify the accuracy of imported records.
- Some lessons are deliberately conceptual and mark unverified claims as such.

## License

Released under the MIT License. See [`LICENSE`](LICENSE).
