# Lesson 04: Offline Analysis Tools (Scapy, Python-based analysis) and Safe Use

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Evaluate offline analysis tooling by role: packet construction/parsing libraries (Scapy-class), scripting ecosystems for tabulation/visualisation/statistics (Python scientific stack), and evidence-handling practice for derived artefacts.
2. Distinguish offline analysis (processing saved data) from packet crafting/transmission (which this course excludes entirely).
3. State safe-use rules: synthetic or authorised data only, isolated environment, no network injection, provenance and reproducibility.
4. Assess tool categories on documentation-level axes: data formats supported, determinism, dependency/security posture, and evidence suitability.
5. Grade claims that a script or library result constitutes a network finding.
6. Complete the Module 13 tool register (hardware, software, platforms, offline analysis) as one coherent instrument with a shared governance model.

## 2. Introduction

The final tool class is programmatic: libraries and scripting that turn saved captures into tables, statistics, and figures. Their professional value is reproducibility - a script documents its own method - and their professional risk is exactly the same: a script can manufacture confident-looking output from misunderstanding. This lesson evaluates the class and closes the module by assembling the complete register.

## 3. Technical Background

### 3.1 Tool register (documentation level)

| Class | Examples | Research role | Relevant data | Limits | Safe-use boundary |
| --- | --- | --- | --- | --- | --- |
| Packet parsing/construction library | Scapy (ecosystem class) | Parse/build packet structures for offline test pcaps; encapsulate documented headers | Authorised-offline or synthetic pcaps | Layer coverage varies; convenience hides errors; can also craft packets (excluded) | Parsing offline data only; no live transmission/injection |
| Scripted analysis ecosystem | Python scientific stack (tables, statistics, plotting) | Tabulate, aggregate, plot, and statistically describe records and samples | Saved records/samples with provenance | Reproducibility depends on pinned versions/seed policy; statistical overreach risk | Offline; dataset governance per PIA |
| Evidence tooling | Hashing, diffing, versioned notebooks/scripts | Preserve and document analysis method | Raw data + processing description | Custody fail if unlogged | Module 11 templates |

*Table 1 - Offline tooling at class level. No library API, code, or configuration appears in this course.*

### 3.2 Safe-use rules (normative)

- Data: synthetic or authorised-offline only; no real subscriber data in exercises.
- Environment: isolated host; no attachment to public networks.
- No injection: parsing/building structures in memory or files only - never transmitting.
- Reproducibility: pinned versions, recorded seeds, saved raw inputs, human-readable method notes.
- Outputs: every figure/table traceable to data + script version; claims follow the module's grading gates.

### 3.3 What scripted analysis can and cannot establish

Can: aggregate, compare, visualise, and make method reproducible; test parsing assumptions on synthetic data; produce the tables the course's exercises expect.

Cannot: turn metadata into content; attribute cells; prove prevalence; or make an unverified platform configuration verified.

### 3.4 Security of the tooling itself

Untrusted input handling (sample/pcap files), dependency supply chain, and sandboxing are host-security matters (Module 07 Lesson 03 awareness). Scripts processing third-party data run isolated; results become evidence only after provenance and review (Module 11 Lesson 01).

## 4. Architecture and Internal Working

### 4.1 Analysis pipeline (offline)

Saved data (hash) → parser (library class) → tabulator/statistics → figure/table → method note (script version, seeds) → review → report line with register IDs. Each stage is an artefact; the pipeline is the last instrument in the register.

### 4.2 Determinism and reproducibility

Parsing determinism (same input → same structures), analysis determinism (pinned environment, fixed seeds, stable sorting), and documentation (method note + diffable scripts). Non-deterministic output that is reported as a finding is returned unless the variance is itself documented as the result.

### 4.3 Dataset governance

Synthetic datasets are labelled; authorised-offline datasets carry provenance, retention, and access records (PIA); derived outputs are minimised (aggregation thresholds where persons could appear). No real subscriber data is used in this course's exercises.

## 5. Architecture Diagram

```mermaid
flowchart LR
    RAW["Saved data + hash"] --> PARSE["Parser (library class)"]
    PARSE --> TAB["Tabulator / statistics"]
    TAB --> FIG["Figure / table"]
    FIG --> NOTE["Method note<br/>(version, seeds)"]
    NOTE --> REV["Review"]
    REV --> REP["Report line<br/>(register IDs, limits)"]
```

*Figure 1 - Offline analysis pipeline.*

```mermaid
flowchart TB
    subgraph EXCLUDED["Excluded entirely"]
        X1["Packet transmission / injection"]
        X2["Live network interaction"]
    end
    subgraph INCLUDED["Included"]
        I1["Parsing saved structures"]
        I2["Aggregation/statistics/plots"]
        I3["Method documentation"]
    end
    INCLUDED ~~~ EXCLUDED
```

*Figure 2 - Scope of the class in this course.*

## 6. Cellular Technologies Involved

All generations' saved record families (NAS/RRC traces, S1AP/NGAP captures, Diameter/SBI records, CDR-style tables, I/Q samples) as inputs to offline processing - never as live interactions.

## 7. Protocols and Interfaces

Local data formats only (pcap classes, sample formats, tabular exports). No network interface is operated. Protocol semantics of the data are Module 06 subjects.

## 8. Authentication and Security Mechanisms

Evidence-layer properties only: provenance (data + script + environment), integrity (hashes), custody (Module 11). Host-security controls (sandboxing, dependency management) are process controls, not network authentication, and are stated as such.

## 9. Attack Surface Analysis

- OT-1 Reproducibility surface (unpinned environment, undocumented seeds).
- OT-2 Parser-assumption surface (library convenience vs. specification).
- OT-3 Statistical overreach surface (correlation dressed as proof).
- OT-4 Dataset-governance surface.
- OT-5 Host/supply-chain surface.
- OT-6 Claim surface (script output as network finding).
Controls in §13.

## 10. Threat Model

- **Actor:** authorised researcher in an isolated environment; "adversaries" are the OT failure classes plus dataset adversaries (custody/retention).
- **Assets:** reproducible method, correct parsing, governed data, accurate claims.
- **Assumptions under test:** pinned environments; provenance records; synthetic/authorised data only; no transmission; review gates.

## 11. Documented Vulnerabilities and Research

- Established: offline analysis is standard in measurement and forensic research practice.
- Standardised structure: input families are the course's verified TS-family records.
- Implementation-dependent: every library/version behaviour and every script.
- Negative: no scripted result establishes a commercial-network property or exceeds protocol ceilings.

## 12. Offensive Security Research Perspective

The adversarial question per script: could a different reasonable parsing choice change the conclusion? Record the alternative, test it if it matters, and state the sensitivity. This is the software form of the course's confounder discipline.

## 13. Defensive Security Analysis

- OT-1: environment capture + seed policy.
- OT-2: specification-backed parsing tests on synthetic controls.
- OT-3: statistical claims gated by Module 10 confidence rules.
- OT-4: PIA + labels + aggregation.
- OT-5: isolated environment; dependency hygiene.
- OT-6: register-ID citations and scope statements per output.

## 14. Detection and Mitigation

Detect analysis defects by replay in a pinned environment, second-analyst review, and sensitivity checks. Mitigate by correcting, downgrading, or returning. Evidence handling follows Module 11.

## 15. Research Exercise

1. Write a method note header for a fictional offline analysis (fields only: data hash, script version, environment, seeds, outputs, register IDs).
2. For three defensive questions, choose a tool class and justify (parser vs. statistics vs. evidence tooling).
3. Grade five claims: (a) "Scapy parsed the capture, therefore the protocol field is certain"; (b) "pinned notebook reproduces the table"; (c) "correlation coefficient proves causality"; (d) "dataset retained 90 days under PIA"; (e) "script output is a network finding".
4. Module 13 exit sheet (≤300 words): the complete register (hardware, software, platforms, offline tooling), the shared governance model, and the two boundaries (no TX, no live interaction).

## 16. Example Scenarios

### Scenario A - Reproducible result accepted

A fictional script parses synthetic NAS traces, produces a protection-state table, is pinned and seeded, and the method note is reviewed: accepted at method grade.

### Scenario B - Parser convenience error

A library's default decoding of an ambiguous field differs from the specification: the sensitivity test with the alternative parse changes one table cell; the report records both.

### Scenario C - Statistical overreach

"RAT transitions correlate with anomalies, so steering causes them" returned: correlation ≠ mechanism; needs change records and per-episode evidence (Module 10).

### Scenario D - Governance check

A derived table with per-device rows is re-aggregated before sharing (PIA threshold). **Lesson:** output minimisation is part of the tool class use.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Determinism | Same input+environment ⇒ same output |
| Method note | Human-readable record of script/environment/seeds/outputs |
| Offline analysis | Processing saved data without network interaction |
| Parser assumption | Library behaviour that may differ from specification |
| Pinned environment | Recorded, fixed tool versions for reproducibility |
| Sensitivity test | Re-running with a reasonable alternative choice to see if conclusions change |

## 18. Technical Interview Questions

1. Distinguish offline parsing from packet crafting, and state the course boundary.
2. What makes a scripted result reproducible? Name four elements.
3. Why is a parser a security-relevant component when input is untrusted?
4. Which statistical claims require Module 10 confidence discipline?
5. How is derived data minimised?
6. What does a method note contain?
7. Complete the register summary: four tool classes and their shared governance model.

## 19. Knowledge Assessment

**Short answers:**

1. Name the packet parsing library class.
2. What is the excluded capability of the class?
3. Which surface covers unpinned environments?
4. What must every output cite?

**Applied:**

5. Classify: (a) parse saved pcap; (b) send crafted packet; (c) tabulate CDR-like synthetic rows; (d) plot spectrum summary.
6. Write the two-line sensitivity statement for Scenario B.

**Answer-key outline:** (1) Scapy ecosystem. (2) Transmission/injection. (3) OT-1. (4) Register IDs + scope. (5) (a) included; (b) excluded entirely; (c) included; (d) included. (6) "Alternate parsing of ambiguous field Y changes table cell Z. Both parses recorded; conclusion unaffected in A, affected in Z."

## 20. Summary

Offline analysis tooling completes Module 13: parsing libraries, scripted statistics, and evidence tooling, governed by reproducibility, specification-backed parsing, dataset governance, and claim scoping. Module 13 as a whole now registers the complete instrument - hardware, software, laboratory platforms, offline tools - under one governance model: receive-only or isolated, documented, and always bounded by protocol ceilings. Module 15's remaining case studies and the course foundation documents complete the project.

## 21. Research References

**Standards and technical specifications**

1. Tool capabilities are documented by their own projects (not reproduced). Input record families are the verified 3GPP TS families of this project.

**Research context**

2. Offline measurement and forensic practice follows Module 07 Lesson 02B and Module 11 Lesson 01; tool-ecosystem and measurement literature is reviewed at class level in Module 15.

---
