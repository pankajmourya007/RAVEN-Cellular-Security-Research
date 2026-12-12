# Lesson 01: Detection Concepts and Observation Methodology

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define detection precisely for this domain: a graded inference that one or more observations depart from expected legitimate behaviour, with a stated confidence and alternative-explanation set.
2. Distinguish detection from attribution (Module 03 Lesson 05) and from forensics (Module 11): detect = flag; attribute = decide which case (legitimate/temporary/rogue/compromised); forensics = preserve and prove.
3. Enumerate observation sources (passive radio, UE-side logs, serving-core telemetry, plan/authorisation data, operator records) with their reach and limits.
4. State the three metrics of any detection claim - true-positive conditions, false-positive causes, false-negative scope - and why a single indicator can never carry a detection claim.
5. Design a minimal detection study: hypothesis, observation set, baselines, controls, confounders, confidence statement, and limits.
6. Explain why detection research is prevention-complementary, never prevention-substitutive, for passive adversary classes.

## 2. Introduction

Modules 03-09 established what false cells and tracking can achieve and how claims are graded. Detection asks the operational question: **given observations, when may an analyst say "anomaly consistent with a rogue network" - and with what confidence?** The scientific content is the uncertainty handling. Field folklore ("the signal was strong", "the phone dropped to 2G once") fails precisely where this lesson demands discipline: baselines, alternatives, controls.

The module's five lessons follow the study arc: concepts and methodology (this lesson), indicator classes and limits (Lesson 02), false positives/negatives and confidence (Lesson 03), device vs. operator vs. research detection compared (Lesson 04), and decision flows plus synthetic case analysis (Lesson 05).

## 3. Technical Background

### 3.1 Detection, attribution, and confidence

- **Detection:** a graded statement with the form: *observation set O in context C departs from baseline B by measure M; plausible alternative explanations {Ai} are assessed as {excluded/partial/unresolved}; confidence = level.*
- **Attribution:** classification of what the detected anomaly *is* (Module 05 Lesson 01 categories). Detection may precede attribution indefinitely ("unresolved anomaly" is a legitimate record).
- **Confidence:** qualitative/methodological level backed by evidence completeness, not an invented probability unless a calibrated statistical model exists (and in radio observation it rarely does - hence qualitative levels with stated grounds).

### 3.2 Observation sources and reach

| Source | What it observes | Reach | Limits |
| --- | --- | --- | --- |
| Passive radio (receive-only) | Broadcast claims, paging, cleartext-phase signalling, timing patterns | Local, per-vantage | Cannot see protected content; invisible passive adversary (Module 09 L-7 logic); needs plan/records for meaning |
| UE-side logs (modem/OS) | Cell evaluations, registration attempts/failures, RAT transitions | Per device | Device-class variance (T-7); logs incomplete; not proof of network behaviour alone |
| Serving-core telemetry | Identity-request rates, AKA outcomes, paging mix, fallback volumes | Network-wide aggregates | Cannot see a false cell that never anchors; aggregates not subscribers |
| Plan / authorisation data | Expected cell/broadcast/temporary-cell state | Authoritative | Currency is a control; staleness manufactures errors both ways |
| Operator records (Module 11) | Anchoring, contexts, handovers | Decisive for attribution | Retention/completeness arguments required |

No single source suffices for attribution; research combines sources explicitly (Lesson 05 flow).

### 3.3 Metrics of a detection claim

- **True-positive conditions:** what observation set, in what context, with which confounders excluded, supports the claim.
- **False-positive causes:** the enumerated benign processes that can produce the same set (optimisation, temporary cells, refarming, device variance, faults, roaming presentation).
- **False-negative scope:** which adversary behaviours the indicator cannot see (e.g., ephemeral cells, passive-only adversaries, protected-phase behaviour).

A claim missing any of the three is anecdote. Lesson 03 formalises the analysis.

### 3.4 Prevention-complementarity principle

For passive adversary classes, no detection is possible (nothing transmitted), so prevention (presentation closure, lifecycle discipline) is the only control. For active classes, detection adds evidence and response value but does not remove the TB-1 surface (SUCI/admission remain primary - Module 01 rule). Detection research therefore always states which class it addresses and what prevention it presupposes.

## 4. Architecture and Internal Working

### 4.1 Detection pipeline (conceptual)

Observation intake (source, timestamp, provenance) → feature extraction (claim attributes, procedural events, transitions, counters as aggregates) → baseline comparison (plan expectations; historical distributions; peer-cell context) → alternative-explanation assessment (confounder list from Lesson 02/03) → confidence assignment (grounds stated) → disposition (no action / monitor / escalate to attribution workflow / refer to infra lane) → record (evidence, confounders, limits, retest).

The pipeline's integrity properties are the same as Module 07 Lesson 02B's offline workflow: provenance, frozen processing description, controls, and non-conclusions. Detection differs only in that the question is comparative (departure from baseline) rather than descriptive.

### 4.2 Baseline construction discipline

Baselines must be: regime-explicit (SA vs EPS vs GSM columns), population-scoped (device classes, areas), time-bounded (avoid drift confounding), change-recorded (optimisation events logged), and uncertainty-stated. A baseline built from a stale plan or an unlabelled regime produces both false alarms and blind spots - the "plan currency" control from Module 05 Lesson 01 relabelled as detection infrastructure.

### 4.3 Controls

- **Negative controls:** areas/periods with no anomaly - the indicator should stay quiet.
- **Positive controls:** synthetic known-shaped events - does the indicator respond to the property it claims to measure?
- **Confounder probes:** known benign changes (authorised temporary cell, refarming record) - does the indicator respond? If yes, its standalone weight is low (expected).

### 4.4 What a detection study reports

Inclusion of all of: source set and reach; regime/path scope; baseline definition; indicator definitions at property level; alternative-explanation matrix; confidence grounds; negative scope; retest conditions - and explicitly, non-conclusions (no attribution from a flag; no prevalence from one study site).

## 5. Architecture Diagram

```mermaid
flowchart LR
    OBS["Observation intake<br/>(provenance)"]
    FEAT["Feature extraction<br/>(claims, procedures, transitions)"]
    BASE["Baseline comparison<br/>(plan, history, peers)"]
    ALT["Alternative-explanation<br/>assessment"]
    CONF["Confidence assignment<br/>(stated grounds)"]
    DISP{"Disposition"}
    ATTR["Attribution workflow<br/>(Module 03 Lesson 05)"]
    INFRA["Infrastructure lane<br/>(separate report)"]
    REC["Record: evidence, confounders,<br/>limits, retest"]
    OBS --> FEAT --> BASE --> ALT --> CONF --> DISP
    DISP -->|"possible rogue anomaly"| ATTR
    DISP -->|"anchoring/signalling finding"| INFRA
    DISP -->|"insufficient"| REC
    ATTR --> REC
    INFRA --> REC
```

*Figure 1 - Detection pipeline. The disposition fork preserves lane separation from Module 03 Lesson 05.*

```mermaid
flowchart TB
    subgraph METRICS["Three required metrics"]
        direction TB
        TP["True-positive conditions"]
        FP["False-positive causes"]
        FN["False-negative scope"]
    end
    CLAIM["Any detection claim"] --> METRICS
    METRICS --> GRADE["Confidence grounds stated"]
```

*Figure 2 - Completeness gate for detection claims (Lesson 03 deepens).*

## 6. Cellular Technologies Involved

All regimes as observation targets: broadcast/selection (P0-P1), registration/identity phases (P2-P3), failure/termination patterns (P4), RAT transitions (composition), paging (all). SA adds SUCI-form observation and 5G-GUTI lifecycle telemetry subjects.

## 7. Protocols and Interfaces

Observation-side references: Um/Uu broadcast and opening procedures (TS 24.008/24.301/24.501; TS 36.331/38.331), selection rules (TS 36.304/38.304/23.122), serving-core telemetry (S1AP/NGAP families as record sources, TS 36.413/38.413), plan interfaces (operator-internal). No monitoring configuration is given.

## 8. Authentication and Security Mechanisms

Detection does not authenticate anything. Its evidence-grade properties (provenance, integrity, reproducibility) are the analogue of custody controls; its relationship to security mechanisms is indirect: AKA/SUCI walls determine which adversary behaviours remain visible at all (P4 terminations are visible; protected-phase behaviour is not). A detection claim never substitutes for a wall assessment (e.g., "we would detect it" is not a mitigation for an open presentation condition).

## 9. Attack Surface Analysis

Detection-integrity surfaces:

- DS-1 Baseline surface (stale/ unlabelled baselines).
- DS-2 Confounder surface (unlisted benign causes).
- DS-3 Evidence surface (missing provenance, unreproducible processing).
- DS-4 Claim surface (single indicator escalated to attribution).
- DS-5 Scope surface (regime/population unstated).
- DS-6 Adversary-adaptation surface (established: adversary changes observable footprint - e.g., stealthier cells; detection must never claim completeness).

## 10. Threat Model

- **Detected adversary (B):** false cell whose active presence produces observable artefacts (broadcast claims, terminations, transitions). Its evasive variants reduce observability (ephemeral presence, plausible parameters) - a stated false-negative scope, never a reason to inflate confidence from weak signals.
- **Detection adversary (analyst error):** over-claiming from single indicators, ignoring confounders, stale baselines - the failures Lesson 03 quantifies.
- **Operator-side counterpart (C/D/E):** infrastructure findings arrive through their own telemetry; detection methodology here governs only B-lane radio inference plus its correct handoffs.
- **Assumptions under test:** plan currency; baseline scope; confounder completeness; evidence integrity; regime classification.

## 11. Documented Vulnerabilities and Research

- **Standardised premise:** camping precedes authentication; broadcast unauthenticated (Modules 01-06) - detection's structural basis.
- **Experimental methods:** published cellular measurement and detection studies with false-positive analyses (Module 15 record). Their common finding: single indicators are unreliable; multi-source corroboration with plan data raises confidence; passive classes are undetectable.
- **Implementation-dependent:** device log quality, operator plan data, per-estate baselines.
- **Documented incidents:** rogue-cell and compromised-cell case records used attribution workflows (not single-signal detections) - supporting the pipeline design.
- **Negative results:** no validated universal detector exists by specification; any "detects all IMSI catchers" claim is graded H/over-claim.

## 12. Offensive Security Research Perspective

Research-grade questions: which observation classes are (a) necessary consequences of the adversary's required position, (b) optional consequences dependent on implementation, (c) impossible to observe passively? Detectors built on (a) are robust to evasion of (b); claims built on (b) alone inherit evasion risk. This triage is the methodological core; no monitoring or counter-detection procedure is described.

## 13. Defensive Security Analysis

- Evidence infrastructure: plan currency, log completeness, time synchronisation, provenance templates (Module 11 standards).
- Indicator hygiene: the Lesson 02/03 registers (confounders, metrics).
- Confidence language: qualitative levels with grounds; no invented probabilities.
- Handoffs: attribution (Module 03 Lesson 05), infrastructure (Module 05), forensics (Module 11).
- Prevention precedence: SUCI/admission/lifecycle before detection investment decisions.

## 14. Detection and Mitigation

This lesson's own subject - detection of detection errors: peer review against DS-1…DS-6; retest after plan or regime changes; controls (§4.3) in every study. Mitigation of rogue cells themselves is Module 01's closure programme; this module supplies the observation discipline that supports response, not the closure.

## 15. Research Exercise

1. Define a fictional detection claim fully: observation set, context, baseline, measure, alternatives, confidence, class addressed, non-conclusions.
2. Classify six candidate indicators by §12 triage (necessary/optional/passively impossible): P4 termination cluster; strong-signal alone; SUCI-only presentations; RAT-transition cluster; protected-phase content; plan-mismatch broadcast.
3. Design negative, positive, and confounder controls for a fictional "plan-mismatch" indicator study, stating expected outcomes.
4. Rewrite three claims with metrics attached: "we can detect IMSI catchers"; "this device is a detector"; "downgrades prove attack".

## 16. Example Scenarios

### Scenario A - Complete claim (fictional)

"In Fictional District, over 96 h, a passive receiver set recorded cells whose broadcast parameter set was absent from the current plan and which persisted across 40+ minutes; temporary-cell authorisations and change records excluded known legitimate causes; core records for the claimed identities showed no associations in the window (completeness argument attached). Confidence: moderate, B-lane anomaly; attribution pending." **Lesson:** every element of §4.4 present.

### Scenario B - Incomplete claim returned (fictional)

"Mystery signal detected near the office." Returned: baseline, measure, alternatives, class, scope missing.

### Scenario C - Controls operating (fictional)

A positive control (synthetic known-shaped trace) triggered the indicator; a confounder probe (authorised temporary cell record) also triggered it - so the indicator's standalone weight is recorded as low and combined-source requirement documented. **Lesson:** controls calibrate claims downward too.

### Scenario D - Passive limit stated (fictional)

A study of passive linkage finds no false-cell indicator because none was transmitted; the report credits lifecycle/discipline controls instead of detection. **Lesson:** class honesty.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Attribution | Deciding which case an anomaly is (after detection) |
| Baseline | Documented, scoped, current reference for "expected" |
| Confidence grounds | Stated reasons for a qualitative confidence level |
| Confounder | Benign process producing similar observations |
| False-negative scope | Adversary behaviours the indicator cannot see |
| Indicator | Property-level observable used in comparison |
| Negative/positive control | Absent-property / known-property test cases |

## 18. Technical Interview Questions

1. Define detection, attribution, forensics and their boundaries with one example each.
2. Why are the three metrics mandatory for any detection claim?
3. Which observation sources can see a false cell, and which decide attribution?
4. What does a stale plan do to both false-positive and false-negative rates?
5. Why is qualitative confidence preferable to invented probabilities here?
6. How do controls calibrate an indicator?
7. Why must detection claims state prevention they presuppose?

## 19. Knowledge Assessment

**Short answers:**

1. Name the three metrics.
2. Which source is decisive for anchoring?
3. What is a confounder probe?
4. Which adversary class has no detection path?

**Applied:**

5. Grade: (a) "P4 termination cluster with plan mismatch, alternatives partially excluded"; (b) "strong signal detected"; (c) "passive-only linkage study; no detection claimed".
6. Write the one-paragraph methods statement for a fictional passive observation study (sources, baseline, indicators, alternatives, confidence, limits).

**Answer-key outline:** (1) TP conditions; FP causes; FN scope. (2) Core records. (3) Test whether an indicator responds to a known benign change. (4) Passive observer (A). (5) (a) Low-moderate confidence anomaly, stated; (b) returned ungradeable; (c) correct class discipline. (6) Sources/vantages; plan-backed baseline; indicator properties; alternatives matrix; qualitative confidence with grounds; non-conclusions; retest.

## 20. Summary

Detection research is the disciplined construction and evaluation of comparative claims: observation with provenance, scoped baselines, property-level indicators, enumerated alternatives, stated confidence, and explicit false-negative scope. Attribution is downstream and often unresolved; forensics is a separate custody discipline. Passive classes are prevention-only. Controls calibrate both presence and absence. Lesson 02 now catalogues the concrete indicator families - cell, signal, registration - with their benign explanations and hard limits.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.304, *UE procedures in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/36304.htm
2. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* - https://www.3gpp.org/ftp/Specs/html-info/38304.htm
3. 3GPP TS 36.413, *E-UTRAN; S1 Application Protocol (S1AP)* - https://www.3gpp.org/ftp/Specs/html-info/36413.htm
4. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* - https://www.3gpp.org/ftp/Specs/html-info/38413.htm
5. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

6. Published cellular detection and measurement studies (with their false-positive analyses) are reviewed with full, verified citations in Module 15. No prevalence claim is asserted here.

---
