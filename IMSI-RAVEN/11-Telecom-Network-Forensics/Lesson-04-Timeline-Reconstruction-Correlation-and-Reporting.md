# Lesson 04: Timeline Reconstruction, Correlation, and Reporting

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Normalise heterogeneous record timestamps into one timeline: source conventions, timezones, precision, and skew handling with documented conversions.
2. Build a synthetic event timeline from mixed record families (radio observation, UE log, core records, plan data) with per-event provenance and confidence.
3. Correlate events across sources at stated tolerance windows, distinguishing coincidence, mechanism-consistent correlation, and supported causation claims.
4. Distinguish what a timeline supports (sequence, co-occurrence, interval containment) from what it does not (causation, identity, intent) without further evidence.
5. Write a forensic report section: finding statement, artefact table, method, limitations, non-conclusions, confidence level (Module 10 vocabulary).
6. Peer-review a report for the five classic timeline defects: unsynchronised sources, timezone shifts, gap-as-continuity, correlation-as-causation, and metadata-as-person.

## 2. Introduction

A timeline is the forensic instrument that turns scattered records into an explanatory sequence - and the instrument that most easily manufactures false certainty. Two records ten seconds apart may be one event seen by two systems, two unrelated events, or one event whose clocks disagree by minutes. The professional difference is method: documented normalisation, stated tolerance, graded correlation, and explicit non-conclusions.

This lesson exercises the full chain on synthetic data before Module 11 Lesson 05's lawful-interception boundaries and Module 12's assessment methodology build on it.

## 3. Technical Background

### 3.1 Time-source properties

Each record family carries time with: a source clock (network element, gateway, device, analyst system), a synchronisation mechanism (GNSS-disciplined, NTP, local, unknown), a precision (seconds, milliseconds, event-triggered), and a convention (UTC vs. local, epoch vs. formatted). A timeline without a time-source table is fiction - the Module 07 Lesson 01 observation-limit discipline applied to records.

### 3.2 Normalisation rules

- Convert all to one declared scale (UTC, stated precision).
- Record conversion per source (offset, method) - never silently.
- Preserve original values alongside converted ones (evidence rule, Lesson 01).
- Quantise to the coarsest source precision before ordering near-simultaneous events.
- Flag unknown-sync sources as low temporal confidence.

### 3.3 Correlation vocabulary (three levels)

- **Coincidence:** events within tolerance without mechanism evidence.
- **Mechanism-consistent correlation:** events related by a stated protocol/architecture mechanism (e.g., attach request at UE and registration record at core within expected latency) with the mechanism cited.
- **Supported causation:** requires exclusion of alternatives and independent evidence - the rarest level; most forensic claims stop at level 2.

### 3.4 The synthetic event set

Fictional operator FICT-OP; all labels fabricated.

| t (source) | Source | Event | Classes |
| --- | --- | --- | --- |
| 10:00:02 (UE) | Device log | Try attach, cell claim X-10 | temporary |
| 10:00:00 (core, UTC) | Serving records | Registration accepted, GUTI G-201 issued | temporary, context |
| 10:04:12 (core) | Cell records | Serving cell X-10 window ends | network |
| 10:20:00 (radio) | Passive observation | Broadcast from X-11, plan mismatch | network |
| 10:20:01 (UE) | Device log | Attach attempt X-11 | temporary |
| 10:21:05 (core, UTC) | Serving records | AKA failure class: response mismatch at X-11 | outcome |

Normalised (after documented conversion): UE log timestamps are ~+2 s ahead of core UTC (fictional skew); ordering yields: registration accepted (10:00:00) → UE attach try (≈10:00:00 corrected) → cell window end (10:04:12) → plan-mismatch broadcast (10:20:00) → UE attach attempt (10:20:01) → AKA response mismatch (10:21:05).

### 3.5 Reading the synthetic timeline

Supported: sequence and co-occurrence; mechanism-consistent correlation between UE attach attempt and AKA failure within expected latency (mechanism: attach → AKA exchange). Unsupported without more: that X-11 was rogue (plan mismatch is an indicator, not attribution - Module 10), that the earlier X-10 service and later X-11 attempt involved the same physical location, that the failure was caused by anything beyond the stated class, or any person identity. The X-11 cluster matches the Module 10 "monitor/escalate candidate" pattern pending records-absence checks - a disposition statement, not a verdict.

## 4. Architecture and Internal Working

### 4.1 Timeline pipeline

Intake (records with source metadata) -> time-source table -> normalisation (documented conversions) -> event extraction (typed: identity class, network, outcome) -> ordering with precision quantisation -> correlation assessment (coincidence/mechanism/causation with citations) -> narrative construction (sequence statements only) -> report (findings, artefacts, limits).

### 4.2 Event typing rules

Every event row carries: identity classes present, network/context identity, outcome class (normal/failure class), source and temporal confidence. Rows missing types are returned to intake - the four-question discipline of Lesson 02 §4.2 applied in sequence form.

### 4.3 Gap and interval logic

Absence of rows between two events is a gap with a completeness question (retention, filters, source coverage - Lesson 01). Interval containment (address usage, cell windows) is computed before adjacency claims. "No event" is never inferred from "no row" without the argument; conversely a plan-mismatch broadcast at 10:20 does not establish gap content 10:04-10:20 either.

### 4.4 Correlation at tolerance

Each correlation states tolerance (latency window), mechanism (protocol/architecture step), and alternatives (clock skew, unrelated coincident activity, duplicate logging). Only mechanism-consistent pairs with excluded alternatives advance.

## 5. Architecture Diagram

```mermaid
flowchart LR
    IN["Records intake<br/>(source metadata)"]
    TS["Time-source table"]
    NORM["Normalised events<br/>(converted, quantised)"]
    TYP["Typed events<br/>(classes, context, outcome)"]
    ORD["Ordered timeline"]
    CORR["Correlation<br/>(coincidence/mechanism/causation)"]
    NARR["Sequence narrative"]
    REP["Report + limits"]
    IN --> TS --> NORM --> TYP --> ORD --> CORR --> NARR --> REP
```

*Figure 1 - Timeline pipeline; each stage leaves an artefact.*

```mermaid
flowchart TB
    subgraph LEVELS["Correlation levels"]
        direction TB
        L1["Coincidence (tolerance only)"]
        L2["Mechanism-consistent (cited mechanism)"]
        L3["Supported causation (alternatives excluded + independent evidence)"]
        L1 --> L2 --> L3
    end
    NOTE["Most claims stop at L2 - state the level"]
    LEVELS ~~~ NOTE
```

*Figure 2 - The three-level vocabulary.*

## 6. Cellular Technologies Involved

Mixed sources span regimes: UE logs (device), broadcast observation (radio), serving records (core), plan data (governance). Interworking episodes add translation rows whose timestamps derive from different systems - a skew class analysts must table. 5G adds home-confirmation outcomes (a distinct event class from local mismatch).

## 7. Protocols and Interfaces

Events derive from interfaces mapped in Module 01 Lesson 05 (Um/Uu procedures, S1AP/NGAP, S6a/Nudm, MAP) plus observation and plan sources. Latency windows for mechanism-consistent correlation are architecture properties (relay and processing steps), stated qualitatively; no message detail is used.

## 8. Authentication and Security Mechanisms

Timeline events include AKA outcome classes, but the timeline cannot establish *why* an outcome occurred (fault/attack/provisioning) without custody correlation (Module 04 Lesson 05; Module 10 flow). Nor does any ordering show authentication occurred before identity presentation (it never does at bootstrap - Module 01 ordering is a phase fact, not a timeline inference). Timeline integrity (hash, provenance) is Lesson 01 custody applied to derived artefacts.

## 9. Attack Surface Analysis

- TL-1 Time-source surface (unknown sync, unrecorded conversion).
- TL-2 Ordering surface (precision quantisation, near-simultaneous ties).
- TL-3 Gap surface (continuity inferred from omission).
- TL-4 Correlation surface (coincidence promoted to causation).
- TL-5 Identity surface (metadata events read as persons).
- TL-6 Provenance surface (derived timeline without artefacts).
Each has a control in §13.

## 10. Threat Model

- **Investigated adversary (B/C):** shapes which events exist; does not control records or clocks in this model (clock skew comes from systems, not adversary - unless a compromised system is in scope, which is the C lane and must be named).
- **Analytical adversary:** timeline errors (TL register) - the lesson's subject.
- **Custody adversary:** record/derived-artefact tampering at stores (D/E lanes; Lesson 01 controls).
- **Privacy subjects:** persons represented in events; reporting minimisation applies (PIA).
- **Assumptions under test:** time-source table complete; conversions documented; completeness arguments for gaps; correlation level stated; classes typed.

## 11. Documented Vulnerabilities and Research

- **Established:** digital-forensic timeline practice (normalisation, provenance, gap logic) is standard professional method; clock-skew and NAT/temporal ambiguity classes are documented in forensic literature.
- **Standardised structure:** event semantics per Module 06 TS families.
- **Documented class:** records/custody exposures (TB-4/TB-5) affecting timeline trustability.
- **Implementation-dependent:** per-estate source sync and retention.
- **Negative:** no timeline alone proves causation or identity; correlation levels exist to prevent that overclaim.

## 12. Offensive Security Research Perspective

Self-adversarial review of every timeline claim: Which source's clock could shift this ordering? Which gap hides rows? Which correlation lacks a cited mechanism? Which statement names a person where a context is all the data support? The method produces defensible narratives by subtraction - claims removed until the remainder is artefact-backed.

## 13. Defensive Security Analysis

- TL-1: time-source table mandatory; unknown-sync flagged low temporal confidence.
- TL-2: quantise to coarsest precision; ties resolved by mechanism or left unordered.
- TL-3: completeness statement per gap.
- TL-4: correlation level + mechanism citation required.
- TL-5: class labels and metadata-language templates.
- TL-6: derived artefacts hashed and linked to originals.

## 14. Detection and Mitigation

Detection of timeline defects: replay by second analyst, source-clock cross-check, gap audit, correlation-level audit. Mitigation: correct conversion, downgrade claim level, or return. Derived-artefact integrity follows Lesson 01 custody.

## 15. Research Exercise

1. Extend §3.4 with a plan-record event and a translation-log row (fabricated), then re-normalise and re-order.
2. For the X-11 cluster, write: two supported statements, two mechanism-consistent correlations with cited mechanisms, and the list of non-conclusions.
3. Identify the correlation in your timeline that would be *coincidence* only, and the artefact that could raise it one level.
4. Peer-review a deliberately flawed draft paragraph you write yourself (contains at least three TL defects), then correct it.

## 16. Example Scenarios

### Scenario A - Normalised timeline accepted

Time-source table + documented conversions + typed events + level-stated correlations => internal review passes; narrative contains only supported sequence statements. **Lesson:** method artefacts carry the report.

### Scenario B - Timezone shift defect

A draft orders events one hour wrongly after an unconverted local timestamp; the review catches it via the time-source table. Correction: convert, reorder, restate affected correlations. **Lesson:** TL-1/TL-2.

### Scenario C - Gap-as-continuity defect

"Serving continued from 10:04 to 10:20" is refuted by missing rows; corrected to "no rows; continuity unresolved pending completeness". **Lesson:** TL-3.

### Scenario D - Correlation-to-causation defect

"AKA failure after broadcast proves the cell caused it" is downgraded to mechanism-consistent (attach -> AKA) with alternatives listed (provisioning, UE fault, unrelated). Causation would need custody evidence. **Lesson:** TL-4.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Causation (supported) | Level-3 claim after alternatives excluded with independent evidence |
| Coincidence | Events within tolerance without mechanism evidence |
| Gap completeness | Argument that missing rows would have existed if events had occurred |
| Mechanism-consistent | Events joined by a cited protocol/architecture step within latency tolerance |
| Normalisation | Documented conversion to a single time scale/precision |
| Sequence narrative | Story limited to supported ordering statements |
| Time-source table | Per-source clock, sync, precision, convention record |

## 18. Technical Interview Questions

1. Which metadata must accompany every timestamp before it enters a timeline?
2. Why is event typing (identity class, outcome class) prior to ordering?
3. State the three correlation levels and what evidence raises one to the next.
4. How are gaps represented honestly?
5. What makes a correlation "mechanism-consistent" rather than coincidence?
6. Which timeline claims never become supported by more rows alone?
7. How does a report's confidence vocabulary (Module 10) map onto timeline levels?

## 19. Knowledge Assessment

**Short answers:**

1. What conversion must be recorded for each source?
2. Which level does "attach attempt then AKA failure within expected latency" occupy?
3. What is a gap's missing argument called?
4. Which two claims are outside any timeline's power?

**Applied:**

5. Given the normalised set, state one statement at each correlation level (or explain why level 3 is unavailable).
6. Grade: (a) "X-11 was rogue at 10:20"; (b) "UE attach attempt and AKA failure are mechanism-consistent within latency"; (c) "G-201 issued at 10:00".

**Answer-key outline:** (1) Offset/timezone/precision/method. (2) Level 2 (mechanism cited). (3) Completeness argument. (4) Content and person identity. (5) L1 example; L2 with mechanism; L3 unavailable without custody evidence. (6) (a) rejected as attribution; (b) supported L2; (c) supported (temporary-identity issuance event).

## 20. Summary

Timeline reconstruction is applied custody: time-source tables, documented normalisation, typed events, gap honesty, and three-level correlation vocabulary produce narratives whose every sentence is artefact-backed. Reporting adds the confidence vocabulary and non-conclusions of Module 10. Lesson 05 now addresses the lawful-interception boundary and the governance distinctions foregrounded in this module's plan.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
2. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
3. 3GPP TS 36.413, *E-UTRAN; S1AP* - https://www.3gpp.org/ftp/Specs/html-info/36413.htm
4. 3GPP TS 38.413, *NG-RAN; NGAP* - https://www.3gpp.org/ftp/Specs/html-info/38413.htm
5. 3GPP TS 23.003, *Numbering, addressing and identification* - https://www.3gpp.org/ftp/Specs/html-info/23003.htm

**Research context**

6. Digital-forensic timeline methodology and telecom records-analysis literature are reviewed with full, verified citations in Module 15. All timelines in this lesson are fabricated training data.

---
