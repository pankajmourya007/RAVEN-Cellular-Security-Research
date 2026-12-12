# Lesson 03: False Positives, False Negatives, and Detection Confidence

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define false positive (FP), false negative (FN) and true outcomes for a detection test, and explain why base rates matter more than test "accuracy" in sparse-event domains.
2. Build a 2x2 outcome table for a named indicator set and reason about precision/recall concepts qualitatively without asserting fabricated numeric rates.
3. Enumerate FP causes (plan lag, temporary cells, optimisation, refarming, device variance, faults, roaming presentation, baseline drift) and FN causes (evasion, ephemeral presence, protected phases, passive classes, indicator-blind regimes).
4. Define confidence levels with stated grounds, and distinguish evidence confidence from statistical confidence where no calibrated model exists.
5. Explain base-rate reasoning conceptually: rare rogue events among many benign anomalies imply that even a "good" indicator yields many false leads - motivating corroboration requirements.
6. Produce a confidence statement for a synthetic case consistent with the course's grading vocabulary.

## 2. Introduction

Lesson 02 built the indicator register; this lesson studies what indicators *do wrong*. In detection research, the honest measures are not "does it beep" but the structure of its errors: which benign processes it mistakes for adversaries (FP), which adversary behaviours it cannot see (FN), and what confidence is justified when it beeps. In a sparse-event domain (rogue presences are rare relative to cell observations), this structure dominates any impression of sensitivity.

The treatment is formal but qualitative: no invented error rates. The course's rule from Module 08 Lesson 05 applies - grades and claims attach to stated evidence; numbers appear only where a calibrated source supports them.

## 3. Technical Background

### 3.1 Outcome table (formal)

For a test T (indicator set) against ground truth G (rogue active / absent) in context C:

|  | G true (rogue) | G false (benign) |
| --- | --- | --- |
| T fires | True positive (attribution candidate) | False positive (benign confounded) |
| T quiet | False negative (evaded/missed) | True negative |

The table is per context (regime, population, window). Aggregating contexts before filling it is the module-wide error Lesson 01 forbade.

### 3.2 Base-rate reasoning (conceptual, no numbers)

Where rogue events are rare relative to benign anomalies, even a test with high sensitivity and specificity yields low precision - most alarms are false. The consequence is structural, not numeric: a single-indicator alarm cannot justify attribution regardless of how "accurate" the indicator seems. Corroboration (independent sources, records absence, plan exclusion) raises precision by adding independent tests with disjoint FP causes - the reasoning behind Lesson 02's ladder. This lesson asserts no probability values because none are calibrated for the course's synthetic settings.

### 3.3 FP cause register (consolidated)

Plan lag; authorised temporary cells; optimisation/refarming/maintenance; indoor and shared systems; device-class behaviour variance; faults and misconfigurations; roaming presentation; baseline drift; measurement artefacts (aliasing, clock error - Module 07 Lesson 01).

### 3.4 FN cause register (consolidated)

Ephemeral presence; claim mimicry within legitimate ranges; protected-phase operation (no observable); passive-only classes (nothing transmitted); UE-side silence; regime where indicator was not designed (unlabelled column); low-volume targeted interaction below aggregation visibility.

### 3.5 Confidence definitions (course standard)

- **Low:** single-source observation, alternatives unresolved, no records correlation.
- **Moderate:** multi-source observation, alternatives partially excluded with artefacts, records incomplete or partially correlated.
- **High:** multi-source observation, alternatives excluded by artefacts (plan, change records, authorisation register), records correlation with completeness argument, regime/population stated.
- **Very high:** High plus independent replication (second site/time/analyst) - reserved for documented case standards of Module 15.

Grounds are listed; levels are qualitative. Where a calibrated statistical model exists (e.g., documented measurement studies with reported rates), its numbers are cited *from that source*, never invented here.

### 3.6 Confidence is not the same as evidence tier

Evidence tier (S/I/X/D/H) grades *what the source shows*; confidence grades *what this analysis has done with the sources*. A single X-grade paper can support high-confidence claims about its stated conditions while low-confidence claims about your network (different scope), and a D-grade incident record can be irrelevant or decisive depending on context. Both axes must be stated.

## 4. Architecture and Internal Working

### 4.1 Error budget method

For a candidate indicator set: list each indicator's FP causes and FN scope (Lesson 02 records); identify overlaps (shared FP causes do not count as independent corroboration); select a combination whose FP causes are disjoint and whose FN scopes do not cover the target adversary behaviour; document the residual (shared cause still possible, FN still possible). The output is a *stated error structure*, not a score.

### 4.2 Confidence assignment workflow

1. Count independent sources (radio, UE logs, core aggregates, plan, records) - not observations, sources.
2. Count alternatives excluded *by artefact*, not by assertion.
3. Check regime/population labelling.
4. Check completeness arguments for any absence used.
5. Assign the level per §3.5; list grounds; list what would raise/lower.

### 4.3 Calibration posture

Qualitative levels are honest because calibrated probabilities for rogue presence in a given area are unavailable without labelled ground truth, which the course does not have and does not pretend to generate. Published measurement rates are borrowed only as stated. Reports that print percentages without a calibration source are rejected by this course's grading rules.

### 4.4 Error asymmetry and operational consequence

FP cost: wasted response, credibility, privacy of investigated persons (investigating innocents has its own privacy impact - a PIA consideration, Module 09 Lesson 04). FN cost: unaddressed exposure, repeated episodes. Policy choices trade these explicitly (escalation thresholds); the course states the trade, not a preferred threshold.

## 5. Architecture Diagram

```mermaid
flowchart TB
    subgraph OT["Outcome table per context"]
        direction TB
        TP["TP: fires, rogue true"]
        FP["FP: fires, benign true"]
        FN["FN: quiet, rogue true"]
        TN["TN: quiet, benign true"]
    end
    BASE["Sparse base rate => low precision for single tests"]
    CORR["Corroboration with disjoint FP causes raises precision"]
    BASE --> OT
    CORR --> OT
```

*Figure 1 - Error structure and the structural role of corroboration (no rates asserted).*

```mermaid
flowchart LR
    S1["Independent sources"] --> C["Confidence level"]
    S2["Alternatives excluded by artefact"] --> C
    S3["Regime/population stated"] --> C
    S4["Absence completeness argued"] --> C
    C --> G["Grounds + raise/lower factors listed"]
```

*Figure 2 - Confidence assignment inputs (§4.2).*

## 6. Cellular Technologies Involved

FP/FN structure varies by regime: GSM columns have larger FN blind spots for "authentication anomaly" indicators (no network proof exists to fail); LTE has P3-branch false positives from faults; SA has passive-linkage FN classes SUCI does not touch. Indicator sets must be regime-labelled before their error structure is discussed.

## 7. Protocols and Interfaces

Error analysis references the same observation surfaces as Lesson 02 (NAS/RRC opening procedures, broadcast, paging, core telemetry, plan records). No new protocol content is introduced; the methods are data-scientific rather than protocol-level.

## 8. Authentication and Security Mechanisms

Test theory (TP/FP/FN) is applied here to *evidence*, not to cryptographic authentication. The one bridging fact: detection's error structure depends on the security mechanisms in force (regime), because the mechanisms determine which observable behaviours exist (§6). A false negative for "AKA failure" in GSM is not a detector defect - the mechanism is absent - a distinction this lesson requires reports to make.

## 9. Attack Surface Analysis

Detection-error surfaces (extending DS register):

- DE-1 Shared-cause surface (correlated FP causes masquerading as corroboration).
- DE-2 Unstated-FN surface (blind scope omitted from claims).
- DE-3 Calibration surface (invented numbers).
- DE-4 Context-mixing surface (aggregating regimes/populations).
- DE-5 Ground-truth surface (no labelled truth; reliance on plan/records arguments).
- DE-6 Response-consequence surface (FP investigations and FN follow-up as operational costs). 
Each maps to a review control in §13.

## 10. Threat Model

- The "adversary" is analytical error (FP over-escalation, FN under-reporting, invented calibration), compounded by the adversary's evasion (DS-6) and the domain's sparsity.
- Assets: correctness of investigation decisions, privacy of uninvolved persons, credibility of findings, resource allocation.
- Assumptions under test: indicator independence, alternative exclusion, context labelling, ground-truth proxies (plan/records).
- Benign confounders: §3.3 register.

## 11. Documented Vulnerabilities and Research

- **Established:** base-rate/precision reasoning is standard data science; its application to sparse telecom events is straightforward and the reason published detection literature insists on false-positive analyses.
- **Demonstrated in literature:** single signal-strength heuristics fail; multi-indicator methods with plan/records perform better in studied environments (Module 15 record, scoped).
- **Implementation-dependent:** every real indicator's error structure per estate.
- **Negative:** no validated general detector; no calibrated per-estate probabilities in this course's possession.

## 12. Offensive Security Research Perspective

The professional move is to attack one's own evidence: assume the alarm is false and try to explain it benignly (confounder-first reasoning); assume the quiet is false and try to explain how the adversary would evade (evasion-first reasoning). Records that survive both are publishable at stated confidence. This is the detection analogue of Module 08 Lesson 05's symmetric grading.

## 13. Defensive Security Analysis

- Require FP/FN registers for each indicator set used (DE-1..DE-2).
- Forbid invented rates; require cited calibration only (DE-3).
- Enforce regime/population labels (DE-4).
- Prefer plan+records arguments over unlabelled ground truth (DE-5).
- Record response consequences in decision records (DE-6) including privacy review of investigations (Module 09 Lesson 04 link).
- Retest indicators after plan/regime changes.

## 14. Detection and Mitigation

Detection of detection errors: peer review against the outcome-table completion, confidence grounds, and register presence. Mitigation: downgrade to stated level, complete registers, or return claim (Module 08 Lesson 05 format). This recursive discipline - detecting errors in detectors - is the module's closing competence.

## 15. Research Exercise

1. Complete the outcome table for RG-2 in fictional Operator Fictional-01, listing (not rate-assigning) at least four FP causes and four FN causes from the registers.
2. Base-rate argument in words only: explain why a "high-sensitivity" single indicator yields mostly false alarms in a sparse-event domain, without using any numbers.
3. Confidence drill: three synthetic findings (fixed criteria 1/3/5 satisfied) - assign Low/Moderate/High with grounds and raise/lower factors.
4. Attack your own Scenario A from Lesson 02: list every benign explanation not yet excluded and the artefact that would exclude each.

## 16. Example Scenarios

### Scenario A - FP hunt succeeds (fictional)

An alarm set (plan mismatch + P4 cluster) is attacked confounder-first: a fictional maintenance record explains the plan mismatch; the P4 cluster correlates with a misconfigured MME setting. Alternatives excluded by artefacts, no rogue attribution. Confidence in "benign explained": high. **Lesson:** FP reasoning is a productive outcome, not a failure.

### Scenario B - FN scope broad (fictional)

A quiet window is claimed "no rogue presence". Evasion-first reasoning lists: ephemeral cell, mimetic parameters, protected-phase operation, passive-only adversary. The claim is downgraded to "no anomaly met the indicator set; FN scope {listed}". **Lesson:** silence is not absence.

### Scenario C - Confidence mismatch (fictional review)

A finding satisfies two of five criteria but claims High. Corrected to Low/Moderate with grounds and raise factors. **Lesson:** levels are earned by criteria, not prose.

### Scenario D - Calibration refusal (fictional)

A deck reports "97% detection accuracy" with no source. Returned: no calibration source; accuracy undefined without base rate, context, and ground truth. **Lesson:** invented numbers are a grading defect (DE-3).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Base rate | Prior frequency of the event class in context (drives precision) |
| Calibrated | Backed by a source reporting measured rates under stated conditions |
| Confidence level | Qualitative Low/Moderate/High/Very high with listed grounds |
| Error budget | Stated FP causes + FN scope + residual for an indicator set |
| False negative (FN) | Test quiet while adversary present |
| False positive (FP) | Test fires while benign explanation holds |
| Ground truth proxy | Plan/records-based truth substitute when labelled truth is unavailable |
| Precision | Of alarms raised, the share truly adverse (qualitatively reasoned here) |

## 18. Technical Interview Questions

1. Complete the outcome table for an arbitrary indicator set and define each cell.
2. Why does sparse-event base rate defeat single-indicator attribution regardless of sensitivity?
3. How does corroboration raise precision, and what must be disjoint for it to work?
4. Distinguish evidence tier from confidence level with an example.
5. What is a ground-truth proxy, and what are its failure modes (plan lag, logging gaps)?
6. Why is confidence qualitative in this course, and when may numbers appear?
7. How do FP investigations themselves create privacy obligations?

## 19. Knowledge Assessment

**Short answers:**

1. Which cell pair does evasion enlarge?
2. Which cell does a temporary cell populate?
3. What must every confidence level carry?
4. What is the residual after listing disjoint FP causes?

**Applied:**

5. Grade: (a) "alarm with two shared-cause indicators"; (b) "quiet window reported with FN scope"; (c) "accuracy percentage without source".
6. Assign confidence to: multi-source observation, partial alternative exclusion, incomplete records, regime stated.

**Answer-key outline:** (1) FN. (2) FP. (3) Grounds plus raise/lower factors. (4) Possibly shared cause; FN scope remains. (5) (a) not corroborated (shared cause), suspicion only; (b) correct limitation reporting; (c) rejected DE-3. (6) Moderate (criteria: multi-source, partial exclusion, incomplete records).

## 20. Summary

Detection error is structured: the 2x2 outcome table per context, sparse base rates making precision the binding problem, consolidated FP/FN registers, corroboration with disjoint causes, and qualitative confidence levels with listed grounds. Confidence is distinct from evidence tier; numbers require cited calibration. FP investigations carry their own privacy duties. Lesson 04 now compares who does detection - device, operator, researcher - and what each can and cannot see, closing the module's comparative arc before Lesson 05's decision flows.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.304, *UE procedures in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/36304.htm
2. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* - https://www.3gpp.org/ftp/Specs/html-info/38304.htm
3. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
4. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

5. Published detection studies and privacy-measurement literature (with their own reported rates where any) are reviewed with full, verified citations in Module 15. No numeric error rate is asserted in this lesson.

---
