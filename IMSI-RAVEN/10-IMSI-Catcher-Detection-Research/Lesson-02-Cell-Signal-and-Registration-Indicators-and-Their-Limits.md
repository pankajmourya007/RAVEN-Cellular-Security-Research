# Lesson 02: Cell, Signal, and Registration Indicators - and Their Limits

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Enumerate indicator families - cell/broadcast, signal/environment, registration/procedure, transition/composition - each stated at property level with its supporting source and benign explanations.
2. For each family, state the true-positive conditions, false-positive causes, and false-negative scope (the three metrics from Lesson 01).
3. Explain why no single indicator can attribute a rogue base station, and illustrate with a documented-class counterexample per family.
4. Grade indicator claims from media/vendor material by family and metric completeness.
5. Map each indicator to the trust row/phase it observes (Module 03 Lessons 04/07) and to the defensive action it can support.

## 2. Introduction

Indicators are the raw material of detection; limits are what make claims professional. This lesson is the register between Lesson 01's methodology and Lesson 03's confidence analysis: each family (cell, signal, registration, transition) is stated as a property-level observable, with its evidential weight bounded in advance. The discipline mirrors Module 08's T-records but with a different field set - the metrics rather than adversary objectives.

## 3. Technical Background

### 3.1 Indicator families (summary register)

| Family | Example indicator (property level) | Weight ceiling alone |
| --- | --- | --- |
| Cell/broadcast | Claimed parameters absent from current plan; duplicated identity geography; unexpected barring/steering | Suspicion only (plan dependence) |
| Signal/environment | Abrupt best-server changes without site events; timing/consistency anomalies | Weak alone (propagation, new sites) |
| Registration/procedure | Permanent-presentation rate spikes; AKA-failure clusters; P4 terminations without core records | Moderate with completeness argument |
| Transition/composition | Unexplained RAT-downgrade clusters; SA-EPS volume jumps after steering change | Moderate for composition, not identity |

Every row requires: source, scope, baseline, alternatives, and confidence grounds before use.

### 3.2 Cell/broadcast indicators (CB-1...CB-3)

- **CB-1 Plan mismatch:** broadcast parameter sets absent from the authoritative plan/authorisation register. TP conditions: current plan, persistent observation, independent receiver(s). FP causes: plan lag, authorised temporary cells, neighbour-operator/shared presentations, refarming churn. FN scope: rogue cells that mimic plan values; ephemeral presence between observations. Weight alone: low - requires records correlation.
- **CB-2 Duplicate identity geography:** same cell identity plausibly impossible in two places simultaneously. FP: legitimate identity reuse at distance, planning errors. FN: attackers clonning values consistently with geography. Weight: low-moderate with multi-vantage data.
- **CB-3 Broadcast/steering anomalies:** unexpected priorities/barring/context. FP: optimisation, maintenance, emergency states. FN: subtle steering within legitimate ranges. Weight: low-moderate in composition with transition data.

### 3.3 Signal/environment indicators (SE-1...SE-2)

- **SE-1 Best-server discontinuity without corresponding site/change events.** FP: propagation, indoor systems, antenna work, load balancing. FN: stealthy power/placement. Weight: weak alone; corroborative with plan+records.
- **SE-2 Signal quality/consistency anomalies** (e.g., implausible coverage behaviour for the claimed cell type). FP: environment; device variance. FN: realistic emulation. Weight: weak alone; documented-class caution from measurement literature: single-signal-strength indicators were repeatedly discredited.

### 3.4 Registration/procedure indicators (RG-1...RG-3)

- **RG-1 Permanent-presentation rate spike** (serving-core telemetry, aggregates). TP: baseline-relative, correlated with a cell anomaly. FP: provisioning faults, outage fallbacks, device mix, config change. FN: low-volume targeted interaction; successful GUTI-based operation. Weight: moderate with fault discrimination.
- **RG-2 AKA-failure/P4-termination clusters proximate in time/place.** TP: many UEs, same window, no anchored records for the claimed cell. FP: coverage holes, misconfigured node, key mismatches. FN: adversaries who do not force terminations (e.g., pass-through to genuine network). Weight: moderate with completeness argument.
- **RG-3 Retry/resync anomalies.** FP: batch ageing, maintenance. FN: policy-limited interactions. Weight: low alone.

### 3.5 Transition/composition indicators (TR-1)

- **TR-1 Unexplained downgrade-cluster volumes** (SA→EPS→legacy transitions beyond baseline/service correlation). TP: change-record correlation excluded, presentation records in episode. FP: coverage, voice triggers, policy changes. FN: no-transition strategies. Weight: moderate for *composition* findings; never identity by itself.

### 3.6 The limits that bind all families

Protection-phase invisibility (Modules 04/06); passive-adversary invisibility (Module 09); evasion variance (DS-6); plan-data dependence (baselines); and attribution separation (flags are not cases). These are stated per family above and consolidated in Lesson 03.

## 4. Architecture and Internal Working

### 4.1 Indicator record structure (course standard)

Each indicator is recorded as: ID | family | property-level definition | observation source and reach | TP conditions | FP causes (enumerated) | FN scope | corroboration required | trust row/phase observed | supported defensive action | evidence tier.

This structure is the detection analogue of Module 08's technique record; the corroboration and supported-action fields are what make an indicator a usable control input rather than an alarm generator.

### 4.2 Corroboration rules (multi-source)

- Cell/broadcast + records absence -> attribution-capable combination (Lesson 05 workflow).
- Cell/broadcast + signal anomalies only -> suspicion, unresolved.
- Registration telemetry alone -> operational anomaly (fault-confounded), never a rogue conclusion.
- Transition data -> composition finding (path owner), never identity.

### 4.3 Indicator-to-trust mapping

CB/SE families observe T-1 (broadcast trust premise); RG observes T-2/T-4 outcomes indirectly via serving telemetry; TR observes S-2 path composition. None observes T-3 directly (the absence of network authentication is a specification property, visible in UE behaviour only as continued interaction - unsurprising). This mapping prevents the classic error of expecting "authentication indicators" to reveal a false cell in GSM (there is nothing to fail).

## 5. Architecture Diagram

```mermaid
flowchart TB
    subgraph FAM["Indicator families"]
        direction LR
        CB["Cell/broadcast<br/>CB-1..CB-3"]
        SE["Signal/environment<br/>SE-1..SE-2"]
        RG["Registration/procedure<br/>RG-1..RG-3"]
        TR["Transition/composition<br/>TR-1"]
    end
    subgraph SRC["Sources"]
        direction TB
        RAD["Passive receiver set"]
        LOG["UE logs"]
        CORE["Serving-core aggregates"]
        PLAN["Plan/authorisation data"]
    end
    RAD --> CB
    RAD --> SE
    LOG --> RG
    CORE --> RG
    PLAN --> CB
    PLAN --> TR
    CORE --> TR
```

*Figure 1 - Indicator families and their sources; each requires plan/records cross-reference for weight.*

```mermaid
flowchart LR
    SINGLE["Single indicator"] -->|"low weight"| SUSP["Suspicion only"]
    MULTI["Cell + records absence<br/>+ completeness argument"] -->|"moderate-high"| ATTR["Attribution-capable"]
    REGONLY["Registration telemetry alone"] --> OPANOM["Operational anomaly<br/>(fault-confounded)"]
    TRANSONLY["Transition data"] --> COMP["Composition finding<br/>(path owner)"]
```

*Figure 2 - Corroboration ladder (§4.2).*

## 6. Cellular Technologies Involved

Regime-specific expression: GSM columns (CB/RG under cleartext conditions), LTE (RG at initial attach), SA (CB/SE only for rogue inference; SUCI presentation makes RG identity spikes non-permanent), NSA/EPS interworking (TR composition). Paging indicators span all (Module 02 Lesson 03).

## 7. Protocols and Interfaces

Observed at: Um/Uu broadcast and opening exchanges (TS 24.008/24.301/24.501; TS 36.331/38.331), selection procedures (TS 36.304/38.304/23.122), serving-core record surfaces (TS 36.413/38.413 families). Indicators are defined against these surfaces without configuring or monitoring them.

## 8. Authentication and Security Mechanisms

Indicator interpretation depends on the regime's mechanisms: in mutual regimes, P4 terminations are expected; in GSM, continued interaction is expected. An indicator's meaning is regime-relative, which makes regime labelling (Lesson 01 DS-5) non-negotiable. SUCI changes RG-1's semantics: permanent-presentation spikes should be structurally absent on SA paths; their presence indicates path or provisioning anomalies - themselves gradeable findings.

## 9. Attack Surface Analysis

Detection surface vis-à-vis evasion: the adversary's required position (camping, interaction) produces CB/SE artefacts necessarily (T-1 premise), while RG/TR artefacts are implementation- and path-dependent. Robust B-lane detection therefore leans on CB+records combination; RG/TR provide composition and operational context. Evasion (ephemeral, mimetic parameters) degrades CB specificity but not records absence at the claimed identity - the anchoring discriminator remains the strongest single test (Module 03 Lesson 05; persistence tax L-3). The detection-attack surface is dominated by baseline/plan currency and record completeness rather than exotic signal features, consistent with the published record that multi-indicator methods outperform signal-only heuristics.

## 10. Threat Model

- **Adversary B (observed):** active false cell under regime conditions; the indicator sets above bound what may be claimed about it.
- **Evasion variants:** ephemeral presence, plan-mimetic parameters, no-forced-termination behaviour - recorded as FN scope, never as confidence inflation.
- **Analyst error (detection adversary):** single-indicator escalation, unstated alternatives, stale baselines - the failures this lesson's structure prevents.
- **Assumptions under test:** plan currency; record completeness; baseline scope; device-class variance; regime classification.

## 11. Documented Vulnerabilities and Research

- **Standardised basis:** broadcast trust premise and presentation ordering (Modules 01-06).
- **Experimental record:** multi-indicator detection studies with false-positive analyses (Module 15); measurement literature discrediting single signal-strength heuristics across studied deployments.
- **Documented incident workflow:** rogue-cell investigations relied on plan+records correlation (Module 03/05 records).
- **Implementation-dependent:** baseline quality, plan data, device logs, per-estate confounders.
- **Negative results:** no specification-defined universal detector; passive classes undetectable; single indicators repeatedly shown insufficient.

## 12. Offensive Security Research Perspective

Triage each indicator by whether it follows from the adversary's *required position* (robust) or from *optional implementation choices* (evadable). CB+records absence belongs to the former class; SE heuristics and some RG patterns to the latter. This triage, not any monitoring technique, is what this lesson teaches.

## 13. Defensive Security Analysis

- Indicator-register maintenance with metrics per entry.
- Corroboration rules enforced in review (Figure 2 ladder).
- Baseline/plan/log completeness treated as security controls (Lesson 01).
- Per-family retest after any change to plan, regime, or serving policy.
- Explicit non-conclusions in every report.

## 14. Detection and Mitigation

Detection of indicator misuse: peer review against the record structure; cross-check with controls. Mitigation of the underlying interference risk remains Module 01 closure (SUCI/admission/lifecycle). This lesson's contribution is measurement honesty, not closure.

## 15. Research Exercise

1. Complete the indicator record structure for CB-1, RG-2, and TR-1 (all eleven fields, synthetic operator Fictional-01).
2. Grade five claims by family and metric completeness: (a) "we saw an IMSI catcher because signal jumped"; (b) "P4 terminations with zero core records and plan mismatch, temporary cells excluded"; (c) "downgrade cluster after published steering change"; (d) "duplicate cell ID in two cities"; (e) "passive harvest proves false cell".
3. Design a corroboration set for SE-1 that is not satisfied by signal strength alone; state the records artefact that completes it.
4. Rewrite three claims into the corroboration ladder's categories (suspicion / attribution-capable / operational anomaly / composition).

## 16. Example Scenarios

### Scenario A - Attribution-capable combination (fictional)

Plan mismatch (CB-1) persists across two receivers for an hour; core records for the claimed identity show no associations in the verified window; temporary-cell register excludes authorised presence; UE logs show repeated P4 terminations. Disposition: rogue-base-station attribution candidate, moderate confidence, B-lane; regulatory/operator process owner. **Lesson:** the ladder, not any single row.

### Scenario B - Signal-only suspicion (fictional)

One handset shows a strong signal from an unusual neighbour and drops to 2G once. Recorded as unresolved suspicion: SE-1 with weak weight, alternatives (coverage, optimisation) unexcluded, no identity evidence. **Lesson:** correct restraint.

### Scenario C - Composition finding (fictional)

A steering change is followed by a mass SA-to-EPS transition cluster. TR-1 with change-record correlation: composition finding, path owner; identity exposure graded per EPS column, not from transition volume.

### Scenario D - Passive harvest misfiled (fictional)

A passive pseudonym timeline is offered as "catcher detection". Returned: no active presence evidenced; class-A privacy subject; prevention-weighted controls are the only applicable ones.

## 18. Technical Interview Questions

1. State the three metrics and apply them to RG-2.
2. Why is records absence stronger than any signal feature for attribution?
3. What does the corroboration ladder refuse that a score-based detector would allow?
4. How does regime labelling change RG-1's meaning between LTE and SA?
5. Which evasion behaviours are recorded as FN scope, and why is that not an excuse?
6. What makes SE-1's weight low even in a real anomaly?
7. Which artefacts prove a baseline is current?

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Attribution-capable combination | Corroborated multi-source set supporting case selection (not a verdict) |
| Corroboration ladder | Rules mapping observation sets to maximum justified criteria (§4.2) |
| Duplicate identity geography | Same cell identity claimed in implausibly separated places |
| Evidence tier | Standardised / lab-demonstrated / measured / documented / implementation-dependent |
| FN scope | Behaviours the indicator cannot observe |
| Indicator record | Eleven-field detection analogue of the technique record (§4.1) |
| Plan mismatch | Broadcast parameter set inconsistent with authoritative planning |
| P4-termination cluster | Repeated failed mutual-AKA episodes without anchored records |

## 19. Knowledge Assessment

**Short answers:**

1. Which family is decisive only with records?
2. Which family is weakest alone?
3. Which indicator observes path composition?
4. Which trust row is not directly observable?

**Applied:**

5. Grade: (a) "P4 cluster + zero records + plan mismatch"; (b) "best-server jump"; (c) "downgrade volume spike post change"; (d) "SUCI-only presentations during anomalous camping".
6. Fill the CB-1 record for fictional Operator Fictional-01 in eleven fields.

**Answer-key outline:** (1) Cell/broadcast. (2) Signal/environment. (3) TR-1. (4) T-3. (5) (a) attribution-capable candidate, moderate; (b) suspicion only; (c) composition finding; (d) P3-concealed - investigate P0/path, no identity claim. (6) Per §4.1 structure with all fields populated at property level.

## 20. Summary

Indicators exist in four families - cell/broadcast, signal/environment, registration/procedure, transition/composition - each with bounded standalone weight, enumerated benign causes, and stated blind scope. Records absence at the claimed identity, with a completeness argument, is the attribution discriminator; registration telemetry is operational context; transitions are composition findings; signal heuristics are suspicion only. The indicator record structure and corroboration ladder convert these maxims into reviewable artefacts. Lesson 03 now formalises false positives, false negatives, and confidence levels.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.304, *UE procedures in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/36304.htm
2. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* - https://www.3gpp.org/ftp/Specs/html-info/38304.htm
3. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/23122.htm
4. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
5. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
6. 3GPP TS 36.413, *E-UTRAN; S1 Application Protocol (S1AP)* - https://www.3gpp.org/ftp/Specs/html-info/36413.htm
7. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* - https://www.3gpp.org/ftp/Specs/html-info/38413.htm

**Research context**

8. Published cellular detection and privacy-measurement studies are reviewed with full, verified citations in Module 15. This lesson asserts no prevalence claim and no specific detector result.

---
