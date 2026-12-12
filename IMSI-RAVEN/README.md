# IMSI-RAVEN — IMSI Catcher Research, Cellular Threat Analysis and Detection

## 1. Purpose

IMSI-RAVEN is a structured, research-oriented educational course on subscriber-identity privacy in cellular networks. It teaches how second-generation (2G), third-generation (3G), fourth-generation (4G) and fifth-generation (5G) systems identify subscribers, how that identity can be exposed to a rogue base station (the technology commonly called an *IMSI catcher*), how published research has characterised the underlying protocol weaknesses, and how operators, device implementers and researchers detect and mitigate identity exposure.

The course is organised around professional cellular security research rather than around any single tool. By completion, the learner should be able to:

1. Explain Global System for Mobile Communications (GSM), Universal Mobile Telecommunications System (UMTS), Long Term Evolution (LTE) and 5G System (5GS) architecture from a security perspective, including the Radio Access Network (RAN), the core network, and the trust boundaries between them.
2. Distinguish permanent subscriber identities (International Mobile Subscriber Identity (IMSI) and Subscription Permanent Identifier (SUPI)), temporary identities (Temporary Mobile Subscriber Identity (TMSI) and Globally Unique Temporary Identifier (GUTI)), equipment identities (International Mobile Equipment Identity (IMEI)) and concealed identities (Subscription Concealed Identifier (SUCI)).
3. Explain cellular Authentication and Key Agreement (AKA), security contexts, ciphering and integrity protection for each generation, and the assumptions each mechanism depends upon.
4. Model rogue-base-station threats at the level of architecture, prerequisites and impact, clearly separating standard-specified behaviour, implementation-dependent behaviour, experimentally demonstrated research, documented incidents and hypothetical scenarios.
5. Evaluate detection claims rigorously, including false positives, false negatives and detection confidence, and design defensive validation using synthetic data and authorised isolated laboratory environments only.

## 2. Scope and boundaries

This is a theoretical, analytical and educational research initiative. It is **not** a software project. IMSI-RAVEN does not provide code, build instructions for operational equipment, configuration procedures for transmitting cellular signals, or instructions for intercepting private communications, harvesting subscriber identities, tracking persons, or interfering with public networks.

All examples use fictional operators, synthetic subscriber identities and simulated architectures. Discussion of restricted techniques is limited to technical background, architecture, threat modelling, documented research findings, detection indicators and defensive countermeasures, consistent with academic and standards-body publications. See [SAFETY-AND-ETHICS.md](SAFETY-AND-ETHICS.md).

## 3. Relationship to existing projects in this repository

The repository also contains two other course collections and a small toolkit. No existing file is modified by IMSI-RAVEN; it is a sibling directory.

| Existing material | Coverage | Relationship to IMSI-RAVEN |
| --- | --- | --- |
| `5G-Network-Security/` | 5G fundamentals, 5G core, protocols, SUPI/SUCI introduction, call tracing, forensics survey, detection and defence (12 modules) | Provides 5G context. IMSI-RAVEN extends coverage backwards to 2G/3G legacy identity exposure, which is where the classic IMSI-catcher threat originates, and treats detection as a dedicated research discipline. |
| `5G-RAVEN/` | 5G red-team fundamentals, architecture and trust boundaries, protocol security, identity and authentication, forensics, case studies (15 modules) | Provides offensive-research framing for 5G. IMSI-RAVEN differs in focus: subscriber identity as the primary asset, rogue base stations as the primary threat, and multi-generational analysis from GSM to 5G-Advanced and 6G directions. |
| `5g-raven-tool/` | Python software project (CLI, analysis modules, tests) | Out of scope for IMSI-RAVEN, which is documentation-only by design. |
| Early beginner notes (`5G_Network_Security_Lesson_01.md`, `lesson-02-sim-imsi-supi-suci.md`, `Resolution.md`, local only) | Introductory explanations of IMSI, SUPI, SUCI and a first definition of an IMSI catcher | Useful orientation. IMSI-RAVEN replaces the informal treatment with specification-referenced material and does not depend on these drafts. |

## 4. Topics addressed that prior material does not cover in depth

- 2G GSM and 3G UMTS architecture, signalling and identity procedures, and why their security assumptions persist through interoperability and fallback.
- IMSI-catcher history, architecture and operating concepts as a dedicated subject (Module 03), separated from general 5G offensive research.
- Rogue base stations as a distinct research area: cell selection and reselection, broadcast information, network impersonation threat models and authentication downgrade (Module 05).
- A dedicated detection-science module covering observation methodology, confidence assessment, false-positive/false-negative analysis and operator-side detection (Module 10).
- Identification of documented research versus theoretical possibility as an explicit, repeated evaluation step in every threat and case-study lesson.

## 5. Course structure

The course contains fifteen numbered modules. Each module contains individually numbered Markdown lesson files using the convention `Lesson-NN-<Topic>.md`.

| Module | Title | Focus |
| --- | --- | --- |
| 01 | Cellular Network Fundamentals | Generations, RAN and core evolution, trust boundaries |
| 02 | SIM and Subscriber Identity | IMSI, IMEI, TMSI, GUTI, SUPI, SUCI, assignment and protection |
| 03 | IMSI Catcher Fundamentals | Definition, history, architecture, legitimate vs. rogue comparison |
| 04 | Cellular Authentication and Encryption | GSM-AKA, UMTS-AKA, EPS-AKA, 5G-AKA, key hierarchies |
| 05 | Rogue Base Station Security | False base stations, downgrade, network selection manipulation |
| 06 | Cellular Protocol Security | NAS, RRC, NGAP, GTP, Diameter, IMS, service-based interfaces |
| 07 | Software-Defined Radio and RF Research | SDR fundamentals, receive-only research, laboratory safety |
| 08 | IMSI Catcher Attack-Surface Research | Documented techniques, structured per technique |
| 09 | Cellular Privacy and Identity Threats | Tracking threat models, metadata, location privacy |
| 10 | IMSI Catcher Detection Research | Observation, indicators, confidence, false positives/negatives |
| 11 | Telecom Network Forensics | Records, logs, correlation, evidence handling |
| 12 | Cellular Security Assessment Methodology | Authorised assessment planning, scope, validation, reporting |
| 13 | Telecom Security Tools and Hardware | Research equipment evaluated theoretically |
| 14 | Advanced 5G Cellular Security | SUCI deployment, Open RAN, slicing, roaming, 5G-Advanced, 6G |
| 15 | Research Case Studies | Verifiable published research and documented incidents |

Foundational documents at the project root are `COURSE-ROADMAP.md` (lesson-by-lesson progress checklist), `GLOSSARY.md`, `REFERENCES.md`, `RESEARCH-METHODOLOGY.md`, `ATTACK-SURFACE-MAP.md` and `SAFETY-AND-ETHICS.md`. Their completion state is tracked in the roadmap; they are introduced in the foundation and reference batches and expanded as lessons are completed.

## 6. Learning progression

1. **Normal operation first (Modules 01–02).** Architecture, identities and procedures are explained as designed, before weaknesses are discussed. A weakness cannot be evaluated without the mechanism it affects.
2. **Security mechanisms (Module 04, prepared by Modules 01–02).** Authentication and encryption are studied per generation, with explicit trust assumptions.
3. **Threat subject (Modules 03 and 05).** IMSI catchers and rogue base stations are defined, compared with legitimate infrastructure, and modelled at architectural level.
4. **Protocols and research posture (Modules 06–08).** Protocol-level analysis and structured review of documented techniques, with evidence grading for every claim.
5. **Privacy, detection and forensics (Modules 09–11).** Impact analysis, detection science and evidence-based investigation using synthetic records.
6. **Professional practice and frontiers (Modules 12–15).** Authorised assessment methodology, tool evaluation, advanced 5G/6G topics and verifiable case studies.

## 7. How to use this course

1. Follow lessons in numerical order within each module, as instructed by [COURSE-ROADMAP.md](COURSE-ROADMAP.md).
2. Define unfamiliar abbreviations using [GLOSSARY.md](GLOSSARY.md) and the *Important Terminology* section of each lesson.
3. Verify technical claims against the primary references listed at the end of each lesson — principally 3GPP Technical Specifications (TS) and Technical Reports (TR), ETSI documentation and peer-reviewed research.
4. Complete each lesson's *Research Exercise* using only published specifications, synthetic identifiers, simulated architectures and offline material.
5. Revisit the roadmap checklist after each lesson; lessons are generated in reviewed batches of two to three.

## 8. Evidence and accuracy policy

- Claims are graded as: **standardised** (specified in a current 3GPP/ETSI document), **implementation-dependent**, **experimentally demonstrated** (published, peer-reviewed or otherwise verifiable research), **documented incident**, or **hypothetical/theoretical**. Theoretical possibilities are never presented as confirmed vulnerabilities.
- References give the document number, title, release or version context, publication date where known, and a direct source link. References are never fabricated; unverified claims are labelled as such.
- Subscriber examples are synthetic. Fictional operators are marked explicitly (for example, "Operator Fictional-01").

## 9. Current status

Complete: all 83 lessons across Modules 01–15 and the foundation documents
are written and verified. [COURSE-ROADMAP.md](COURSE-ROADMAP.md) is the
authoritative lesson-by-lesson checklist, and [INDEX.md](INDEX.md) links every
lesson.

## 10. Safety statement

Cellular networks are regulated critical infrastructure. Transmitting cellular signals that impersonate a legitimate network, and collecting real subscriber identities, can be unlawful and can disrupt service. Research described in this course is confined to reading specifications, analysing published results, observing lawfully published or synthetic material, and working in authorised isolated environments with test credentials. See [SAFETY-AND-ETHICS.md](SAFETY-AND-ETHICS.md) for the full policy.
