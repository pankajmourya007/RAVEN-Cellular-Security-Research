# Lesson 04: Device-Based, Operator-Side, and Research Detection Compared

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Compare three detection vantage points - device-based, operator-side, and research/third-party observation - by data access, scope, latency, privacy implications, evidence quality, and failure modes.
2. Explain why each vantage sees a different slice of the observation sources from Lesson 01, and why their findings have different corroboration needs.
3. Analyse device-based limits specifically: per-device scope, logs completeness, platform variance, user-visible indications, and privacy of on-device collection.
4. Analyse operator-side limits: anchoring-only visibility (cannot see unanchored false cells directly), aggregate-not-subscriber data, and lawful/records interfaces.
5. Evaluate combined architectures (device signals + operator records + research observation) and state the division of labour each part performs.
6. Grade comparative claims ("phones can detect catchers", "operators can always see it", "researchers have the full picture") against the vantage table.

## 2. Introduction

Detection is not one activity but a family of activities performed from different positions in the system. A handset's modem sees its own radio neighbourhood intimately but nothing else; an operator's core sees anchoring records at population scale but not unanchored transmitters; an independent researcher sees controlled local radio phenomena but rarely both record sets. Each vantage has a characteristic slice of truth, a characteristic blind spot, and a characteristic privacy cost. This lesson builds the comparison table and the combined-architecture reasoning that Lesson 05's decision flows will consume.

## 3. Technical Background

### 3.1 Vantage point definitions

- **Device-based:** software/hardware within a UE (modem logs, OS-level indications, third-party apps) acting on that device's observations.
- **Operator-side:** network functions' own telemetry and records (serving core, RAN O&M, interworking, plan systems).
- **Research/third-party:** independent receive-only observation, measurement campaigns, and published analysis, typically local/temporal but method-controlled.

(A fourth, lawful-authority vantage exists via records access; it is governance-framed and treated in Module 11 boundaries, not as a technical detector.)

### 3.2 Comparison table (normative for the module)

| Dimension | Device-based | Operator-side | Research/third-party |
| --- | --- | --- | --- |
| Data access | This device's radio + logs | Anchoring, contexts, aggregates, plan | Local RF + published/authorised data |
| Scope | One UE | Network-wide | Local/temporal, method-dependent |
| Latency | Immediate | Near-real-time to audit-cycle | Publication-cycle |
| Blind spots | Other devices; unlogged events; protected phases | Unanchored cells (no records); passive-only; non-consumer devices | Full records (rarely); full population (rarely) |
| Evidence quality | Per-device, class-variable | Decisive for anchoring where complete | Reproducible method, limited scope |
| Privacy cost | On-device collection; app trust | Subscriber records (governed) | Observation of public RF; data handling duties |
| Typical claim ceiling | Suspicion/indication | Operational anomaly/anchor verification | Method-grade demonstration |

### 3.3 Device-based specifics

Strengths: immediate, per-user, sees the radio it experiences (camping anomalies, abrupt transitions, failure patterns), can warn the user. Limits: only one vantage; logs incomplete/vendor-variable (T-7); cannot see anchoring (no core access); cannot prove a cell was false (only that behaviour was odd); app-layer collection itself is a trust and privacy question (what is recorded, where stored, who receives). Claims of "phone detects IMSI catchers" therefore grade at best Low-to-Moderate indication, per class, with the privacy design of the app included in the assessment.

### 3.4 Operator-side specifics

Strengths: anchoring truth for claimed identities, aggregation across population, plan/authorisation registers, composition telemetry. Limits: a standalone false cell that never anchors produces *no records* - operator detection is largely absence-based (with completeness arguments), or composition-based (transitions), or anomaly-based on genuine traffic; it is not direct observation of the false transmitter. Claims of "operator can always see it" are false; claims of "operator sees nothing" contradict the absence-based method and documented incident workflows.

### 3.5 Research/third-party specifics

Strengths: controlled receive-only methodology, reproducibility, independence from both user and operator, ability to publish negative results. Limits: legal scope of observation (Module 07 Lesson 03), local coverage, no record access by default, and publication latency. Case-study standards (Module 15) exist precisely because this vantage must argue its method rigorously.

## 4. Architecture and Internal Working

### 4.1 Combined architecture (division of labour)

- Device layer contributes *local indicators and user-facing context* (Lesson 02 SE/RG subsets).
- Operator layer contributes *anchoring verification, plan/authorisation registers, composition telemetry*.
- Research layer contributes *independent radio confirmation, method reproducibility, and negative-result publication*.

The strongest defensible composite is a pipeline in which each layer's claim stays within its ceiling (Table §3.2) and the layers are joined only at documented correlation steps (Module 11 evidence discipline). No layer alone reaches "High" attribution.

### 4.2 Why the vantages disagree (and both be right)

A device may flag odd behaviour where the operator sees nothing (unanchored cell); an operator may see an anomalous registration pattern no single device noticed; a researcher may observe a broadcast anomaly that records cannot confirm (logging gap) or refute (plan lag). Disagreement is expected and is information: it localises the uncertainty to a layer.

### 4.3 Privacy-by-vantage

Device collection risks user surveillance by software (trust question); operator records are governed data (retention/access); research observation handles third-party emissions (Module 07 Lesson 02B). Each vantage needs its own privacy control statement (Module 09 Lesson 04 PIA form applies to each).

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph DEV["Device-based"]
        direction TB
        D1["Local radio indicators"]
        D2["User-visible context"]
    end
    subgraph OPS["Operator-side"]
        direction TB
        O1["Anchoring records (absence/presence)"]
        O2["Plan/authorisation registers"]
        O3["Composition telemetry"]
    end
    subgraph RES["Research/third-party"]
        direction TB
        R1["Independent RF confirmation"]
        R2["Reproducible method + negatives"]
    end
    D1 --> JOIN["Documented correlation steps"]
    O1 --> JOIN
    R1 --> JOIN
    JOIN --> GRADE["Graded composite claim<br/>(never High without replication)"]
```

*Figure 1 - Division of labour; each layer feeds the join with its own ceiling.*

```mermaid
flowchart TB
    subgraph BLIND["Blind spots"]
        direction LR
        B1["Device: other UEs, anchoring"]
        B2["Operator: unanchored transmitter, passive-only"]
        B3["Research: records, population"]
    end
    NOTE["Disagreement between vantages localises uncertainty"]
    BLIND ~~~ NOTE
```

*Figure 2 - Complementary blind spots.*

## 6. Cellular Technologies Involved

Regime expression: device logs surface LTE P3-branch oddities and SA/legacy transitions; operator records surface anchoring across SA/EPS/GSM columns; research observation surfaces broadcast claims in any column. SUCI changes device/operator identity semantics (presentation concealed on SA) without changing vantage structure.

## 7. Protocols and Interfaces

Same surfaces as Lessons 01-03: NAS/RRC opening procedures, broadcast, paging, S1AP/NGAP record families, plan systems. The lesson adds no protocol content; it asks *who can see which surface* - a question answerable from Module 01 Lesson 05's map.

## 8. Authentication and Security Mechanisms

Vantage determines which mechanisms are observable: device sees AKA outcomes for itself; operator sees anchoring and confirmation; research sees neither but sees broadcast and behaviour. No vantage observes protected content, and none authenticates a cell - attribution remains records-based (Module 03 Lesson 05). The comparison prevents the error of expecting a device to "authenticate the tower" or an operator to "see the fake radio".

## 9. Attack Surface Analysis

Vantage-specific failure surfaces:

- VS-1 Device app trust (over-collection, false warnings).
- VS-2 Device log incompleteness/variance.
- VS-3 Operator aggregation blindness (low-volume events).
- VS-4 Operator records completeness/retention.
- VS-5 Research coverage/legal scope.
- VS-6 Composite join errors (uncorroborated correlation).
Each with a control: privacy review (VS-1), class scoping (VS-2), telemetry design (VS-3), completeness arguments (VS-4), method statements (VS-5), Module 11 correlation discipline (VS-6).

## 10. Threat Model

- **Observed adversary B:** visible differently per vantage (§4.2); composite reasoning required.
- **Evasion:** affects all vantages differently (ephemeral cells weaken research observation; protected phases weaken devices; low volume weakens operator aggregates) - recorded as per-vantage FN scope.
- **Vantage adversaries:** malicious/overreaching device software (VS-1), record misuse (VS-4), observation beyond scope (VS-5).
- **Assumptions under test:** app privacy design, log class scope, aggregate design, completeness arguments, legal observation basis, join discipline.

## 11. Documented Vulnerabilities and Research

- **Experimental record:** multi-indicator detection in research settings; device-log-based analyses; operator-correlation incident workflows (Module 15 records).
- **Standardised structure:** what each vantage can see follows from interface/boundary maps (Modules 01-06) - gradeable by derivation, not experiment.
- **Implementation-dependent:** every real system's blindness and data quality.
- **Negative:** no vantage alone reaches high-confidence attribution in the general case; no device app is a specification-defined detector.

## 12. Offensive Security Research Perspective

Questions for any comparative claim: which vantage is asserted? with which data? at which ceiling? what does the other vantage say? A claim that survives cross-vantage questioning ("device flagged X; operator records show Y; research observed Z") is method-grade; a single-vantage claim is at its ceiling only.

## 13. Defensive Security Analysis

- Device: privacy-reviewed minimal collection; class-scoped claims; user-facing warnings bounded.
- Operator: completeness arguments, aggregation design, access governance.
- Research: legal basis, method statements, negative publication.
- Composite: documented joins, per-layer ceilings, confidence per Lesson 03.

## 14. Detection and Mitigation

Detect comparative errors: missing vantage in claim, ceiling breach, join without documentation. Mitigate: restate per layer or return (Module 08 Lesson 05). No operational detection of rogue cells is added beyond prior lessons.

## 15. Research Exercise

1. Complete the §3.2 table from the course's boundary maps with one citation family per row.
2. For a fictional incident (device flag + no operator records + research observation), write the per-layer statements and the join steps, listing what remains unresolved.
3. Grade three claims: "phones always detect catchers"; "operators see all fake cells"; "researchers can prove attribution alone".
4. Draft the privacy-control statement for each of the three vantages in fictional deployment.

## 16. Example Scenarios

### Scenario A - Cross-vantage corroboration (fictional)

Device indicates repeated attach failures near a site (Low, per-device); operator aggregate shows a matching P4-termination cluster with no core identity records in the window (Moderate with completeness argument); research observation records plan-mismatched broadcast for the area (Low-Moderate alone). Joined at documented steps: Moderate-High anomaly attribution candidate; regulatory process follows. **Lesson:** the composite is earned stepwise.

### Scenario B - Single vantage at ceiling (fictional)

A phone app warns "IMSI catcher nearby" from signal anomalies alone. Graded: Low indication, class-scoped, privacy design reviewed; not an attribution. **Lesson:** ceiling respected.

### Scenario C - Operator blindness stated (fictional)

An unanchored short-lived cell leaves no core records; the operator report says "no records; completeness argument attached; FN scope includes ephemeral cells". **Lesson:** honest absence.

### Scenario D - Research scope limit (fictional)

A research observation sees a broadcast anomaly but cannot access records; published as method-grade local finding with explicit unconfirmed attribution. **Lesson:** vantage limit disclosed.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Aggregation blindness | Loss of low-volume events in population statistics |
| Completeness argument | Justification that searched records would exist if the event were real |
| Device-based detection | Detection from a single UE's observations/logs |
| Operator-side detection | Detection from core/RAN records and plan data |
| Research/third-party detection | Independent observation and published method |
| Vantage point | Position in the system determining data access |
| VS register | Vantage-specific failure surfaces (§9) |

## 18. Technical Interview Questions

1. Tabulate what each vantage can and cannot see for one event class (e.g., unanchored false cell).
2. Why is the operator vantage decisive for anchoring but blind to a standalone false cell?
3. What can a device claim at most, and with what class scoping?
4. How does a composite claim stay within per-layer ceilings?
5. Which vantage publishes negative results, and why does that matter?
6. Where do privacy costs differ across vantages?
7. Why is disagreement between vantages informative rather than disqualifying?

## 19. Knowledge Assessment

**Short answers:**

1. Which vantage sees anchoring records?
2. Which vantage is per-device?
3. Which vantage is legally scoped observation?
4. Which register covers device-app trust?

**Applied:**

5. Grade: (a) "Operator has no record, therefore no rogue cell existed"; (b) "Device warned, therefore catcher confirmed"; (c) "Research observed anomaly, records unconfirmed - published as method-grade".
6. Write the join-step description for Scenario A in three lines.

**Answer-key outline:** (1) Operator-side. (2) Device-based. (3) Research/third-party. (4) VS-1. (5) (a) Returned: absence needs completeness argument and FN scope; (b) Low indication only, per class; (c) Correct with stated scope. (6) Join-1 device indication -> operator aggregate match (documented query, privacy controls); Join-2 operator records absence/presence; Join-3 research confirmation; each step records evidence and limits.

## 20. Summary

Detection vantages are complementary slices: devices see themselves, operators see anchoring and population, research sees controlled local radio. Each has ceilings, blind spots, and privacy costs. Composite claims join vantages only at documented steps, carry per-layer scopes, and rarely exceed Moderate-to-High without replication. Lesson 05 closes Module 10 with the decision flows and synthetic case analysis that operationalise this comparison.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.413, *E-UTRAN; S1 Application Protocol (S1AP)* - https://www.3gpp.org/ftp/Specs/html-info/36413.htm
2. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* - https://www.3gpp.org/ftp/Specs/html-info/38413.htm
3. 3GPP TS 36.304, *UE procedures in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/36304.htm
4. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* - https://www.3gpp.org/ftp/Specs/html-info/38304.htm
5. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
6. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

7. Published detection studies, device-log analyses, and operator-correlation incident records are reviewed with full, verified citations in Module 15. No prevalence or rate claim is asserted here.

---
