# Lesson 02B: Receive-Only Observation and Offline Sample Analysis

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe the receive-only observation workflow: define the question → observe lawfully and passively → save raw samples with provenance → analyse offline reproducibly → report with limits and grades.
2. State the provenance record required for any saved sample set (observer/authority, band span and time source, device class and settings summary, hash, legal basis).
3. Perform offline analysis steps at concept level: spectrum estimation, burst/period detection, classification of modulation family candidates, and protocol-structure inference only to the level the samples support.
4. Apply evidence controls: ground-truth synthetic sets, second-method cross-checks, confounder notes, and explicit non-conclusions.
5. Explain the chain-of-custody and privacy handling of sample files, including why saved radio data are personal-data-sensitive even when no subscriber is identified.
6. Produce a one-page observation report in the course's professional format.

## 2. Introduction

Live observation is a moment; saved samples are a record. The professional advantage of the offline workflow is reproducibility: another analyst, with the same file and documented processing, can reach or challenge the same conclusion. It is also the ethical advantage: analysis can proceed entirely after collection in an authorised setting, without further interaction with any network.

This lesson defines that workflow abstractly. It is the practical counterpart of Lesson 01's concepts and Lesson 02's hardware classes.

## 3. Technical Background

### 3.1 Workflow definition

1. **Question:** stated in one sentence (e.g., "does the recorded span show periodic burst structure consistent with a slotted interface?").
2. **Observation:** passive, within an authorised setting, with the provenance record of §3.2.
3. **Offline analysis:** processing on saved files: spectrum/waterfall summaries, burst detection, candidate classification, and structure notes.
4. **Evidence controls:** synthetic ground truth, cross-check, confounders, limits.
5. **Report:** observation statement, method, results, limits, and explicitly NOT concluded items.

### 3.2 Provenance record (minimum)

- Observer and institutional authority; location at stated granularity; legal basis/authorisation reference.
- Band span (centre and extent) and time window with time-source description.
- Device class and a settings summary (recorded as a versioned summary; actual values are outside this course's scope).
- Hash of each sample file; storage location and access control.
- Limitation notes (front-end filtering, dynamic range, clock error class).

### 3.3 Offline processing concepts

- **Spectrum estimation:** averaging spectrum, waterfall persistence; identifying occupied bandwidth regions.
- **Burst/period detection:** energy-vs-time segmentation; periodicity statistics.
- **Modulation family candidates:** constellation spread/PSD shape at concept level; low-resolution samples limit discrimination (Lesson 01 RF-2).
- **Protocol-structure inference:** frame-like periodicity, slotting hints; stops at the line where claiming a specific protocol requires decoding/context the samples cannot supply.
- **Diff/comparison:** same-band synthetic controls; receiver settings summary changes recorded as confounders.

### 3.4 Evidence and privacy handling

Sample files can contain incidental voices, messages, or identifiers of third parties. Even when the research question is structural, handling rules are privacy-sensitive: access control, retention limits, hashing, and a stated purpose. This course treats such files as sensitive personal data under applicable law (Module 11 governance), and teaches no collection beyond authorised settings.

## 4. Architecture and Internal Working

### 4.1 Data flow (offline)

Sample file (I/Q) → loader by role (viewer/tabulator) → analysis functions (spectrum, segmentation, statistics) → intermediate artefacts (plots, tables) → report paragraph with limits. Every artefact is linked to the file hash and processing description.

### 4.2 Analysis discipline

- Numeric summary before visual impression (a waterfall is persuasive but not reproducible alone).
- One hypothesis per pass; record alternatives.
- Freeze the processing description (versioned notes) so the result is reconstructible.
- Cross-check classification with an independent method (different estimator, second analyst).

### 4.3 What the workflow cannot produce

Attribution of an emitter's operator or authority; subscriber identity from protected signalling; intent; prevalence beyond the sample. Each is stated in the report's non-conclusions list.

## 5. Architecture Diagram

```mermaid
flowchart LR
    Q["Research question"] --> OBS["Authorised passive observation"]
    OBS --> FILE["Saved I/Q + provenance record<br/>(hash, settings summary, basis)"]
    FILE --> PROC["Offline processing<br/>(spectrum, segmentation, statistics)"]
    PROC --> ART["Artefacts<br/>(tables, plots, notes)"]
    ART --> REP["Report<br/>(limits + non-conclusions)"]
    PROC -.-> CTRL["Controls: synthetic ground truth,<br/>second method, confounders"]
```

*Figure 1 — Offline observation workflow (receive-only).*

```mermaid
flowchart TB
    subgraph CLAIMABLE["Claimable from samples"]
        direction TB
        C1["Presence of energy in band/window"]
        C2["Burst/period statistics"]
        C3["Modulation-family candidates"]
        C4["Reproducible processing result"]
    end
    subgraph NOTCLAIMABLE["Not claimable"]
        direction TB
        N1["Operator / authority"]
        N2["Subscriber identity"]
        N3["Intent"]
        N4["Prevalence"]
    end
    CLAIMABLE ~~~ NOTCLAIMABLE
```

*Figure 2 — Evidence boundary of the workflow.*

## 6. Cellular Technologies Involved

All generations as observation subjects; the workflow is technology-agnostic. Cellular-specific structure that samples may suggest (slotting, carrier occupancy) is graded at classification level only, consistent with Lesson 01.

## 7. Protocols and Interfaces

Local data-handling interfaces only: sample-file interchange, analysis tool roles (Module 13 theoretical evaluation), and storage/access controls. No decoding procedure for any cellular protocol is provided.

## 8. Authentication and Security Mechanisms

Evidence-layer properties replace cryptographic ones: provenance (documented origin), integrity (hash), custody (access control and transfer record), reproducibility (frozen processing description). These are the "security mechanisms" of an observation programme and align with Module 11's chain-of-custody standard.

## 9. Attack Surface Analysis

1. **OF-1 Provenance surface:** missing settings/basis/time source.
2. **OF-2 Integrity surface:** unhashed or mutable files.
3. **OF-3 Interpretation surface:** classification overreach (Lesson 01 RF-2/RF-3).
4. **OF-4 Reproducibility surface:** undocumented processing.
5. **OF-5 Privacy surface:** incidental third-party data without controls.
6. **OF-6 Legal-basis surface:** observation outside authorised settings (Lesson 03 boundary).

## 10. Threat Model

- **Actor (researcher):** seeks reproducible, lawful, privacy-respecting observation.
- **Failure modes (adversaries in the evidence sense):** misattribution (OF-3), evidence loss (OF-1/OF-2), irreproducibility (OF-4), third-party privacy harm (OF-5), unauthorised collection (OF-6).
- **Network adversaries A–G:** appear only as subjects of claims; the workflow cannot enable them beyond passive listening, which SUCI/lifecycle/path controls govern elsewhere.
- **Assumptions under test:** authorised setting; provenance complete; processing frozen; privacy controls applied; non-conclusions stated.

## 11. Documented Vulnerabilities and Research

- **Established:** offline I/Q analysis is standard research practice (SDR ecosystems, Module 13 theoretical evaluation).
- **Demonstrated:** passive measurement studies produce reproducible structural findings (Module 09/15 records).
- **Implementation-dependent:** tool accuracy, analyst skill, front-end limits.
- **Negative:** no offline workflow yields identities from protected signalling or legitimacy from spectrum (Modules 04/05).

## 12. Offensive Security Research Perspective

Defensive framing: the workflow is how passive observation is made *evidence-grade* rather than impressionistic. It also defines what an adversary doing passive collection would need to be credible (same provenance discipline is the forensic inverse). No capability beyond passive reception is taught or enabled.

## 13. Defensive Security Analysis

- Provenance template enforced per file (OF-1).
- Hash and custody per file (OF-2, Module 11).
- Frozen processing notes + second-method cross-check (OF-3/OF-4).
- Purpose limitation, retention, access control, and minimisation of third-party data (OF-5).
- Collection only under institutional authority and stated legal basis (OF-6, Lesson 03).

## 14. Detection and Mitigation

Detection of workflow defects: peer review against the provenance template; hash mismatch alerts; reproducibility replay by second analyst; privacy-impact review of retained files. Mitigation: re-collect (if authorised) or discard as non-evidence; never "repair" provenance after the fact.

## 15. Research Exercise

1. Write the six-field provenance record for a fictional offline observation and the one-line processing description.
2. Given synthetic summaries (fictional): spectrum with two occupied regions; burst period estimate; candidate modulation family with low confidence. Write the claimable sentences (max three) and the non-conclusions (min three).
3. Classify five defects by OF surface: no time source recorded; classification states a specific protocol; processing notes lost; unhashed file; retained file contains unrelated third-party activity.
4. Draft the privacy-handling paragraph for a fictional lab retaining saved samples for 90 days under purpose limitation.

## 16. Example Scenarios

Fictional laboratory; synthetic files only.

### Scenario A — Complete record

A fictional observation produces a hashed I/Q file with full provenance and a frozen processing note. A second analyst reproduces the burst-period table exactly. **Lesson:** reproducibility is the professional output.

### Scenario B — Incomplete record

Same file without time source or settings summary: the honest disposition is "non-evidence; re-collect under template". **Lesson:** OF-1 discipline.

### Scenario C — Classification overreach

A draft names a specific cellular protocol from low-resolution samples. Correction: claim only modulation-family candidate and periodic structure; protocol naming requires decoding evidence not present. **Lesson:** OF-3.

### Scenario D — Privacy retention

A retained file contains incidental third-party activity; the lab applies access control, 90-day expiry, and purpose limitation, and records the privacy review. **Lesson:** OF-5 with technical plus governance controls.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Custody | Documented control of a sample file through its lifecycle |
| Frozen processing | Versioned, reconstructible analysis description |
| Ground truth | Known synthetic content used to validate method |
| Non-conclusions | Explicit list of what the data cannot establish |
| Offline analysis | Processing saved samples without further network interaction |
| Provenance | Documented origin and context of a sample set |

## 18. Technical Interview Questions

1. Which six fields form the minimum provenance record, and why is each one mandatory?
2. What distinguishes claimable from non-claimable statements from samples?
3. How do controls (ground truth, second method, confounders) raise evidence quality?
4. Why are saved samples privacy-sensitive even without identified subscribers?
5. What makes a processing description reproducible?
6. Which OF defects cannot be repaired after collection, and what is the only remedy?
7. How does this workflow relate to Module 10's detection research and Module 11's forensics?

## 19. Knowledge Assessment

**Short answers:**

1. Name the five workflow stages.
2. What replaces cryptographic peer authentication in evidence handling?
3. Which surface covers incidental third-party content?
4. What is the maximum legitimate modulation claim from low-resolution samples?

**Applied:**

5. Classify: (a) hash recorded; (b) "this is Operator Fictional-01's NR cell" from samples alone; (c) 90-day retention with access list; (d) processing notes versioned.
6. Write the 60-word report header for Scenario A.

**Answer-key outline:** (1) Question, observation, offline analysis, evidence controls, report. (2) Provenance, integrity, custody, reproducibility. (3) OF-5. (4) Candidate family with stated confidence and limits. (5) (a) OF-2 control present; (b) rejected OF-3 (attribution not claimable); (c) OF-5 governance; (d) OF-4 control present. (6) Observer/basis; band/time; device class; hash; method; limits/non-conclusions.

## 20. Summary

Receive-only observation becomes usable evidence only through the offline workflow: a stated question, authorised passive collection, saved samples with complete provenance, frozen reproducible processing, evidence controls, and a report that lists non-conclusions. Privacy handling is part of the workflow, not an afterthought. Lesson 03 now states the laboratory safety and legal boundaries that govern the whole module.

## 21. Research References

**Standards and technical specifications**

1. No 3GPP specification is cited directly in this workflow lesson; cellular context is anchored in the families already verified (Modules 01–06). SDR tool documentation is evaluated theoretically in Module 13 (GNU Radio ecosystem).

**Research context**

2. Passive cellular measurement studies and evidence-management practice are reviewed with full, verified citations in Modules 09, 11, and 15. Exact bibliographic details are consolidated in `REFERENCES.md` when completed.

---
