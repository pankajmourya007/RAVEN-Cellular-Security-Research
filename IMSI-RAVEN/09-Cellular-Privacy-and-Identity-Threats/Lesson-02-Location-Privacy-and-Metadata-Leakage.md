# Lesson 02: Location Privacy and Metadata Leakage

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Distinguish location granularities in cellular data (cell-level, area-level, TA/RA context, coarse presence) and their inference power.
2. Enumerate metadata classes emitted by normal operation (registration/area updates, paging, attach/detach, timing patterns, broadcast context) and those held in records.
3. Explain the leakage chain: metadata → linkage → inference, and the three mitigations (emission minimisation, lifecycle freshness, custody governance).
4. Grade documented location-privacy findings by observer class and evidence tier (Module 08 Lesson 05 vocabulary).
5. Evaluate common claims ("location is always known", "5G fixed location privacy", "SUCI hides where you are") precisely.
6. Map location/metadata controls to owners and retest artefacts.

## 2. Introduction

Location is the most informative of the linkage keys in Lesson 01's pipeline. Cellular operation necessarily reveals presence to the serving network and emits area-level context; what varies is who can collect it, how precisely it can be joined, how long it persists, and what governance applies. SUCI conceals *who* at presentation; it does not conceal *where* or *when* from observers or custodians. This lesson analyses that distinction and the documented record around it.

## 3. Technical Background

### 3.1 Location granularities and sources

- **Cell-level context:** which cell a UE is attached/camped to (serving records, handover history, broadcast observations).
- **Area-level:** Tracking Area / Location Area / Registration Area updates (idle-mode mobility signalling).
- **Presence-level:** attach/detach, paging responses, activity timing.
- **Home/custody-level:** subscriber records (address, billing context) - a different privacy subject (account data, not radio observation).

Granularity determines inference: cell-level plus timing supports movement reconstruction; area-level supports presence-in-region; timing alone supports activity patterns. Reports state granularity explicitly (a "location" claim without granularity is ungraded).

### 3.2 Metadata classes and their emission contexts

Normal operation emits: initial registration and re-registration, area/tracking updates on movement, paging when idle, service requests, and broadcast context (cell/area identity). Records at serving/home nodes retain subsets with retention policies; passive observers may hear the unprotected or broadcast portions (Modules 01-06 draw the exact protection lines per message class).

The analytic point: metadata is not a leak *by itself* - it is the functional data of a mobile network. Leakage is the unauthorised or over-retained *aggregation and linkage* of it. That distinction (function vs. leakage) is essential to grading claims and to recommending proportionate controls.

### 3.3 The leakage chain and three mitigations

Metadata → linkage (keys from Lesson 01) → inference (presence, trajectory, habits).

- **Emission minimisation:** reduce what must be emitted/retained (paging by temporary identities, essential-only records, retention limits).
- **Lifecycle freshness:** rotate temporary identities so linkage windows are short (reallocation policy, paging hygiene).
- **Custody governance:** access control, audit, expiry, purpose limits at V/H/P stores and translation points.

Configured weaknesses (permanent paging, long-lived temporaries, indefinite retention) each enlarge one link; SUCI does not touch any of the three.

### 3.4 Coordinate-based vs. identity-based location

Two different joins exist: (a) location to an identity (who was here?), and (b) location to a trajectory (was the same device here twice?). SUCI limits (a) at presentation; (b) persists via pseudonym continuity and timing. Multi-observation correlation (Module 09 Lesson 01) is usually (b) before it is ever (a) - the privacy harm that survives concealment.

### 3.5 Documented record

Peer-reviewed cellular-privacy measurement has repeatedly found that deployed networks emit linkable pseudonymous and paging metadata, and that retention/access governance varies; interconnection and records exposure classes are documented at TB-5/TB-4. Per-deployment prevalence is implementation-dependent and is never asserted here beyond studied scope. These findings are graded in Module 15's case studies.

## 4. Architecture and Internal Working

### 4.1 Metadata lifecycle (custody view)

Emission (UE/RAN) -> collection (serving/home records; passive vantage) -> aggregation (series per identity/pseudonym) -> retention (policy-bound store) -> access (operational, security, lawful, or illicit) -> inference. Each stage has an owner and an artefact (retention schedule, access log, aggregation minimisation rules). Privacy engineering acts at stages 1-4; abuse happens at 4-6, bounded by the same controls.

### 4.2 Inference under uncertainty

Location inference is probabilistic: coverage overlap, timing quantisation, and missed observations create uncertainty that professional reports state (confidence, area estimates). Claims omitting uncertainty overstate the record. Multi-source joins reduce uncertainty but compound privacy risk; both effects are reported.

### 4.3 What SUCI changes here

At presentation, the permanent identity is concealed on SA paths, so radio-edge joins of type (a) (location-to-identity) are blocked as specified; joins of type (b) (trajectory continuity) and records-side joins at V/H/P are unchanged. Every SA location claim specifies whether it concerns passive radio observer, serving-scope records, or home records - three custodies, three governance regimes.

## 5. Architecture Diagram

```mermaid
flowchart LR
    EMIT["Emission<br/>registration/area updates, paging, context"]
    COL["Collection<br/>serving/home records; passive vantage"]
    AGG["Aggregation<br/>series per identity/pseudonym"]
    RET["Retention<br/>(policy-bound)"]
    ACC["Access<br/>operational / security / lawful / illicit"]
    INF["Inference<br/>presence, trajectory, profile"]
    EMIT --> COL --> AGG --> RET --> ACC --> INF
    MIN["Mitigations: minimisation, freshness, governance"] -.-> RET
```

*Figure 1 - Lifecycle with the three mitigations acting on aggregation/retention.*

```mermaid
flowchart TB
    subgraph JOINS["Two location joins"]
        direction TB
        J1["(a) location to identity<br/>blocked at radio edge in SA by SUCI;<br/>possible via custody under governance"]
        J2["(b) location to trajectory<br/>pseudonym + timing; SUCI-independent;<br/>reduced by lifecycle freshness"]
    end
    J1 ~~~ J2
```

*Figure 2 - The join distinction that disciplines every location claim.*

## 6. Cellular Technologies Involved

All generations as emitters: GSM/LTE cleartext conditions (observer gains), SA concealment (identity-join limits), idle-mode area updates and paging (all), records custody (V/H/P). Interworking episodes expand passive opportunity windows (Module 05 Lesson 03).

## 7. Protocols and Interfaces

NAS mobility management (TS 24.008/24.301/24.501), RRC paging/broadcast (TS 36.331/38.331), selection/area concepts (TS 23.122/36.304/38.304), and records interfaces (MAP/S6a/SBI, Module 06). Granularity mapping: area identities in broadcast; cell identity in RRC/config; binding to subscriber only inside custody (Module 02 Lesson 06).

## 8. Authentication and Security Mechanisms

AKA protects the registration exchange; SUCI protects the presented identity; temporary identities replace the permanent value routinely. None of these encrypts location or hides its existence from serving functions - by design, a network must know where to deliver service. Legal frameworks, not protocols, govern the L-class use; technical minimisation governs the V/H/P residue.

## 9. Attack Surface Analysis

Register linkage: LS-1 area-update metadata (A; TS 24.301/24.501); LS-2 paging identity/patterns (A; T04/T16); LS-3 pseudonym continuity (A; T02); LS-4 records aggregation/retention (V/H/P; PSR-4/AL-4); LS-5 translation custody (P/V; AL-3); LS-6 equipment-plane association (A/D/E; PSR-3); LS-7 granularity overstatement in reports (analyst). Each has an owner and an artefact per Module 02 Lesson 06.

## 10. Threat Model

- **Assets:** presence/location privacy per granularity; trajectory unlinkability; account-location data confidentiality.
- **Adversaries:** A (passive observation), B (false cell; bounded by modules 03-08), V/H (custody), L (lawful, oversight), P (intruder).
- **Benign confounders:** coverage variation, device sharing, emergency semantics, roaming presentation, measurement gaps.
- **Assumptions under test:** lifecycle freshness; paging hygiene; retention enforcement; access governance; SEPP/domain protections for custody paths.

## 11. Documented Vulnerabilities and Research

- **Standardised:** area-update/paging procedures and broadcast identities; protection boundaries per message class (Modules 01-06).
- **Demonstrated (measurement):** linkable pseudonymous/paging emissions, paging-identity failures, in studied deployments (Module 15 record). Grade X + I.
- **Documented class:** records/interconnection exposure incidents at TB-4/TB-5.
- **Implementation-dependent:** retention, access, aggregation, per-network configuration.
- **Negative:** no consensus that SA prevents trajectory linkage, or that legal-process access is technically preventable.

## 12. Offensive Security Research Perspective

For any location claim: state granularity, join type (a)/(b), observer class, data source, scope, uncertainty, and which mitigation is credited. Claims failing any element are returned (Module 08 Lesson 05 format). No tracking procedure is taught.

## 13. Defensive Security Analysis

- Emission: paging by temporary identities; essential-only records.
- Freshness: reallocation triggers; unpredictability; RA/TA design choices (operator architecture).
- Custody: retention expiry with technical enforcement; access least privilege with audit; translation-log minimisation; SEPP/domain security.
- Report hygiene: granularity and uncertainty mandatory; analyst surface LS-7 controlled by template.

## 14. Detection and Mitigation

Operator-side signals: paging mix; temporary lifetimes; access anomalies; retention-job health. Passive research: prevention-weighted (no adversary emission). Mitigation order: emission/freshness/custody with per-surface retest; detection is residual and corroborated (Module 10).

## 15. Research Exercise

1. Classify eight fictional metadata events by class/granularity/join type (initial attach, periodic TAU, paging, detach, handover, cell broadcast observation, records retention job, access log entry).
2. Rewrite three claims: (a) "5G hides your location"; (b) "SUCI stops location tracking"; (c) "operators know nothing unless they listen to radio". Convert each into per-class, per-join statements.
3. For LS-4, draft the five audit questions (retention period, enforcement mechanism, aggregation minimisation, access roles, log retention) - artefacts only.
4. Write the one-paragraph uncertainty statement for a synthetic cell-level presence finding with two overlapping coverage areas.

## 16. Example Scenarios

Synthetic operator Fictional-01; synthetic subscriber S-1001.

### Scenario A - Area-level presence from updates

A fictional TAU sequence bounds presence to a region over hours; report states area-level granularity, class A (passive) or V (records) per source, and uncertainty from overlapping areas. **Lesson:** granularity first.

### Scenario B - Pseudonym trajectory survives SUCI

Fictional passive series links a device across a city by stable temporaries and timing during an SA study period; no permanent identity is present. Mitigations filed: reallocation policy, paging hygiene. **Lesson:** join (b) unchanged by concealment.

### Scenario C - Records custody

Fictional retention job disabled, extending mapping lifetime: TB-4 governance finding with technical expiry remediation. **Lesson:** retention is a control, not a policy sentence.

### Scenario D - Claim repair

"IMSI catchers spy your location" -> split: class B presentation finding (per regime) + class A/B metadata observation (per conditions) + class V/H records (governed). Each graded separately.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Aggregation minimisation | Reducing record joins/series depth to purpose |
| Area update | Idle-mode registration of mobility-area change (TAU/RAU/LAU) |
| Granularity | Cell / area / presence precision of a location statement |
| Join (a)/(b) | Location-to-identity vs. location-to-trajectory correlation |
| Metadata | Operational signalling/context data around communications |
| Paging identity | Temporary or permanent value used to reach an idle UE |
| Retention enforcement | Technical expiry implementing policy |

## 18. Technical Interview Questions

1. Define the four granularities with one source each.
2. Which joins does SUCI block at presentation, and which does it not?
3. Why is metadata both functional and privacy-relevant, and what follows for controls?
4. Name the three mitigations and the stage each acts on.
5. What must every location claim state to be gradeable?
6. How do V/H/P custodies differ from A/B observers in evidence and governance?
7. Give the uncertainty language for an overlapping-coverage presence finding.

## 19. Knowledge Assessment

**Short answers:**

1. Which identity form does SA presentation conceal?
2. Which join type persists via pseudonyms?
3. What technical control enforces retention?
4. Which class holds legal-process access?

**Applied:**

5. Classify: (a) paging observed passively; (b) TAU record retained 12 months; (c) SUCI registration; (d) handover history join to equipment ID.
6. Write the two-sentence correct statement for "location is always known in 5G".

**Answer-key outline:** (1) Permanent (SUPI/IMSI). (2) (b) trajectory. (3) Expiry mechanism (technical enforcement). (4) L. (5) (a) A, area/presence; (b) V, records LS-4; (c) A/B bounded; (d) A/D or V, equipment join. (6) Serving network knows presence by necessity; observers and records are class-scoped with governance; SA conceals identity at presentation, not location itself.

## 20. Summary

Location privacy is a per-class, per-join property: the serving network knows presence by function; passive observers may link trajectories without names; custody stores hold governed location series; legal process frames access. SUCI removes the identity-presentation key on SA radio paths but leaves trajectory, metadata, and records keys addressed by lifecycle, minimisation, retention, and oversight. Professional statements name class, join, granularity, scope, and uncertainty. Lesson 03 next examines SUPI/SUCI privacy research and implementation considerations in detail.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
2. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
3. 3GPP TS 36.304, *UE procedures in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/36304.htm
4. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* - https://www.3gpp.org/ftp/Specs/html-info/38304.htm
5. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/23122.htm
6. 3GPP TS 23.003, *Numbering, addressing and identification* - https://www.3gpp.org/ftp/Specs/html-info/23003.htm

**Research context**

7. Cellular-privacy measurement studies (paging, linkage, metadata), interconnection-exposure records, and 5G identity research are reviewed with full, verified citations in Module 15. Privacy-property vocabulary follows the Pfitzmann-Hansen tradition as applied in that literature. No prevalence claim is asserted here.

---
