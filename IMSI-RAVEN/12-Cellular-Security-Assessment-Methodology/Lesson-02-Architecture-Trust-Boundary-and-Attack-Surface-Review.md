# Lesson 02: Architecture, Trust-Boundary, and Attack-Surface Review

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Perform a document-based architecture review: inventory components/interfaces, annotate the five trust boundaries (TB-1…TB-5), and record security assumptions per boundary.
2. Derive an attack-surface register from the architecture (entry points, identity-bearing flows, custody points, unaudited paths) with each item owner-attributed.
3. Identify architectural review questions per generation (SA/NSA/EPS/legacy) and per population path set, without testing anything.
4. Detect the standard architecture-review findings: unauthenticated premises, presentation before authentication, custody concentration, unprotected transport, interworking reversion, and configuration-truth gaps.
5. Produce a fictional review report section: reviewed artefacts, boundary map, surface register, findings with evidence grades, and open questions.
6. Explain how the review hands off to protocol review (Lesson 03), validation (Lesson 04), and reporting (Lesson 05).

## 2. Introduction

Architecture review is the first technical phase of an assessment and the cheapest place to prevent error: questions asked of a diagram cost nothing compared with questions asked of production telemetry. Its product is not a verdict but a structured register: what exists, what crosses which boundary, what is assumed, what bears identity, what is unattributed. Modules 01-06 trained every component of that register; this lesson trains executing it as a coherent review.

## 3. Technical Background

### 3.1 Review inputs (artefacts)

Architecture descriptions (operator or specification-based), interface inventories, plan data extracts, roaming/interworking configurations, security-profile summaries, and identity-flow documentation. Reviews of real systems require the authorisation of Lesson 01; all worked material here is fictional.

### 3.2 The review procedure (documentary)

1. **Inventory:** components, interfaces, peers, data stores, external connections (TB boundary map from Module 01 Lesson 05).
2. **Annotate boundaries:** TB-1 air; TB-2 RAN-internal; TB-3 RAN-core; TB-4 core/home; TB-5 inter-operator. For each crossing: what is carried, what protection is assumed, what artefact evidences it.
3. **Trace identity flows:** permanent, temporary, concealed presentations; where each is created, transformed, stored, resolved (Module 02 register).
4. **Trace key/custody flows:** vectors, contexts, mappings, translations (Module 04 arrows; Module 11 custody).
5. **Trace authentication events:** where AKA runs, where outcomes are recorded, where confirmation exists (5G).
6. **Trace configuration truth:** plan, steering, admission, retention (who owns; how current).
7. **Derive surfaces:** §3.3.

### 3.3 Attack-surface register derivation

From the annotated architecture, each item is one line: Surface ID | description | boundary | identity/data classes | adversary lanes (A/B/C/D/E/F) | owner | evidence artefact | status (open/assumed-protected/unknown).

Sources of items: entry points (radio edge, interconnection, management); identity-bearing flows (P3 classes, mappings); custody points (key stores, binding stores, logs); unaudited paths (translation functions, O&M); configuration dependencies (allow-lists, admission, retention).

### 3.4 Standard review findings (template set)

- **AF-1 Unauthenticated premise unmanaged:** broadcast trust (TB-1) without downstream closure verification (SUCI/path) - a finding about the assessment object's protections, not the fact of the premise.
- **AF-2 Presentation before authentication:** P3 conditions reachable without documented restraint (legacy columns, request policy).
- **AF-3 Custody concentration:** stores holding multi-class bindings without retention/access evidence.
- **AF-4 Unprotected transport:** TB-2/TB-3/TB-4 crossings without evidenced domain protection.
- **AF-5 Interworking reversion:** paths admitting weaker columns without population-scoped inventory.
- **AF-6 Configuration-truth gap:** plan/steering/retention data stale or ownerless.
- **AF-7 Classification gap:** architecture report labels regimes wrongly (NSA as SA etc.).

Each finding: artefact, boundary, grade, owner, and the question that would close it.

### 3.5 Review questions by generation/population

SA handset path: SUCI provisioning evidence? 5G-GUTI lifecycle? fallback admission? NSA district: EPS rows and anchoring evidence? GSM fleet: admission basis and sunset? Roaming: SEPP/peer policy? Each population row must be answered or marked open - the per-population discipline (Module 01 Lesson 08) applied to review.

## 4. Architecture and Internal Working

### 4.1 Workflow

Artefact intake -> boundary annotation -> flow traces (§3.2) -> surface register derivation -> findings template application -> open-question list -> handoff (protocol review, validation, reporting).

### 4.2 Evidence grading in review

Every finding statement carries S/I/X/D/H (Module 08 Lesson 05): a specification fact (S), a configuration-dependent observation (I - requires artefact), a demonstrated class (X), a documented incident class (D), or a hypothesis (H). Review outputs are predominantly S and I; X/D enter only via cited literature, never via assertion.

### 4.3 Reusing the course registers

The review cross-references previously built registers rather than inventing new ones: SB/TB interface map (Module 01), ID register (Module 02), T-records (Module 08), PSR/SS registers (Module 09), DS/indicator registers (Module 10), FA/RA registers (Module 11). A review finding cites the register ID it instantiates - traceability from architecture to evidence.

### 4.4 What review cannot do

It cannot verify configuration realisation (that is validation, Lesson 04, with operator artefacts); it cannot measure prevalence; it cannot prove a rogue cell existed in the past. It produces the *question set and surface map* those later phases consume.

## 5. Architecture Diagram

```mermaid
flowchart LR
    ART["Artefacts<br/>(architecture, inventories, config summaries)"]
    BMP["TB boundary annotation"]
    FLOW["Flow traces<br/>identity/key/auth/config"]
    SURF["Surface register<br/>(owner, evidence, status)"]
    FIND["Findings (AF-1..AF-7)<br/>graded"]
    OPEN["Open-question list"]
    HAND["Handoff: protocol review / validation / reporting"]
    ART --> BMP --> FLOW --> SURF --> FIND --> OPEN --> HAND
```

*Figure 1 - Review workflow; each stage cites register IDs from earlier modules.*

```mermaid
flowchart TB
    subgraph BOUND["Boundary map (review core)"]
        direction TB
        TB1["TB-1 air: broadcast premise, P3 branch"]
        TB2["TB-2 RAN internal: platform/O&M"]
        TB3["TB-3 RAN-core: relay/key delivery"]
        TB4["TB-4 core/home: vectors, stores, resolution"]
        TB5["TB-5 inter-operator: roaming/interconnect"]
    end
    Q["Per crossing: carried? protected? evidenced by whom?"]
    BOUND --> Q
```

*Figure 2 - The five boundaries and the per-crossing question triple.*

## 6. Cellular Technologies Involved

The review spans all generations as populations: 5G SA functions and SBI, NSA/EPS anchoring, UMTS/GSM retained columns, roaming, and interworking. Per-generation property tables (Modules 01-06) supply the rows; this lesson supplies the procedure that walks them.

## 7. Protocols and Interfaces

Interface families cited per crossing: Um/Uu procedures, S1AP/NGAP, Diameter/SBI/MAP paths, O&M. No message contents are analysed here (that is Lesson 03's protocol review); the architecture review records only which families cross which boundary carrying which data classes.

## 8. Authentication and Security Mechanisms

Review records mechanisms as assumptions with evidence status: AKA walls (mutual, home-confirmed), SUCI presentation, temporary lifecycle, domain transport protection, peer authentication, and the broadcast non-authentication premise. Each is marked assumed-protected (with artefact), verified (with artefact), or unknown - the three statuses that replace adjectives.

## 9. Attack Surface Analysis

The register derived in §3.3 *is* this section's content for any engagement; the lesson's own surfaces:

- RV-1 Boundary mis-annotation (wrong TB).
- RV-2 Flow omission (translation, O&M, logs).
- RV-3 Premature finding (H stated as I).
- RV-4 Register untraceability (no owner/artefact).
Controls in §13.

## 10. Threat Model

- **Assessment objects:** the estate's architecture as documented (populations and columns per Lesson 01 scope).
- **Review adversaries (error classes):** boundary confusion (RV-1), incomplete flow tracing (RV-2), premature certainty (RV-3), untraceable findings (RV-4).
- **Stakeholder perspective:** operator (defence priorities), assessor (evidence), auditor (traceability), affected users (privacy implications of data classes in flows).
- **Assumptions under test:** artefacts current; registers reused correctly; grades attached; open questions honoured.

## 11. Documented Vulnerabilities and Research

- **Standardised architecture facts:** the boundary structure and property tables are specification-derived (Modules 01-06 TS families).
- **Established review practice:** trust-boundary and attack-surface analysis is standard security-assessment methodology.
- **Documented finding classes:** AF-1…AF-7 are drawn from the course's own graded record (e.g., unanchored-attribution workflows, transport-profile findings, interworking compositions), not from asserted incidents.
- **Implementation-dependent:** every configuration-dependent row until validated with operator artefacts.
- **Negative:** review alone never grades an estate; it produces questions and surfaces.

## 12. Offensive Security Research Perspective

Adversarial review asks how a competent attacker or defender would *misread* this architecture beneficially: which crossing is assumed protected without artefact? Which flow is missing from the diagram? Which population label is wrong? Which register row has no owner? The skill is disciplined suspicion of the documentation, not of the network - the safest form of adversarial thinking this course teaches.

## 13. Defensive Security Analysis

- RV-1: mandatory TB labels on every crossing with the Module 01 Lesson 05 map as authority.
- RV-2: checklist of commonly omitted flows (translation logs, O&M, key stores, paging, roaming halves).
- RV-3: mandatory grade + status (assumed/verified/unknown) per statement.
- RV-4: one line per surface with owner + artefact + register ID.
- Handoff criteria: open questions listed with owners before Lesson 03 begins.

## 14. Detection and Mitigation

Detection of review errors: second-reviewer walk of the boundary map and surface register against the artefacts; register-ID traceability check. Mitigation: re-annotate, re-trace, or downgrade status. Retest trigger: any architecture change reopens the affected rows.

## 15. Research Exercise

1. For the fictional engagement from Lesson 01 Exercise 1, produce the boundary map (TB-1..TB-5 crossings with carried classes and protection status assumed/verified/unknown).
2. Derive a ten-line surface register with owners and register IDs (ID-, T-, PSR-, DS-, FA- families as applicable).
3. Write three AF-style findings from your register with grades and closing questions.
4. Per-population row: SA handsets / NSA district / GSM fleet / roaming users - answer or mark open for each review question in §3.5.

## 16. Example Scenarios

### Scenario A - Boundary mis-annotation caught

A draft treats S1 key delivery as TB-1. Correction: TB-3 custody arrow (Module 04 Lesson 03); finding RV-1 corrected; affected surface re-owned. **Lesson:** boundary errors invert controls.

### Scenario B - Translation function missing

N26 translation logs absent from flows: RV-2 finding; register row added (TB-4 custody, E-lane, retention question). **Lesson:** reviewed architecture must include the seams.

### Scenario C - Premature finding

"SUCI not provisioned" asserted from architecture absence of evidence: downgraded to H/open question until provisioning artefact requested (Lesson 04 validation).

### Scenario D - Register traceability

Every surface line cites an earlier register ID; review accepted. **Lesson:** the register is the audit trail.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Boundary annotation | Assigning TB-1..TB-5 to every interface crossing |
| Flow trace | Documented path of identity, key, authentication, configuration data |
| Status (assumed/verified/unknown) | Evidence state replacing adjectives |
| Surface register | Owner-attributed, evidence-linked list derived from architecture |
| AF-1..AF-7 | Standard finding templates |
| RV-1..RV-4 | Review error surfaces |

## 18. Technical Interview Questions

1. What five boundaries organise the review, and what crosses each?
2. Why is identity-flow tracing separated from key-flow tracing?
3. Which findings are TB-1 (presentation) and which are TB-2..TB-5 (custody/transport)?
4. What does "assumed-protected" vs. "verified" mean, and which artefact moves one to the other?
5. How does the review hand off to protocol review and validation?
6. Why can review never prove a historical rogue-cell event?
7. Which register IDs would a SUCI-provisioning finding cite?

## 19. Knowledge Assessment

**Short answers:**

1. Name the five trust boundaries.
2. What status values replace adjectives?
3. Which flow families must be traced (four)?
4. Which finding template covers interworking reversion?

**Applied:**

5. Annotate: "AMF receives SUCI from gNodeB" (boundaries and classes).
6. Grade: (a) "S1 has no IPsec profile evidenced" (AF-4, I); (b) "SUCI wall means no tracking" (classification error - privacy rows); (c) "Translation logs retained 18 months" (custody/retention finding, TB-4).

**Answer-key outline:** (1) TB-1 air; TB-2 RAN internal; TB-3 RAN-core; TB-4 core/home; TB-5 inter-operator. (2) assumed-protected / verified / unknown. (3) identity, key/custody, authentication events, configuration truth. (4) AF-5. (5) TB-1 concealed presentation (SUCI) relayed TB-3; classes: concealed, network context. (6) As above with grades.

## 20. Summary

Architecture review is documentary discipline: boundary-annotate, trace four flow families, derive an owner-attributed surface register traceable to earlier course registers, apply standard finding templates with mandatory evidence grades and statuses, and hand off an open-question list. It cannot validate configuration or prove history - by design. Lesson 03 now moves from architecture to protocol-level review.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23501.htm
2. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
3. 3GPP TS 33.401, *SAE Security architecture* - https://www.3gpp.org/ftp/Specs/html-info/33401.htm
4. 3GPP TS 36.413, *E-UTRAN; S1AP* - https://www.3gpp.org/ftp/Specs/html-info/36413.htm
5. 3GPP TS 38.413, *NG-RAN; NGAP* - https://www.3gpp.org/ftp/Specs/html-info/38413.htm

**Research context**

6. Telecom security-assessment methodology and documented findings classes are reviewed at class level in Module 15. No estate-specific finding is asserted in this lesson.

---
