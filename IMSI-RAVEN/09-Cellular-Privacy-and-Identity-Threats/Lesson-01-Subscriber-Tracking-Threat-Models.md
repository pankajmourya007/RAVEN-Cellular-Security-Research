# Lesson 01: Subscriber Tracking Threat Models

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define tracking precisely (re-identification of an entity across observations) and distinguish it from identification, localisation, and profiling.
2. Enumerate the observer-class taxonomy for cellular tracking (passive radio, active false cell, visited-network insider, home-network insider, lawful process, platform/records intruder) with the data reach and legal standing of each.
3. Model tracking capabilities as combinations of observation sources (air-interface emissions, broadcast, module/equipment identities, records, metadata) and linkage keys (permanent identity, temporary identity, physical trajectory, equipment identity, timing correlation).
4. Grade tracking claims by evidence class and by which observer class they attribute.
5. Explain the mitigations available per observer class (concealment, lifecycle, minimisation, retention, legal oversight) and their limits.
6. Evaluate a tracking claim in media or vendor material for observer attribution and evidence.

## 2. Introduction

"Tracking" is the field's most emotionally loaded word and its least precisely used. A subscriber is in some sense "tracked" by the serving network every day (by design, for service), by passive observers in some conditions, and by records custodians under some governance. These are different capabilities with different evidence, different law, and different mitigations. This lesson builds the taxonomy that lets each be stated exactly - the Module 08 grading discipline applied to privacy claims.

## 3. Technical Background

### 3.1 Definitions

- **Identification:** learning which subscription or equipment is present (permanent identity disclosure).
- **Tracking:** re-identifying the same entity across multiple observations (time, place, episodes) without necessarily knowing who it is - often by a persistent pseudonym.
- **Localisation:** inferring position or area from emissions.
- **Profiling:** inferring behaviour attributes from tracking series.

All four are distinct claims. SUCI addresses identification at presentation; tracking-by-pseudonym and localisation can persist without it (Module 02 Lesson 03). Conflating them is the most common error in 5G privacy commentary.

### 3.2 Observer-class taxonomy

| Observer | Access | Legal standing | Typical capability ceiling |
| --- | --- | --- | --- |
| A - Passive radio observer | Over-the-air emissions only | Varies by public/private setting | Broadcast, paging, cleartext presentations, metadata patterns |
| B - Active false cell | Radio presence + false-cell position | Generally unlawful without authority | Pre-AKA yields per regime (Modules 03-08) |
| V - Visited-network insider | Serving-scope records | Legitimate serving role (contractual) | Serving temporaries, area-level presence, metadata (SUPI excluded in SA) |
| H - Home-network insider | Home records | Legitimate home role | Permanent identity, bindings (governed) |
| L - Lawful process | Records via legal authority | Legal framework | Whatever law authorises from V/H records |
| P - Platform/records intruder | Stolen or abused access | Unlawful | Bulk bindings if custody fails |

Every tracking claim names exactly one class. "Governments track phones" without class and evidence is not a gradeable statement; "a passive observer using stable paging identities in studied network X" is.

### 3.3 Observation sources and linkage keys

Sources: permanent-identity presentations (legacy conditions), temporary identities, paging, broadcast context, equipment identifiers, area-update events, timing patterns, and records at V/H/P. Linkage keys: the identity value itself (permanent), pseudonym continuity (temporary), equipment identity, physical trajectory (multi-vantage), and temporal correlation (co-occurrence across datasets).

The strongest tracking is almost always *multi-key* (for example temporary identity + equipment identity + timing), which is why custody failures (Module 02 Lesson 06) and equipment-plane exposure (Lesson 02 of Module 02) compound: each adds a key.

### 3.4 Mitigations by class

- A: concealment (SUCI), lifecycle discipline (fresh temporaries, paging hygiene), metadata minimisation.
- B: presentation closure, path discipline, admission (Modules 01-08).
- V/H: minimisation, retention limits, access governance, SEPP/domain security, legal oversight.
- P: data governance, expiry, least privilege, audit.
- L: legal framework and oversight (Module 11 boundaries; a subject for policy, not technique, here).

No mitigation eliminates all classes: tracking is a multi-actor property. Course claims state per-class posture.

## 4. Architecture and Internal Working

### 4.1 Tracking pipeline (conceptual)

Observation (sensors/records) → feature extraction (identity/pseudonym/equipment/time/place) → linkage (keys and correlation) → entity resolution (same-entity decisions with uncertainty) → inference (presence, trajectory, profile) → use (service, security, misuse, lawful). Each stage has error modes: missed observations, key collisions, resolution errors, inference overreach. Professional claims attach uncertainty to the stage that matters rather than to the final adjective.

### 4.2 Multi-key association and its concentration points

Association strength comes from combining keys. The concentration points where keys legitimately join are records stores (V/H/P), registers (equipment), and translation functions (interworking). Each concentration is both an operational necessity and a privacy risk governed by Module 02 Lesson 06's custody model. The threat model asks: which keys, joined where, retained how long, accessible to whom, under what oversight?

### 4.3 Passive-only tracking without permanent identity

Even with SUCI presenting on SA paths, a passive observer may link a device across episodes by stable temporaries, paging patterns, equipment identifiers where exposed, and timing. This is pseudonymous tracking; its harm (presence/profile inference) does not require a name. Defenders therefore treat lifecycle and metadata controls as privacy controls *equal in importance* to concealment - the Module 02 Lesson 06 property matrix in action.

### 4.4 Attribution in claims

A complete tracking claim: observer class + keys used + data source + scope (network(s), population size, time) + method class + result + uncertainty. Incomplete claims are returned ungraded per Module 08 Lesson 05's format.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph OBS["Observation sources"]
        direction TB
        AIR["Air-interface emissions<br/>(presentations, paging, broadcast)"]
        EQ["Equipment-plane values"]
        REC["Records at V/H/P custody"]
    end
    subgraph KEYS["Linkage keys"]
        direction TB
        K1["Permanent identity"]
        K2["Temporary pseudonym"]
        K3["Equipment identity"]
        K4["Time/place trajectory"]
    end
    OBS --> KEYS
    KEYS --> RES["Entity resolution"]
    RES --> INF["Inference: presence / trajectory / profile"]
    INF --> USE["Use: service / security / misuse / lawful"]
```

*Figure 1 - Tracking pipeline with key sources. Mitigations act at specific edges: concealment (K1 source), lifecycle (K2), equipment placement (K3), minimisation/retention (records and inference).*

```mermaid
flowchart TB
    subgraph CLASS["Observer classes"]
        direction LR
        A["A passive"]
        B["B false cell"]
        V["V visited"]
        H["H home"]
        L2["L lawful"]
        P2["P intruder"]
    end
    MIT["Mitigation ownership per class:<br/>A/B: presentation+lifecycle+path<br/>V/H: minimisation+retention+governance<br/>L: legal oversight<br/>P: custody+audit"]
    CLASS --> MIT
```

*Figure 2 - Per-class mitigation ownership. No single control covers all classes.*

## 6. Cellular Technologies Involved

All generations as observation subjects: GSM/LTE cleartext conditions (A/B lanes), SA concealment (A/B limits), temporary-identity systems (A), and records (V/H/P) shaped by every generation's custody. Interworking and fallback expand A's opportunity set (Module 05 Lesson 03).

## 7. Protocols and Interfaces

Observed procedures: NAS identity/paging/registration families (TS 24.008/24.301/24.501), RRC broadcast/paging (TS 36.331/38.331), selection (TS 36.304/38.304/23.122). Records: MAP/S6a/SBI custody paths (Module 06). No message contents are reproduced; this lesson concerns identity and metadata *classes*.

## 8. Authentication and Security Mechanisms

AKA/SUCI walls bound classes A/B (presentation) but not V/H/P (legitimate custody) or L (legal access). This is why "5G fixed tracking" is false as a generalisation: it fixed one class's identification step while custody classes remain governance subjects. Conversely "5G changed nothing" is false: A/B ceilings genuinely tightened. Both corrections follow from the class table.

## 9. Attack Surface Analysis

Privacy surfaces (register linkage): PSR-1 permanent presentation (A/B; ID-1); PSR-2 pseudonym continuity (A; ID-2); PSR-3 equipment-plane association (A/D/E; ID-4); PSR-4 record custody (V/H/P; ID-5); PSR-5 metadata inference (A; T04); PSR-6 translation concentration (P/V; AL-3). Each has an owner and an evidence artefact per Module 02 Lesson 06.

## 10. Threat Model

- **Assets:** person-subscription association, episode unlinkability, presence/location privacy, equipment-subscription association.
- **Adversaries:** A/B (radio; bounded by presentation/lifecycle/path), V/H/P (custody; governed), L (lawful; oversight-framed).
- **Benign confounders:** roaming presentation, device sharing, temporary cells, mobility events; resolution errors per §4.1.
- **Assumptions under test:** SUCI provisioning; lifecycle reallocation/paging; custody retention/access; observer attribution in claims; equipment-plane placement.

## 11. Documented Vulnerabilities and Research

- **Standardised:** presentation ordering and broadcast premise (Modules 01-05).
- **Demonstrated:** passive linkage under lifecycle weakness (LTE/GSM measurement studies); false-cell permanent presentation in lab (LTE) and field classes (GSM); equipment association in legacy flows (Module 15 records).
- **Documented class:** interconnection and records exposure at TB-5/TB-4.
- **Implementation-dependent:** per-deployment lifecycle, provisioning, custody.
- **Negative:** no consensus that SA SUCI provides anonymity from V/H/P/L, or that temporary identities are unlinkable without lifecycle conditions.

## 12. Offensive Security Research Perspective

Analytical use: for any claim, identify (1) observer class, (2) keys, (3) data source, (4) scope, (5) mitigation credited. Claims that skip a step are returned per Module 08 Lesson 05. No tracking method is taught.

## 13. Defensive Security Analysis

- Presentation/lifecycle (A/B): SUCI correctness; reallocation; paging hygiene; admission/path closure.
- Custody (V/H/P): minimisation; retention expiry; access governance; translation custody; equipment-plane placement.
- Legal (L): oversight frameworks (Module 11 boundaries; no operational content).
- Claim hygiene: per-class reporting templates; no blended scores.

## 14. Detection and Mitigation

Operator-side: presentation/identity-request telemetry; paging mix; lifetime distributions; custody-access anomalies. Research-side: none for passive classes (prevention-weighted). Mitigation order follows §3.4 with retest per class.

## 15. Research Exercise

1. Classify ten fictional observations by observer class and key set (e.g., permanent paging heard passively; GUTI continuity across weeks; equipment-identity procedure record join; SUCI-only presentation; malformed IMSI in a synthetic trace).
2. Rewrite three claims to full form (class+keys+source+scope+method+result+uncertainty): (a) "IMSI catchers track protesters"; (b) "5G makes tracking impossible"; (c) "operators sell location data".
3. Property matrix (Module 02 Lesson 06 format) for observer classes A/V/H/L: unlinkability, transparency, intervenability entries.
4. Explain in one paragraph why pseudonymous tracking survives SA SUCI and which three controls reduce it.

## 16. Example Scenarios

Synthetic operator Fictional-01; synthetic subscriber S-1001 (fictional values only).

### Scenario A - Passive pseudonym continuity

A fictional passive study links a device across a week by stable temporary values. Claim form: class A, key K2, source air interface, scope one network/week, method measurement, result linkage, uncertainty resolution limits. Finding: PSR-2 with lifecycle control owner. **Lesson:** tracking claim without any name.

### Scenario B - Visited-network metadata

Fictional visited records show area-level presence for S-1001 without SUPI. Claim: class V, keys K2+K4, source records, scope visited network, governance controls (Module 02 Lesson 06). **Lesson:** visited tracking is a custody property, bounded by minimisation and oversight.

### Scenario C - False-cell permanent presentation (lab)

Class B under LTE conditions, key K1, source Uu, lab scope. Grade X (lab). No field claim. **Lesson:** class- and tier-labelled.

### Scenario D - Claim repair

Draft: "Governments tracked everyone via 5G." Correction: class L needs legal-framework statement and records evidence per jurisdiction; class A/B claims separately graded; no universal claim.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Entity resolution | Deciding two observations belong to one entity, with uncertainty |
| Linkage key | Identity/pseudonym/equipment/trajectory/timing feature used to join observations |
| Multi-key association | Tracking strengthened by combining keys |
| Observer class | A/B/V/H/L/P taxonomy of who observes with what standing |
| Profiling | Behavioural inference from tracking series |
| Pseudonymous tracking | Linkage without learning the person's name |

## 18. Technical Interview Questions

1. Distinguish identification, tracking, localisation, profiling with one cellular example each.
2. Why is the observer-class table necessary before any tracking claim?
3. Which keys survive SUCI, and which controls act on them?
4. What does a multi-key association look like in records, and who governs each key?
5. Which class is a legal-framework subject rather than a technical one, and why is that distinction important?
6. Give the complete claim form and apply it to one scenario.
7. Why do passive and insider classes require different evidence styles?

## 19. Knowledge Assessment

**Short answers:**

1. Which classes are radio-based?
2. Which classes are custody-based?
3. Which key does SUCI remove from presentation?
4. Name two lifecycle controls reducing pseudonym continuity.

**Applied:**

5. Classify: (a) paging observed passively; (b) legal warrant for records; (c) SUCI-only registration; (d) IMEI join in a legacy flow.
6. Rewrite "IMSI catchers track protesters" into two gradeable claims (one A/B-lane, one L-lane).

**Answer-key outline:** (1) A, B. (2) V, H, L, P. (3) K1 permanent presentation (SA). (4) Reallocation on events; paging hygiene. (5) (a) A; (b) L; (c) A/B bounded (presentation concealed); (d) A/D equipment-plane. (6) A/B claim: false cell/passive observation yields conditions X in regime Y, graded; L claim: records access under stated legal authority, jurisdiction-scoped.

## 20. Summary

Tracking claims are graded, attributed statements about a pipeline from observation to inference. The observer-class table (A/B/V/H/L/P) forces each claim to name who, with what access and standing. SUCI tightens the A/B presentation step; pseudonym continuity, metadata, equipment association, and custody governance govern the rest. Mitigations and owners differ per class, and no class's posture substitutes for another's. Lesson 02 now analyses location privacy and metadata leakage in depth - the spatial and temporal keys this pipeline consumes.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (presentation/paging procedures) - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
2. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
3. 3GPP TS 36.304, *UE procedures in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/36304.htm
4. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* - https://www.3gpp.org/ftp/Specs/html-info/38304.htm
5. 3GPP TS 23.003, *Numbering, addressing and identification* (temporary identity structures) - https://www.3gpp.org/ftp/Specs/html-info/23003.htm

**Research context**

6. Cellular-privacy measurement literature (linkage, paging, metadata), interconnection-exposure records, and 5G identity research are reviewed with full, verified citations in Module 15. Privacy-property vocabulary follows the Pfitzmann-Hansen tradition as applied in that literature. No prevalence claim is asserted here.

---
