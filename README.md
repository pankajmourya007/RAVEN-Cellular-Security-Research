# RAVEN — Cellular Security Research

<p align="center"><strong>Evidence-graded research on 5G system security, subscriber identity privacy, and cellular protocol analysis.</strong></p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="5g-raven-tool/pyproject.toml"><img alt="Python 3.11 or newer" src="https://img.shields.io/badge/python-3.11%2B-blue.svg"></a>
  <img alt="217 lessons and 10 labs" src="https://img.shields.io/badge/content-217%20lessons%20%2B%2010%20labs-informational.svg">
  <img alt="Status: complete course material" src="https://img.shields.io/badge/status-complete-success.svg">
</p>

RAVEN is a research and education repository for cellular network security. It
collects three complete, specification-referenced courses — covering 5G from
its fundamentals to Advanced Research, 5G red-team (offensive) assessment
methodology, and IMSI-catcher research across GSM/UMTS/LTE/5G — together with
`raven`, a small offline Python toolkit for keeping cited, provenance-tracked
research records. Every substantive claim in the courses is graded by its
evidence level, and every practical exercise is restricted to synthetic data,
offline material, and isolated authorized laboratories.

**Scope in one line:** three evidence-graded cellular security courses
(217 lessons + 10 labs) and one offline research-record toolkit — defensive,
standards-based, and designed for authorized research only. See
[Safety, ethics and responsible research](#safety-ethics-and-responsible-research).

## Contents

- [Project overview](#project-overview)
- [Research philosophy](#research-philosophy)
- [Key research areas](#key-research-areas)
- [Repository architecture](#repository-architecture)
- [Module descriptions](#module-descriptions)
- [Learning paths and course roadmaps](#learning-paths-and-course-roadmaps)
- [Getting started](#getting-started)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Toolkit usage](#toolkit-usage)
- [Testing and validation](#testing-and-validation)
- [Research methodology](#research-methodology)
- [Safety, ethics and responsible research](#safety-ethics-and-responsible-research)
- [Project limitations](#project-limitations)
- [References and standards](#references-and-standards)
- [Contributing](#contributing)
- [Security reporting](#security-reporting)
- [License](#license)
- [Acknowledgements](#acknowledgements)

## Project overview

Cellular networks identify subscribers over the air. In 2G (GSM) and 3G
(UMTS), and in pre-authentication and fallback paths of later generations,
permanent identifiers such as the IMSI (International Mobile Subscriber
Identity) can be exposed to devices that impersonate legitimate base
stations — the class of threat commonly called an *IMSI catcher*. 5G
introduces the SUPI (Subscription Permanent Identifier) and its concealed form
SUCI (Subscription Concealed Identifier), mutual authentication from UMTS
onward, and a service-based core architecture — improvements that reduce, but
do not eliminate, identity exposure, downgrade, signalling and
interconnection risks.

Defensible research in this area has to do three things at once: explain how
systems operate *as designed*, distinguish what a specification requires from
what an implementation does and from what published research has
demonstrated, and do so without producing operational surveillance material.
RAVEN is organized around exactly that discipline:

- **Three courses, one evidence model.** [`5G-Network-Security/`](5G-Network-Security/README.md)
  teaches 5G foundations through forensics; [`5G-RAVEN/`](5G-RAVEN/README.md)
  treats 5G as an authorized red-team assessment problem (trust boundaries,
  attack surfaces, methodology); [`IMSI-RAVEN/`](IMSI-RAVEN/README.md) studies
  subscriber identity and IMSI-catcher threats across 2G–5G, including
  detection science and telecom forensics.
- **One small toolkit.** [`5g-raven-tool/`](5g-raven-tool/README.md) provides
  the `raven` CLI (`5g-raven` package v0.1.0): a local SQLite knowledge base
  for cited sources, 3GPP specification references, techniques,
  vulnerabilities, analytical evidence and analysis provenance. It runs fully
  offline, uses only the Python standard library, and makes no network calls.
- **A shared research method.** Normal operation before weaknesses; every
  claim graded by evidence level; authorization and scope before any
  assessment; synthetic identities and fictional operators everywhere.

The courses are plain Markdown. Reading them requires no installation; the
toolkit requires Python 3.11 or newer.

## Research philosophy

The repository follows the principles documented in
[`5G-RAVEN/RESEARCH-METHODOLOGY.md`](5G-RAVEN/RESEARCH-METHODOLOGY.md) and
[`IMSI-RAVEN/RESEARCH-METHODOLOGY.md`](IMSI-RAVEN/RESEARCH-METHODOLOGY.md):

- **Normal operation first.** Mechanisms are explained as designed before
  weaknesses are discussed. A weakness cannot be evaluated without the
  mechanism it affects.
- **One claim, one grade.** Every substantive statement carries its evidence
  level — *standardised*, *implementation-dependent*, *experimentally
  demonstrated*, *documented incident*, or *theoretical/hypothetical*
  (IMSI-RAVEN's normative five-grade scale, S/I/X/D/H), and the seven-class
  scale used by 5G-RAVEN. Grades attach to statements, never to documents,
  products, or generations, and they travel with the claim when it is
  summarized. Analysis can lower a grade; only evidence can raise one.
- **Separate the decisions.** Discovery, transport authentication, operation
  authorization and service outcome are different events with different
  evidence. An NRF discovery response does not prove authorization; a
  registration record does not prove forwarding.
- **Attack surfaces, not attack steps.** Restricted techniques are described
  at the level of architecture, threat models, prerequisites, published
  findings, detection indicators and defensive controls — never as
  operational instructions for interception, tracking, rogue transmission or
  disruption.
- **Honest citation.** Primary sources first (3GPP/ETSI specifications,
  IETF RFCs, NIST, ENISA, GSMA, CVE records, vendor advisories,
  peer-reviewed papers), with document number, release or version and link
  recorded. Identifiers are never fabricated; synthetic scenarios receive no
  CVE, CVSS score or product attribution, and unverified claims are labelled
  as such.
- **Synthetic, isolated, authorized.** Examples use fictional operators,
  synthetic subscriber identities, simulated architectures and offline
  captures. Any real assessment requires written authorization, a defined
  scope and rules of engagement before evidence is interpreted.

## Key research areas

| Area | What the repository covers | Primary location |
| --- | --- | --- |
| 5G architecture and trust boundaries | SA/NSA deployments, 5G Core network functions, RAN/gNB, N2/N3/N4 boundaries, slicing, roaming and inter-network trust | [`5G-Network-Security/`](5G-Network-Security/README.md), [`5G-RAVEN/`](5G-RAVEN/README.md) Modules 02–05 |
| Subscriber identity and privacy | IMSI, IMEI/PEI, TMSI, GUTI/5G-GUTI, SUPI and SUCI; credential storage, allocation, concealment and lifecycle limits | [`IMSI-RAVEN/`](IMSI-RAVEN/README.md) Modules 02, 09; [`5G-RAVEN/`](5G-RAVEN/README.md) Module 06 |
| Authentication and key agreement | GSM-AKA, UMTS AKA, EPS-AKA, 5G-AKA, EAP-AKA′ and key hierarchies, failure handling and downgrade risks | [`IMSI-RAVEN/`](IMSI-RAVEN/README.md) Module 04 |
| Rogue base stations and IMSI catchers | Threat models at architectural level, network impersonation, indication analysis, and evidence-graded capability claims | [`IMSI-RAVEN/`](IMSI-RAVEN/README.md) Modules 03, 05, 08 |
| Cellular protocol security | NAS, RRC, NGAP, PFCP, GTP-U, HTTP/2 SBI, Diameter, SIP/IMS, SS7/MAP and interworking boundaries | [`5G-Network-Security/`](5G-Network-Security/README.md) Modules 03, 07; [`5G-RAVEN/`](5G-RAVEN/README.md) Module 03 |
| Service-based architecture security | SBA security model, OAuth 2.0/JWT access tokens, NRF discovery, mTLS, API authorization | [`5G-RAVEN/`](5G-RAVEN/README.md) Module 07 |
| Attack-surface research | Surface inventories mapped to trust boundaries, required evidence classes and severity discipline | [`5G-RAVEN/ATTACK-SURFACE-MAP.md`](5G-RAVEN/ATTACK-SURFACE-MAP.md), [`IMSI-RAVEN/ATTACK-SURFACE-MAP.md`](IMSI-RAVEN/ATTACK-SURFACE-MAP.md) |
| Detection and defense | Detection science (confidence, false positives/negatives), telemetry, anomaly detection, hardening and monitoring | [`IMSI-RAVEN/`](IMSI-RAVEN/README.md) Module 10; [`5G-Network-Security/`](5G-Network-Security/README.md) Module 11 |
| Telecom forensics | CDR/IPDR and signalling records, log and capture correlation, evidence integrity, chain of custody, lawful-interception boundaries | [`5G-Network-Security/`](5G-Network-Security/README.md) Module 09; [`5G-RAVEN/`](5G-RAVEN/README.md) Module 12 |
| Vulnerability research | CVE/CWE/CVSS record discipline, advisory and patch analysis, standards-vs-implementation defects, responsible disclosure | [`5G-RAVEN/`](5G-RAVEN/README.md) Module 10 |
| Advanced topics | Open RAN/O-RAN, cloud-native core, slicing/MEC, supply chain, 5G-Advanced and 6G directions | [`5G-RAVEN/`](5G-RAVEN/README.md) Module 14; [`IMSI-RAVEN/`](IMSI-RAVEN/README.md) Module 14 |
| Research record management | Offline SQLite knowledge base with cited sources, provenance hashing and deterministic evidence correlation | [`5g-raven-tool/`](5g-raven-tool/README.md) |

## Repository architecture

```text
.
├── .gitattributes               # LF line endings for all text files
├── .gitignore                   # drafts, nested-repo data, Python artifacts, local DBs
├── CHANGELOG.md                 # toolkit release history
├── CONTRIBUTING.md
├── LICENSE                      # MIT
├── README.md                    # this file
├── SECURITY.md
├── 5G-Network-Security/         # course: 5G fundamentals → detection and defense
│   ├── README.md
│   ├── COURSE-ROADMAP.md        # authoritative lesson checklist
│   ├── GLOSSARY.md
│   ├── REFERENCES.md
│   ├── 01-5G-Fundamentals/ … 12-Advanced-Research/
│   └── 13-Mentor-Research-Track/  # researcher layer on top of the base course
├── 5G-RAVEN/                    # course: 5G red-team assessment research
│   ├── README.md
│   ├── COURSE-ROADMAP.md
│   ├── GLOSSARY.md
│   ├── REFERENCES.md
│   ├── RESEARCH-METHODOLOGY.md
│   ├── ATTACK-SURFACE-MAP.md
│   └── 01-5G-Red-Team-Fundamentals/ … 15-Research-Case-Studies/
├── IMSI-RAVEN/                  # course: IMSI catcher and identity research (2G–5G)
│   ├── README.md
│   ├── INDEX.md                 # links every lesson
│   ├── COURSE-ROADMAP.md
│   ├── GLOSSARY.md
│   ├── REFERENCES.md
│   ├── RESEARCH-METHODOLOGY.md
│   ├── ATTACK-SURFACE-MAP.md
│   ├── SAFETY-AND-ETHICS.md
│   └── 01-Cellular-Network-Fundamentals/ … 15-Research-Case-Studies/
└── 5g-raven-tool/               # Python package: the `raven` CLI (v0.1.0)
    ├── README.md
    ├── pyproject.toml           # Python ≥ 3.11, standard library only
    ├── src/raven/               # cli, models, database, knowledge, analysis, …
    └── tests/                   # 11 unit tests, offline
```

`5G-Network-Security/` also contains its own `.git` directory from an earlier
independent publication. It keeps its own remote and history and is excluded
from this repository's tracking (see [`.gitignore`](.gitignore)); the course
files around it are tracked here.

| Component | Type | Entry point | Status |
| --- | --- | --- | --- |
| [`5G-Network-Security/`](5G-Network-Security/README.md) | Documentation course (55 lessons + 10 labs, 12 modules + mentor track) | [`5G-Network-Security/README.md`](5G-Network-Security/README.md) · [`COURSE-ROADMAP.md`](5G-Network-Security/COURSE-ROADMAP.md) | Complete |
| [`5G-RAVEN/`](5G-RAVEN/README.md) | Documentation course (79 lessons, 15 modules) | [`5G-RAVEN/README.md`](5G-RAVEN/README.md) · [`COURSE-ROADMAP.md`](5G-RAVEN/COURSE-ROADMAP.md) | Complete |
| [`IMSI-RAVEN/`](IMSI-RAVEN/README.md) | Documentation course (83 lessons, 15 modules) | [`IMSI-RAVEN/README.md`](IMSI-RAVEN/README.md) · [`INDEX.md`](IMSI-RAVEN/INDEX.md) | Complete |
| [`5g-raven-tool/`](5g-raven-tool/README.md) | Python CLI package (`raven` 0.1.0) | [`5g-raven-tool/README.md`](5g-raven-tool/README.md) | Foundation release |

## Module descriptions

### 5G-Network-Security — 5G fundamentals, tracing, forensics, and defense

The broad introductory course: 5G from first principles to defensive
research. Entry point: [`5G-Network-Security/README.md`](5G-Network-Security/README.md);
authoritative checklist: [`5G-Network-Security/COURSE-ROADMAP.md`](5G-Network-Security/COURSE-ROADMAP.md).

| Module | Topics |
| --- | --- |
| 01 — 5G Fundamentals | Introduction to 5G, 5G vs. 4G LTE, frequency bands and spectrum, network components |
| 02 — 5G Architecture | 5G Core, AMF/SMF, UPF, service-based architecture, slicing and deployment models |
| 03 — 5G Protocols | NR and radio protocol stack, NAS and RRC signaling, PFCP/GTP-U transport, HTTP/2 SBIs, offline capture analysis |
| 04 — Subscriber Identity | SIM/USIM and subscription data, SUPI/SUCI/5G-GUTI/IMEI, 5G authentication and key derivation, identity-privacy threats and defenses |
| 05 — Call Tracing | Mobile-originated/terminated call establishment, IMS registration and SIP flows, VoNR/EPS fallback, CDR/IPDR correlation, lawful-interception boundaries |
| 06 — Telecom Hardware | SDR and research platforms, RF test equipment and shielding, test USIMs, safe bench design |
| 07 — Signaling Security | Signaling threat models, SIP/IMS, SS7 and Diameter, GTP/interconnect, SBA/API security |
| 08 — Attacker Techniques (Defensive Analysis) | Rogue-radio threat models, SIM-swap risks, signaling storms, misconfiguration and metadata leakage, indicator/mitigation mapping |
| 09 — Network Forensics | Evidence sources and handling, CDR/IPDR/signaling records, offline packet and log analysis, timeline and integrity |
| 10 — 5G Lab Setup | Isolation and scope controls, simulated core and UE/RAN components, synthetic data; Labs 01–10 (architecture, registration flow, SUPI/SUCI, SIP capture, IMS flow, simulated core, synthetic logs, suspicious signaling, GTP structure, monitoring dashboard) |
| 11 — Detection and Defense | Telemetry and detection engineering, subscriber/signaling anomaly detection, core/API/slice hardening, Prometheus/Grafana monitoring, incident response |
| 12 — Advanced Research | 4G/5G interworking boundaries, privacy-preserving measurement, research methods and reproducibility, standards evolution |
| 13 — Mentor Research Track | Researcher layer over the base course: spec traceability, per-interface threat modelling, evidence grading, independent research workflow ([`13-Mentor-Research-Track/00-Roadmap-and-Module-1-Architecture.md`](5G-Network-Security/13-Mentor-Research-Track/00-Roadmap-and-Module-1-Architecture.md)) |

### 5G-RAVEN — 5G red-team assessment and vulnerability research

A separate, more structured textbook: 5G assessment with explicit
trust-boundary analysis, attack-surface mapping, evidence grading and
professional reporting. Entry point: [`5G-RAVEN/README.md`](5G-RAVEN/README.md);
methodology: [`5G-RAVEN/RESEARCH-METHODOLOGY.md`](5G-RAVEN/RESEARCH-METHODOLOGY.md);
inventory: [`5G-RAVEN/ATTACK-SURFACE-MAP.md`](5G-RAVEN/ATTACK-SURFACE-MAP.md).

| Module | Topics |
| --- | --- |
| 01 — 5G Red Team Fundamentals | Red teaming vs. penetration testing, telecom threat landscape, research lifecycle, threat models |
| 02 — 5G Architecture and Trust Boundaries | SA/NSA architecture, core network functions, RAN/gNB/UE/transport boundaries, control/user plane, roaming trust, slicing boundaries |
| 03 — 5G Protocol Security | NAS/RRC, NGAP (N2) and N3, PFCP and GTP-U, HTTP/2/SBI/TLS, DNS/Diameter/SIP/IMS/media, offline evidence |
| 04 — 5G Core Red-Team Research | AMF/SMF/UPF, AUSF/UDM/UDR, NRF/PCF/NSSF/NEF, NF authentication and authorization, management-plane security |
| 05 — Radio Access Network Security | gNodeB and radio-interface security, registration and security contexts, rogue-base-station threat models, RAN virtualization and Open RAN, management and orchestration |
| 06 — Subscriber Identity and Authentication | SUPI/SUCI/5G-GUTI/IMSI/IMEI/PEI, USIM and 5G-AKA, EAP-AKA′ and authentication vectors, identity-privacy and metadata limits |
| 07 — 5G Service-Based Architecture Attacks | SBA security model, HTTP/2 and API authorization, OAuth 2.0/JWT, NRF discovery and registration, mTLS and trust stores, fictional API assessment exercises |
| 08 — 5G Attack-Surface Research | Core, RAN/transport, cloud/container/orchestration, management and supply-chain surfaces; attack-surface and evidence model |
| 09 — Telecom Attack Techniques | Identity/privacy, signaling and protocol abuse, core/SBA, roaming/interconnect, availability/fraud/account threats; defensive indicator mapping |
| 10 — 5G Vulnerability Research | CVE/CWE/CVSS, vendor advisories and patch analysis, standards-vs-implementation defects, reproduction and responsible disclosure, record templates |
| 11 — 5G Red-Team Assessment Methodology | Planning, authorization and rules of engagement, threat modelling, controlled validation, reporting and retesting |
| 12 — Telecom Forensics and Evidence | Signaling/CDR/IPDR/metadata, registration/IMS/NF logs, packet captures and timestamp correlation, synthetic timelines, chain of custody |
| 13 — 5G Security Tools and Hardware | SDR/RF equipment, test USIMs and isolated benches, Wireshark/tcpdump offline analysis, Open5GS/free5GC/UERANSIM/srsRAN, Ghidra/GNU Radio/Scapy/Prometheus/Grafana |
| 14 — Advanced 5G Research | Open RAN/O-RAN interfaces, cloud-native core and Kubernetes, slicing/MEC/roaming, supply-chain and API security, 5G-Advanced and 6G directions |
| 15 — Research Case Studies | Formal analysis of 5G authentication, published identity-privacy research, documented implementation vulnerabilities, signaling incidents, comparative lessons |

### IMSI-RAVEN — IMSI catcher and subscriber-identity research (2G–5G)

Subscriber identity as the primary asset and rogue base stations as the
primary threat, across all generations. Entry point:
[`IMSI-RAVEN/README.md`](IMSI-RAVEN/README.md); every lesson is linked from
[`IMSI-RAVEN/INDEX.md`](IMSI-RAVEN/INDEX.md); policy:
[`IMSI-RAVEN/SAFETY-AND-ETHICS.md`](IMSI-RAVEN/SAFETY-AND-ETHICS.md).

| Module | Topics |
| --- | --- |
| 01 — Cellular Network Fundamentals | GSM→5G evolution, RAN and core, interfaces and trust boundaries, cell selection and broadcast information, roaming/legacy fallback |
| 02 — SIM and Subscriber Identity | SIM/USIM architecture, IMSI/IMEI, TMSI/GUTI, SUPI/SUCI, identity comparison, allocation and privacy properties |
| 03 — IMSI Catcher Fundamentals | Definition, history and evolution, conceptual architecture, legitimate vs. rogue comparison, trust relationships, threat models and limitations |
| 04 — Cellular Authentication and Encryption | GSM AKA/ciphering, UMTS AKA, EPS AKA, 5G AKA/EAP-AKA′/key hierarchy, vectors, failure handling and downgrade risks |
| 05 — Rogue Base Station Security | False base stations, network impersonation, authentication downgrade, broadcast/network-selection manipulation, 2G fallback, LTE limits vs. 5G improvements |
| 06 — Cellular Protocol Security | GSM/UMTS protocols, LTE and 5G NAS/RRC, NGAP/GTP-U/PFCP/SCTP, IMS/Diameter/SIP/HTTP2 SBI/TLS/DNS, offline evaluation |
| 07 — Software-Defined Radio and RF Research | SDR fundamentals (spectrum, sampling, I/Q), research hardware, receive-only/offline sample analysis, RF laboratory safety and legal boundaries |
| 08 — IMSI Catcher Attack-Surface Research | Identity/privacy, rogue-BTS, signaling and infrastructure technique records with evidence grading |
| 09 — Cellular Privacy and Identity Threats | Subscriber-tracking threat models, location privacy and metadata leakage, SUPI/SUCI privacy research, privacy impact assessment |
| 10 — IMSI Catcher Detection Research | Observation methodology, cell/registration indicators and their limits, false positives/negatives and confidence, device vs. operator-side detection |
| 11 — Telecom Network Forensics | Evidence sources and integrity, registration/authentication/identity records, CDR/IPDR/cell records (synthetic), timeline reconstruction, lawful-interception boundaries |
| 12 — Cellular Security Assessment Methodology | Planning, scope and rules of engagement, architecture/attack-surface review, protocol/identity review, controlled validation, professional reporting |
| 13 — Telecom Security Tools and Hardware | Research hardware and analysis software evaluated theoretically, simulated core/RAN platforms, offline tools and safe use |
| 14 — Advanced 5G Cellular Security | SUCI deployment in depth, roaming and LTE↔5G transitions, slicing/edge/cloud-native core, Open RAN/virtualized RAN, 5G-Advanced and 6G directions |
| 15 — Research Case Studies | Historical IMSI-catcher research, 2G identity-privacy weaknesses, LTE false-base-station research, SUCI/5G-AKA research, detection research, reading vulnerability records critically |

### 5g-raven-tool — the `raven` offline research toolkit

A small, standard-library-only Python package (v0.1.0) for organizing cited
research: sources, specifications, techniques, vulnerabilities, evidence and
analysis runs in a local SQLite database, with JSON import/export, SHA-256
analysis provenance and deterministic evidence correlation. It ships **no**
pre-filled claims — records must be supplied and attributed by the user — and
it never scans networks or contacts external services. Details:
[`5g-raven-tool/README.md`](5g-raven-tool/README.md).

## Learning paths and course roadmaps

Each course carries its own authoritative, lesson-by-lesson checklist. Follow
the numbered module order; every lesson is a standalone Markdown file named
`Lesson-NN-<Topic>.md` (labs use `Lab-NN-<Topic>.md`).

| Course | Checklist | Also use | Size |
| --- | --- | --- | --- |
| 5G-Network-Security | [`COURSE-ROADMAP.md`](5G-Network-Security/COURSE-ROADMAP.md) | [`GLOSSARY.md`](5G-Network-Security/GLOSSARY.md), [`REFERENCES.md`](5G-Network-Security/REFERENCES.md) | 55 lessons + 10 labs (Modules 01–12), plus mentor track |
| 5G-RAVEN | [`COURSE-ROADMAP.md`](5G-RAVEN/COURSE-ROADMAP.md) | [`ATTACK-SURFACE-MAP.md`](5G-RAVEN/ATTACK-SURFACE-MAP.md), [`RESEARCH-METHODOLOGY.md`](5G-RAVEN/RESEARCH-METHODOLOGY.md), [`GLOSSARY.md`](5G-RAVEN/GLOSSARY.md), [`REFERENCES.md`](5G-RAVEN/REFERENCES.md) | 79 lessons (Modules 01–15) |
| IMSI-RAVEN | [`COURSE-ROADMAP.md`](IMSI-RAVEN/COURSE-ROADMAP.md) | [`INDEX.md`](IMSI-RAVEN/INDEX.md) (links every lesson), [`SAFETY-AND-ETHICS.md`](IMSI-RAVEN/SAFETY-AND-ETHICS.md), [`GLOSSARY.md`](IMSI-RAVEN/GLOSSARY.md), [`REFERENCES.md`](IMSI-RAVEN/REFERENCES.md) | 83 lessons (Modules 01–15) |

Recommended progression:

1. **New to cellular security:** `5G-Network-Security/` Modules 01–04 for
   architecture, protocols and identity foundations, then its Modules 07–09
   for signaling security and forensics.
2. **Identity and privacy focus:** `IMSI-RAVEN/` in order — normal operation
   (Modules 01–02), authentication (Module 04), threat subject (Modules 03,
   05, 08), then detection and forensics (Modules 10–11). Read
   [`IMSI-RAVEN/SAFETY-AND-ETHICS.md`](IMSI-RAVEN/SAFETY-AND-ETHICS.md) first.
3. **5G assessment focus:** `5G-RAVEN/` in order, with
   [`RESEARCH-METHODOLOGY.md`](5G-RAVEN/RESEARCH-METHODOLOGY.md) as the
   governing standard and [`ATTACK-SURFACE-MAP.md`](5G-RAVEN/ATTACK-SURFACE-MAP.md)
   as the surface inventory.
4. **Deepening any track:** the mentor research track in
   `5G-Network-Security/13-Mentor-Research-Track/` adds spec traceability,
   per-interface threat modelling and evidence grading on top of the base
   course.

## Getting started

Reading a course requires no installation:

1. Clone the repository and open the course [`README.md`](5G-Network-Security/README.md).
2. Follow its `COURSE-ROADMAP.md` in numerical order, lesson by lesson.
3. Keep the course `GLOSSARY.md` and `REFERENCES.md` open; verify claims
   against the cited primary sources.
4. Do every exercise on paper or with offline synthetic material, in
   accordance with the course safety policy.

To manage your own research records with the accompanying toolkit, continue
with [Prerequisites](#prerequisites) and [Installation](#installation).

```bash
git clone https://github.com/pankajmourya007/RAVEN-Cellular-Security-Research.git
cd RAVEN-Cellular-Security-Research
```

## Prerequisites

**Courses (documentation only)**

- Any text editor or Markdown viewer. No build step and no dependencies.
- [`IMSI-RAVEN/INDEX.md`](IMSI-RAVEN/INDEX.md) links every IMSI-RAVEN lesson.

**Toolkit (`raven` CLI)**

- Python **3.11 or newer** (`>=3.11` in [`pyproject.toml`](5g-raven-tool/pyproject.toml)).
- Nothing outside the Python standard library — `dependencies = []`. The build
  backend requires `setuptools>=68`, which pip provisions automatically in an
  isolated build; no other packages are needed.
- Git, only if you clone instead of downloading a ZIP.

## Installation

### Linux

```bash
git clone https://github.com/pankajmourya007/RAVEN-Cellular-Security-Research.git
cd RAVEN-Cellular-Security-Research/5g-raven-tool
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
raven version
```

### macOS

```bash
git clone https://github.com/pankajmourya007/RAVEN-Cellular-Security-Research.git
cd RAVEN-Cellular-Security-Research/5g-raven-tool
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
raven version
```

### Windows (PowerShell)

```powershell
git clone https://github.com/pankajmourya007/RAVEN-Cellular-Security-Research.git
cd .\RAVEN-Cellular-Security-Research\5g-raven-tool
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
raven version
```

Notes:

- `python3` on Linux/macOS and `py` (the Python Launcher) on Windows are
  assumptions about a default Python installation; any Python ≥ 3.11 that
  provides `venv` is fine. If PowerShell blocks script execution, run
  `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` for the
  current session first.
- You can also skip the `raven` console script and invoke the module
  directly: `python -m raven --help`.
- The database is created lazily at `~/.5g-raven/research.sqlite3` (on
  Windows, `%USERPROFILE%\.5g-raven\research.sqlite3`). Pass `--db PATH`
  **before** the command to use a different database:
  `raven --db .\research.sqlite3 init`.
- [`5g-raven-tool/README.md`](5g-raven-tool/README.md) documents the full CLI.

## Toolkit usage

The `raven` CLI stores six record types — `source`, `evidence`,
`specification`, `technique`, `vulnerability` and `analysis_run` — in one
local SQLite database. Records that cite sources are rejected if the cited
source does not exist; JSON import is schema-versioned and atomic. All output
is JSON on stdout; errors go to stderr with exit code 1.

```bash
# Initialize (database creation is lazy — this is optional)
raven init

# Add a cited source, then a specification reference that cites it
raven source add --title "TS 33.501 Release 17 posting" \
  --url "https://www.3gpp.org/dynareport/33501.htm" \
  --publisher "3GPP" --source-type standard
raven specification add --number "TS 33.501" \
  --title "Security architecture and procedures for 5G System" \
  --release "17" --version "17.12.0" \
  --url "https://www.3gpp.org/dynareport/33501.htm" \
  --source-id <source_id from the previous command>

# Search everything stored locally (case-insensitive substring)
raven knowledge search "SUCI"

# Record a defensive technique and a vulnerability/advisory entry
raven technique add --title "Example detection concept" \
  --concept "Correlate registration indicators with synthetic baselines" \
  --component AMF --status theoretical
raven vulnerability add --title "Example advisory record" \
  --product "Example product" --description "Synthetic offline example" \
  --status unverified

# Attach evidence with automatic SHA-256 hashing, and record an analysis run
raven evidence add --description "Offline synthetic observation" \
  --record-type specification --record-id <specification_id> \
  --artifact ./synthetic-observation.txt
raven analysis record --analyzer "offline-analyzer" --analyzer-version "0.1" \
  --input ./synthetic-observation.txt --result-json '{"classification":"informational"}'

# Correlate evidence and analysis runs that share an identical content hash
raven correlate

# Export / import the whole knowledge base as versioned JSON
raven data export research.json
raven data import research.json

# Listings and version
raven source list
raven specification list
raven technique list
raven vulnerability list
raven evidence list
raven analysis list
raven version
```

Notes:

- `--db PATH` must precede the command (`raven --db PATH source list`); placed
  after it, it is rejected (argparse exit code 2).
- `evidence add` hashes the `--artifact` file with SHA-256 automatically;
  `analysis record` stores the input name, its SHA-256, the analyzer name and
  version, the JSON result and the timestamp. Correlation groups records by
  identical digest — it is **not** proof that two observations share a cause.
- The toolkit ships with no pre-filled data and performs no external lookup:
  specification references, CVE identifiers and claims are only what you
  record, and the tool does not verify their accuracy. Keep exported JSON
  protected according to the sensitivity of what it contains.
- `example.invalid` is a reserved domain used in the tool's own examples; it
  is not a real reference. Use real, verifiable URLs for real records.

## Testing and validation

The suite is [`unittest`](https://docs.python.org/3/library/unittest.html) from
the standard library — four test modules, 11 tests, fully offline against
in-memory SQLite databases and temporary files (no network, no fixtures on
disk):

```bash
cd 5g-raven-tool
python -m unittest discover -s tests -v
```

On Windows PowerShell the same command works unchanged once the virtual
environment is activated. Coverage includes model validation (CVE identifier
format, SHA-256 length, status/severity enums), SQLite round-trips and
referential checks (unknown sources and duplicate CVEs are rejected), JSON
export/import round-trips with atomic rejection of bad bundles, analysis
provenance and hash correlation, and end-to-end CLI behavior.

Course validation is by checklist: each course's `COURSE-ROADMAP.md` records
completion per lesson, and the methodology documents define the per-lesson
verification gate (specification accuracy, terminology, diagram rendering,
resolving references, present claim grades, no placeholder content, safety
boundaries stated).

## Research methodology

The governing documents are
[`5G-RAVEN/RESEARCH-METHODOLOGY.md`](5G-RAVEN/RESEARCH-METHODOLOGY.md) and
[`IMSI-RAVEN/RESEARCH-METHODOLOGY.md`](IMSI-RAVEN/RESEARCH-METHODOLOGY.md).
In summary:

1. **Authorization and scope first.** Write the objective, scope and
   exclusions, and rules of engagement before interpreting any evidence.
   Understanding a surface is not permission to test it.
2. **State the property.** Write each research question as a checkable
   property — procedure, decision maker, cohort, expected outcome — before
   collecting evidence.
3. **Grade every claim.** 5G-RAVEN uses seven classes (confirmed
   vulnerability, vendor-reported, academically demonstrated, independently
   reproduced, potential weakness, theoretical attack, unverified claim);
   IMSI-RAVEN uses the normative five-grade S/I/X/D/H scale. A grade travels
   with the claim into every summary and table.
4. **Separate the four decisions:** discovery, transport authentication,
   operation authorization, service outcome. Evidence for one is not evidence
   for another.
5. **Correlate honestly.** State correlation keys, record provenance and
   known gaps (missing exports, clock skew, identifier reuse). Absence of a
   record class means the outcome is *unknown*, not a specific failure mode.
6. **Document surfaces and indicators, not exploitation steps.** Restricted
   techniques are covered through architecture, threat models, published
   findings, detection indicators and mitigations.
7. **Report completely.** Objective, scope and exclusions, evidence
   considered, observations, interpretation against the property, impact
   limited to what evidence supports, limitations, and remediation guidance.

Attack-surface inventories that operationalize this method:
[`5G-RAVEN/ATTACK-SURFACE-MAP.md`](5G-RAVEN/ATTACK-SURFACE-MAP.md) (per-surface
boundary, decision and required evidence class) and
[`IMSI-RAVEN/ATTACK-SURFACE-MAP.md`](IMSI-RAVEN/ATTACK-SURFACE-MAP.md)
(trust boundaries TB-1…TB-5, surface registers, adversary lanes and
controls).

## Safety, ethics and responsible research

This repository is for **authorized security research, education, defensive
analysis and standards study**. It is not a tool for attacking cellular
networks. Concretely:

- **Permitted and taught:** reading and analyzing 3GPP/ETSI/O-RAN
  specifications and published research; threat modelling and evidence
  grading; receive-only observation and offline analysis in authorized
  settings; privacy impact assessment; forensic evidence discipline;
  professional reporting.
- **Never taught or provided:** operating or deploying an IMSI catcher or
  rogue base station against real networks; intercepting private
  communications; subscriber tracking or identity harvesting; instructions,
  parameters or configuration for interference, downgrade inducement or
  unauthorized network access.
- **Data:** fictional operators, synthetic subscriber identities, simulated
  architectures, offline captures and isolated authorized laboratories only.
  Cellular networks are regulated critical infrastructure: transmitting
  signals that impersonate a network, or collecting real subscriber
  identities, can be unlawful and can disrupt service.

The detailed policy is [`IMSI-RAVEN/SAFETY-AND-ETHICS.md`](IMSI-RAVEN/SAFETY-AND-ETHICS.md)
(including its risk-posture classes, legal concepts, data-handling rules and
refusal protocol), complemented by the authorization-first rules in
[`5G-RAVEN/RESEARCH-METHODOLOGY.md`](5G-RAVEN/RESEARCH-METHODOLOGY.md).
Learners are responsible for their own jurisdiction's law and their
institution's approvals; the policy documents are educational guidance, not
legal advice.

## Project limitations

- **Educational and analytical.** The material has not been validated against
  live commercial networks and does not claim to be. It presents no results
  about any real deployment, product or operator.
- **Standards evolve.** 3GPP references are pinned to a release or version
  where possible, but later revisions may supersede them. Verify against the
  current specification before relying on a detail.
- **The toolkit records; it does not verify.** `raven` is an offline
  record-keeping tool. It does not scan networks, contact external services,
  look up specifications or CVEs, or verify the accuracy of imported records.
  Correlation by identical SHA-256 groups records about the same artifact; it
  does not prove causation.
- **Some lessons are deliberately conceptual** and mark unverified claims as
  such. A "covered" entry in an attack-surface map means the lessons address
  the surface; it does not confirm a vulnerability in any deployment.

## References and standards

Each course maintains its own pinned reference baseline — start there:

- [`5G-Network-Security/REFERENCES.md`](5G-Network-Security/REFERENCES.md) —
  normative 3GPP specifications and official documentation portals.
- [`5G-RAVEN/REFERENCES.md`](5G-RAVEN/REFERENCES.md) — citation rules, pinned
  Release 17 baseline (e.g. TS 23.501 v17.10.0, TS 33.501 v17.12.0), the IETF
  RFCs used, and NIST SP 800-115 as general (not 5G-specific) guidance.
- [`IMSI-RAVEN/REFERENCES.md`](IMSI-RAVEN/REFERENCES.md) — verified 3GPP
  specification index pages by area, with used-in module mapping.

Families covered across the courses include: 3GPP TS 23.003, 23.122, 23.228,
23.271–23.273, 23.401, 23.501, 23.502, 33.102, 33.401, 33.501, 25.331, 36.331,
36.413, 38.300, 38.304, 38.331, 38.401, 38.413, NGAP/RRC/NAS service
specifications; IETF RFC 3261 (SIP), 3550 (RTP), 5448 (EAP-AKA′), 6733
(Diameter), 6749 (OAuth 2.0), 7519 (JWT), 8446 (TLS 1.3), 9113 (HTTP/2); NIST
SP 800-115; CVE/CWE/CVSS record conventions as documented in
[`5G-RAVEN/REFERENCES.md`](5G-RAVEN/REFERENCES.md). No reference is asserted
without a link to its primary source; check the course baseline for exact
versions before citing.

## Contributing

Contributions to the courses and the toolkit are welcome — see
[`CONTRIBUTING.md`](CONTRIBUTING.md) for the full guidelines. In brief:

- Lessons are standalone Markdown files (`Lesson-NN-<Topic>.md`, labs
  `Lab-NN-<Topic>.md`) following the surrounding course's structure. Grade
  every claim, cite primary sources with document number, release/version
  and link, never invent references, and use synthetic identities only. When
  adding or renaming a lesson, update the course roadmap and links.
- Toolkit code: Python ≥ 3.11, standard library only, offline-first (no
  network calls or telemetry), type hints and docstrings to match the
  existing style, and a test for every behavior change. Run the suite before
  submitting. Do not add features for unauthorized interception, subscriber
  tracking or bypassing telecom security.
- Workflow: open an issue for larger changes, keep changes focused, verify
  Markdown links still resolve and the test suite passes, then submit a pull
  request explaining what changed and why. Do not commit local databases,
  virtual environments, caches, or the nested `5G-Network-Security/.git`
  data.

## Security reporting

Report vulnerabilities in the `raven` package (e.g. SQL injection paths,
unsafe deserialization, file-handling flaws) **privately** — via GitHub's
"Report a vulnerability" under the repository's Security tab, or by
contacting the maintainer through the linked GitHub profile — with the
affected version, a minimal reproduction and the impact. See
[`SECURITY.md`](SECURITY.md) for scope: content disagreements about standards
or research claims belong in a normal issue, requests for operational
surveillance guidance are out of scope, and issues in the nested
`5G-Network-Security` repository belong to that repository.

## License

Released under the MIT License. See [`LICENSE`](LICENSE).

## Acknowledgements

The courses and toolkit are authored and maintained by
[Pankaj Mourya](https://github.com/pankajmourya007) (see [`LICENSE`](LICENSE)).
Standards references belong to their respective publishers: 3GPP/ETSI
specifications, IETF RFCs, NIST publications, GSMA documents, and the CVE
Program. This repository is an independent educational project and is not
affiliated with, or endorsed by, any of them.

---

*Suggested repository description (for the GitHub "About" panel): Evidence-graded 5G and cellular security research — architecture, protocols, subscriber identity (IMSI/SUPI/SUCI), rogue base station detection, red-team methodology and telecom forensics (2G–5G), plus the offline `raven` toolkit. Suggested topics: `5g-security`, `cellular-security`, `telecom-security`, `imsi`, `suci`, `supi`, `3gpp`, `threat-modeling`, `detection-engineering`, `telecom-forensics`, `security-research`, `open-ran`.*

