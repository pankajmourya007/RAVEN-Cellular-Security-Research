# Lesson 03: Authentication Downgrade — Threat Model and Evidence

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define the three downgrade senses precisely (negotiation, regime, interworking reversion) and assign each its mechanism owner and evidence type (Lesson 05 of Module 04 recap, now as the lesson subject).
2. State the three-conjunct composition condition (path admitted × steering lands × presentation conditions yield) and analyse which conjunct each documented research result actually exercised.
3. Grade the evidence record honestly: what is standardised, what is laboratory-demonstrated, what is field-measured, and what remains hypothetical per sense.
4. Explain why mutual AKA is not "broken" by downgrade (the UE authenticates under the weaker regime's standard, or not at all in GSM) and why the correct finding is path-scoped.
5. Map defensive levers per conjunct (admission, steering/anchoring, presentation closure) and state the residual post-mitigation model.
6. Evaluate downgrade claims in media/vendor material for regime naming, conjunct attribution, and evidence grade.

## 2. Introduction

Downgrade is the most consequential and least precisely discussed mechanism in rogue-base-station security. The popular narrative imagines an adversary "breaking" 5G. What the documented record actually shows is different and, for defenders, more actionable: UEs follow configured paths into older regimes, and older regimes retain their own specified properties. The adversary may need to contribute nothing but a radio environment; the configuration supplies the rest.

This lesson assembles the evidence record by sense, states exactly which links were demonstrated and under what conditions, and derives the per-conjunct defensive model.

## 3. Technical Background

### 3.1 Three senses, one phrase

- **D-1 Negotiation downgrade:** algorithm/capability sets negotiated; policy allow-lists decide actual protection (null/legacy acceptance). Owner: algorithm policy. Evidence: configuration artefacts; device-class conformance records.
- **D-2 Regime downgrade:** RAT/PLMN selection lands the UE in a weaker column (LTE/GSM) where that column's authentication and presentation rows apply. Owner: admission/steering/radio planning. Evidence: path inventories; broadcast/steering configuration; transition telemetry.
- **D-3 Interworking reversion:** episode mechanics (CSFB voice, EPS↔5GC transitions, NSA anchoring) place the UE in an older core's procedures temporarily. Owner: voice/interworking architecture. Evidence: interworking inventory; per-episode records.

### 3.2 The composition condition (three conjuncts)

For permanent-identity yield via downgrade:

**(K1) Path admitted:** the device and network permit the weaker RAT/domain (multi-mode UE + admission policy + anchoring/continuity enablement).

**(K2) Selection lands there:** broadcast steering/priorities/reselection and service triggers actually place the UE in that column for the episode (idle reselection, fallback for voice, redirection).

**(K3) Presentation conditions yield:** in that column, bootstrap/identity-request circumstances present the permanent identity recoverably (GSM: specified; LTE: initial-attach conditions; UMTS: conditioned).

All three are configuration/procedure facts. Breaking any one changes the outcome; the documented research record exercises different subsets in different studies.

### 3.3 What the evidence record supports per sense

- **D-1:** legacy/weak algorithm acceptance is documented per class (GSM no-cipher heritage; device-class null-acceptance variance). Grade: implementation-dependent policy surface; not a generation property.
- **D-2:** path-based composition studied in downgrade-composition research; GSM columns' specified properties anchor the K3 side (standardised); actual steering configurations are deployment-specific. Grade: mechanisms standardised; exploitability per audited configuration.
- **D-3:** interworking/CSFB/NSA are architectural facts (Module 01 Lesson 07; TS 23.272). Their identity consequence is the weaker column's rows for the episode. Grade: architectural; exposure per population/path.
- **Negative record:** no consensus evidence that downgrade breaks mutual AKA cryptography; it routes around it by selecting a regime whose standard is weaker or absent.

## 4. Architecture and Internal Working

### 4.1 Composition walk (conceptual)

1. UE in strong regime with a legitimate context (5G SA, 5G-GUTI).
2. Trigger (mobility edge, voice need, steering policy, coverage condition) opens an interworking/fallback path (K1 satisfied by deployment design).
3. Selection machinery (TS 23.122/TS 36.304/TS 38.304 rules + broadcast steering) lands the UE in LTE/GSM (K2).
4. In that column, bootstrap or service procedure reaches identity conditions (K3); presentation follows that column's rows.
5. Return to strong regime when path recovers; protections resume per episode.

The analyst records, per step, the artefact proving it happened (path log, steering config, presentation record). Any claim without all three K-artefacts is a partial composition statement and is graded as such.

### 4.2 What downgrade does NOT do

- It does not forge 5G AKA or its confirmation (the UE is simply not running it).
- It does not raise the false cell's ceiling in the weaker column beyond that column's model (M-GSM/M-LTE rows).
- It does not by itself cause presentation: K3 remains a separate condition (e.g., valid temporary identity in LTE may avoid permanent involvement even after fallback).
- It does not convert C-LegitComp findings into B-lane ones (anchoring remains the fork).

### 4.3 Evidence-attribution matrix

| Study class | K1 | K2 | K3 | Grade |
| --- | --- | --- | --- | --- |
| GSM-column specification analysis | standardised | standardised | standardised | Property (no experiment needed) |
| LTE false-cell laboratory | lab setup | lab setup | demonstrated | Experimentally demonstrated (lab) |
| Downgrade-composition research | modelled | modelled | anchored in column properties | Mechanisms standardised; exploitability per configuration |
| Field measurement of RAT transitions | measured | measured | inferred per column | Deployment-scoped measurement |
| Media "5G broken" claim | unstated | unstated | unstated | Ungraded narrative |

### 4.4 Defensive reading of return paths

Return to the strong regime (step 5) re-establishes contexts, but observations during the weak episode persist (adversary collected then). Mitigation is therefore preventive at K1/K3: close admission, protect presentation. Post-hoc detection of the episode (transition telemetry) is corroborative, never corrective.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph COMP["Three-conjunct composition"]
        direction TB
        K1["K1 Path admitted<br/>owner: admission/interworking"]
        K2["K2 Selection lands<br/>owner: steering/planning"]
        K3["K3 Presentation yields<br/>owner: serving policy + concealment"]
        K1 --> K2 --> K3
    end
    OUT["Permanent-identity yield<br/>(weak column rows)"]
    COMP --> OUT
    BREAK["Break any conjunct:<br/>outcome changes"]
    COMP -.-> BREAK
```

*Figure 1 — Conjunct model with owners. Findings name the broken/standing conjunct.*

```mermaid
sequenceDiagram
    participant UE as UE
    participant SA as 5G SA
    participant LTE as LTE/EPC
    participant GSM as GSM
    UE->>SA: registered (SUCI/wall protections)
    Note over UE,SA: Trigger: voice / coverage / policy
    UE->>LTE: fallback/interworking episode
    Note over UE,LTE: EPS rows apply (context or bootstrap)
    UE->>GSM: further fallback (if admitted)
    Note over UE,GSM: GSM rows apply (one-way, presentation conditions)
    UE->>SA: return when path recovers
    Note over UE,SA: Protections resume; collected data persists
```

*Figure 2 — Episode walk. Protection is episodic; collection is permanent.*

## 6. Cellular Technologies Involved

- **Selection:** PLMN/RAT mechanisms (TS 23.122; TS 36.304; TS 38.304).
- **Interworking:** N26/CSFB/NSA lineages (TS 23.272; TS 23.501 context).
- **AKA regimes:** GSM/UMTS/EPS/5G families (the columns' standards).
- **Voice continuity:** IMS vs. CSFB configuration.
- **Device:** multi-mode capability and policy (T-7).

## 7. Protocols and Interfaces

The composition touches: broadcast/steering information (TB-1), registration/attach/fallback NAS procedures (TB-1 relayed via TB-3), and interworking core interfaces (TB-4 custody for context translation). No messages are reproduced; Module 06 details protocol security, Module 01 Lesson 07 details roaming/interworking architecture.

## 8. Authentication and Security Mechanisms

- Under K3-GSM: one-way authentication (Lesson 01 of Module 04 rows).
- Under K3-LTE: mutual AKA with presentation branch (Module 04 Lesson 03).
- Under K3-UMTS: mutual AKA with conditioned presentation.
- 5G AKA/home confirmation applies only when the SA regime actually runs.

The downgrade finding is thus a statement about *which mechanism set applied*, never about a mechanism being defeated.

## 9. Attack Surface Analysis

1. **DG-1 Admission surface (K1):** RAT/domain enablement, anchoring choice, continuity mechanism.
2. **DG-2 Steering surface (K2):** broadcast priorities/offsets, PLMN lists, service triggers.
3. **DG-3 Presentation surface (K3):** per-column identity conditions (the familiar register).
4. **DG-4 Negotiation surface (D-1):** algorithm allow-lists.
5. **DG-5 Evidence surface:** transition telemetry, per-episode labelling, configuration inventories.
6. **DG-6 Claim surface:** regime naming and conjunct attribution in reports.

## 10. Threat Model

- **Adversary B:** gains from K2 environments it can present claims into, and from K1/K3 configuration; needs no credentials. Ceiling = weak-column model rows for the episode.
- **Adversary A:** harvests during weak episodes (cleartext presentation, class-weak ciphering in GSM).
- **Configuration adversary (risk owner):** admitted paths, permissive steering, weak allow-lists, retained legacy service. Not a malicious party; an audit object.
- **C-LegitComp:** not a downgrade adversary (it stays anchored); keep separate.
- **Assumptions under test:** path inventory current; steering aligned to admission; per-episode labelling available; device classes scoped.

## 11. Documented Vulnerabilities and Research

- **Standardised:** GSM columns' properties; interworking mechanisms' existence (TS 23.272; TS 23.501); selection rules (TS 23.122/36.304/38.304).
- **Experimentally demonstrated:** LTE false-cell presentation under conditions (lab); RAT-transition measurement studies in studied deployments; device-class negotiation variances.
- **Implementation-dependent:** specific operator path sets/steering; allow-lists; per-class UE policy.
- **Hypothetical/claim-tier:** "downgrade defeats 5G AKA" (no consensus; refuted sense-wise in §3.3 negative record) and any content-decryption claim in mutual regimes.
- **Citations:** full, verified references in Modules 01 (Lesson 7), 08 (Lesson 2), 15.

## 12. Offensive Security Research Perspective

Analytical questions only:

1. Which conjunct does the evidence actually demonstrate (K1/K2/K3)?
2. Which regime's rows apply during the episode, and which mechanism set therefore governs?
3. What configuration artefacts evidence each conjunct for a given estate?
4. What would falsify the downgrade claim (e.g., path absent, steering not taken, valid context maintained)?

## 13. Defensive Security Analysis

- **K1:** admission restriction, sunset, anchoring consolidation, continuity via IMS.
- **K2:** steering minimisation aligned with admission; plan integrity; service-trigger review.
- **K3:** presentation closure per column (SUCI SA correctness; request restraint; context validity for LTE).
- **D-1:** allow-list hygiene.
- **DG-5:** transition telemetry + per-episode labelling so findings are measurable.

## 14. Detection and Mitigation

- **Signals:** RAT-transition volumes by population, per-episode regime labels, presentation events within weak episodes, steering-change correlation.
- **Limits:** legit fallback is common (coverage/voice); attribution needs baselines, change records, and per-column presentation evidence.
- **Mitigation order:** K1 → K2 → K3 → D-1 → telemetry. (Path closure before steering polish before crypto posture.)

## 15. Research Exercise

1. Build the three-sense table with owner, artefact, evidence grade, and one fictional example finding each.
2. For a fictional estate (SA handsets, NSA district, GSM fleet, CSFB enabled), complete the K-matrix per population and identify the standing conjunct(s).
3. Rewrite three claims with conjunct attribution: (a) "downgrade attack broke 5G authentication"; (b) "fallback to 2G is the real IMSI catcher"; (c) "we saw a RAT transition, therefore attack".
4. Draft DG-5 telemetry requirements (fields, labels, baselines) as audit questions only.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Voice fallback (D-3)

VoLTE unavailable in a fictional area → CSFB episode to GSM. K1 standing (admission), K2 standing (steering), K3 GSM rows. Finding: interworking/voice owner, not "5G broken". **Lesson:** episode mechanism named.

### Scenario B — Steering drift (D-2)

A fictional broadcast-priority change shifts idle UEs toward GSM. K2 becomes the standing conjunct; plan review identifies stale configuration. Fix: steering restoration + plan diff control. **Lesson:** K2 is configuration-owned and measurable.

### Scenario C — Negotiation finding (D-1)

Fictional device class accepts null cipher although network forbids. Owner: procurement/device. No generation claim. **Lesson:** D-1 stays per-class.

### Scenario D — Claim repair

"We observed IMSI capture after downgrade" → rewrite: which population, which episode, which column, which presentation record, which K-conjuncts evidenced. Ungraded until complete. **Lesson:** DG-6 discipline.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Conjunct (K1–K3) | Necessary components of downgrade yield (admitted, lands, yields) |
| D-1/D-2/D-3 | Negotiation / regime / interworking downgrade senses |
| Episode | Bounded period in a weaker regime with defined entry/exit |
| Per-episode labelling | Recording the regime governing each time window in telemetry |
| Regime naming rule | State the satisfied regime's standard, not the marketed generation |

## 18. Technical Interview Questions

1. Distinguish the three downgrade senses with one owner and one artefact each.
2. State the three-conjunct condition and explain why each conjunct alone is insufficient.
3. Which conjunct does a laboratory LTE false-cell study exercise, and which does a CSFB deployment exercise?
4. Why is "downgrade breaks AKA" wrong? What actually happens to the UE's beliefs?
5. Order the defensive levers and justify the order.
6. What telemetry makes downgrade findings measurable rather than anecdotal?
7. In what sense is a downgrade episode an "impersonation-by-proxy" (cross-reference Module 05 Lesson 02)?

## 19. Knowledge Assessment

**Short answers:**

1. Name the three senses.
2. Which conjunct owns "presentation yields"?
3. Which owner fixes admitted paths?
4. Which claim is ungraded until regime and conjuncts are named?

**Applied:**

5. Classify: (a) GSM voice episode with IMSI presentation; (b) null-cipher acceptance; (c) idle reselection mass event after broadcast change; (d) NSA anchoring in a district.
6. Write the one-paragraph K-matrix summary for a fictional SA/NSA/GSM estate with CSFB enabled.

**Answer-key outline:** (1) Negotiation, regime, interworking. (2) K3 (serving policy + concealment). (3) K1 (admission/interworking owner). (4) Any downgrade claim without regime+conjuncts+evidence grade. (5) (a) D-3/K3; (b) D-1; (c) D-2/K2; (d) D-3 anchoring. (6) Per population: standing conjuncts, artefacts, grades, owners.

## 20. Summary

Downgrade is a three-sense, three-conjunct composition whose evidence must be attributed per conjunct and per regime. The record supports: specified legacy properties, laboratory presentation demonstrations, architectural interworking facts, and per-class negotiation variances. It does not support: AKA cryptography breaks or content-decryption ceilings. Defence is ordered K1→K2→K3 with telemetry making outcomes measurable. Lesson 04 now treats broadcast and selection manipulation concepts at threat-model level.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* (PLMN selection) — https://www.3gpp.org/ftp/Specs/html-info/23122.htm
2. 3GPP TS 36.304, *UE procedures in idle mode* (LTE selection) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
3. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* (NR selection) — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
4. 3GPP TS 23.272, *Circuit Switched (CS) fallback in EPS; Stage 2* (interworking episode) — https://www.3gpp.org/ftp/Specs/html-info/23272.htm
5. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (SA rows) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
6. 3GPP TS 33.401, *SAE Security architecture* (EPS rows) — https://www.3gpp.org/ftp/Specs/html-info/33401.htm

**Research context**

7. Downgrade-composition research, RAT-transition measurement studies, negotiation-policy findings, and interworking architecture records are reviewed with full, verified citations in Modules 01 (Lesson 7), 08 (Lesson 2), 14, and 15. No prevalence claim is asserted here.

---
