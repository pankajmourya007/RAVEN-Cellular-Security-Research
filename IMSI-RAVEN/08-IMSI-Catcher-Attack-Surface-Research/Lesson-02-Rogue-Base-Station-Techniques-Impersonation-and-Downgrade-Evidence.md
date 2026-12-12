# Lesson 02: Rogue Base Station Techniques — Impersonation and Downgrade Evidence

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Record rogue-base-station technique classes (T07–T12) in the 13-field structure, separating impersonation-claim techniques from downgrade-composition techniques and from denial effects.
2. Grade each record's evidence honestly: specification behaviour, laboratory demonstration, field measurement, documented incident, or hypothesis.
3. State the P4/SUCI ceilings that bound each technique and the conditions under which claims become over-ceiling.
4. Assign defender indicators and operator detection methods per technique, keeping the B/C/D lanes separate.
5. Use the records to evaluate a vendor or media capability statement field-by-field.

## 2. Introduction

Impersonation and downgrade are where popular accounts diverge most from the documented record. The records below are therefore written to be maximally falsifiable: each names conditions, ceilings, and the evidence artefact that would raise or lower its grade. Nothing here constitutes a method for operating a rogue station.

## 3. Technical Background

The per-technique records below instantiate the course's 13-field structure for the rogue-base-station family; grades follow the Module 03 evidence vocabulary.

### T07 — False-cell camping attraction (broadcast claims)

1. **Technique:** a false cell presents broadcast/system information that UE selection logic evaluates as campable.
2. **Weakness:** discovery precedes authentication; broadcast unauthenticated for selection (all generations).
3. **Affected generations:** all (2G-5G).
4. **Protocol/component:** Um/Uu broadcast; idle selection (TS 36.304/38.304 families).
5. **Adversary objective:** position for subsequent procedures.
6. **Prerequisites:** campable radio environment; broadcasts consistent with Selection rules (details out of scope).
7. **Assumptions:** T-1 broadcast trust; no pre-AKA authentication possible.
8. **Impact:** premise only; privacy impact arises only if combined with T01-class presentation.
9. **Evidence status:** **standardised** premise; laboratory camping demonstrated for all generations including SA.
10. **Defender indicators:** broadcast-plan inconsistency; duplicated identity geography; persistence without site events.
11. **Operator detection:** plan-diff + records correlation workflow (Module 03 Lesson 05; Module 10).
12. **Mitigation:** steering/plan hygiene; detection; nothing at UE layer eliminates it.
13. **Specs/research:** TS 36.304; TS 38.304; Module 03/05 records.

### T08 — Permanent-identity request relay (identity procedures)

1. **Technique:** the false cell handles the pre-AKA identity request/response exchange (the mechanism behind T01's yield).
2. **Weakness:** same ordering condition; no network proof needed at that point.
3. **Affected generations:** GSM/UMTS/LTE/NSA; SA presents SUCI (no permanent yield).
4. **Protocol/component:** NAS mobility-management identity procedures.
5. **Adversary objective:** elicit permanent identity.
6. **Prerequisites:** T07 achieved; bootstrap conditions or request-policy conditions.
7. **Assumptions:** T-2; specific conditions per column.
8. **Impact:** permanent-identity disclosure.
9. **Evidence status:** **experimentally demonstrated** (lab) for GSM/LTE conditions; **standardised** conditions.
10. **Indicators:** identity request/response pre-security in traces; P4 termination clusters.
11. **Detection:** serving identity-request telemetry, corroborated anomalies.
12. **Mitigation:** SUCI (SA), request restraint, context validity, path closure.
13. **Specs/research:** TS 24.301/24.501; Module 15.

### T09 — Ciphering-mode downgrade within a connection (negotiation)

1. **Technique:** negotiate weak/none algorithm classes where policy permits.
2. **Weakness:** allow-list and device null-acceptance variance (D-1 sense).
3. **Affected generations:** GSM historically; later generations where null accepted by policy/device.
4. **Protocol/component:** security-mode procedures.
5. **Adversary objective:** reduce confidentiality/integrity class.
6. **Prerequisites:** weak policy option present at one end.
7. **Assumptions:** modern allow-lists prohibit null (fails where permitted).
8. **Impact:** exposure class dependent on algorithm class.
9. **Evidence status:** **implementation-dependent** policy surface; cryptanalytic weakness classes documented for legacy GSM generations.
10. **Indicators:** algorithm-choice distributions; null-mode incidence.
11. **Detection:** configuration audit; mode telemetry.
12. **Mitigation:** allow-list hygiene; device conformance scope.
13. **Specs/research:** TS 43.020; TS 33.105; Module 04 Lesson 05.

### T10 — Regime downgrade (path composition)

1. **Technique:** UE enters a weaker RAT/domain (LTE/GSM) where its rows apply.
2. **Weakness:** admitted paths, steering configuration, interworking design (K1–K3 composition).
3. **Affected generations:** all where multi-RAT operation is configured.
4. **Protocol/component:** PLMN/RAT selection, interworking, voice continuity.
5. **Adversary objective:** acquire a weaker regime's presentation conditions.
6. **Prerequisites:** K1 admitted × K2 lands × K3 yields.
7. **Assumptions:** per-column rows; SUCI only in SA episodes.
8. **Impact:** exposure per weak column.
9. **Evidence status:** **standardised mechanisms**; exploitability per audited configuration; field reach measured per deployment.
10. **Indicators:** RAT-transition clusters without service cause; per-episode regime labels.
11. **Detection:** transition telemetry + presentation correlation.
12. **Mitigation:** admission/sunset, steering, IMS voice, anchoring.
13. **Specs/research:** TS 23.122; TS 23.272; Module 05 Lesson 03.

### T11 - Interworking Reversion Episode

1. **Technique:** temporary procedures (CSFB voice, EPS↔5GC, NSA anchoring) place the UE in an older core's procedure set.
2. **Weakness:** service-continuity architecture requires the episode.
3. **Affected generations:** LTE/5G estates with legacy interworking.
4. **Protocol/component:** SGs/CSFB, N26, EN-DC control anchoring.
5. **Adversary objective:** exploit the episode's regime.
6. **Prerequisites:** configuration enablement + trigger.
7. **Assumptions:** interworking scoped and documented.
8. **Impact:** per-episode exposure.
9. **Evidence status:** **standardised** architectural mechanism; exposure per population.
10. **Indicators:** fallback episode volumes, per-episode regime records.
11. **Detection:** interworking telemetry.
12. **Mitigation:** IMS voice, SA anchoring, admission policy.
13. **Specs/research:** TS 23.272; TS 23.501; Module 05 Lesson 03.

### T12 - Local denial/forced re-selection effects

1. **Technique:** repeated failed camps/reselections produce availability, battery, and dwell effects.
2. **Weakness:** P4 terminations by design; selection retry behaviour.
3. **Affected generations:** mutual regimes (2G onward; strongest where AKA rejects).
4. **Protocol/component:** NAS/RRC failure handling, selection retries.
5. **Adversary objective:** disrupt or herd (availability).
6. **Prerequisites:** T07 + sustained false presence.
7. **Assumptions:** UE retry policy.
8. **Impact:** service disruption; not identity disclosure.
9. **Evidence status:** **hypothetical-to-documented** availability class; quantified per incident only.
10. **Indicators:** failure clusters without coverage explanation; battery/dwell anomalies.
11. **Detection:** failure-cluster analytics vs. fault baselines.
12. **Mitigation:** coverage resilience; incident response.
13. **Specs/research:** failure-handling NAS clauses; Module 10.

## 4. Architecture and Internal Working

The records group into three functions:

- **Attraction (T07):** universal premise, no identity yield alone.
- **Elicitation/downgrade (T08–T11):** the identity-relevant set; T08 is the direct permanent-presentation mechanism; T09–T11 route or weaken the regime in which T08-like presentation occurs.
- **Availability (T12):** impact without identity disclosure; separate owner.

Ceilings: every identity-relevant record stops at P4 (mutual regimes) or at SUCI (SA) as specified; T09 is bounded by algorithm policy, T10–T11 by admission/interworking configuration. Any claim beyond these ceilings is returned per Module 03 Lesson 06.

## 5. Architecture Diagram

```mermaid
flowchart LR
    T07["T07 Attraction (premise)"]
    T08["T08 Identity request relay"]
    T09["T09 Negotiation downgrade"]
    T10["T10 Regime downgrade"]
    T11["T11 Interworking episode"]
    T12["T12 Availability effects"]
    Y["Permanent-identity yield (legacy columns)"]
    T07 --> T08
    T10 --> T08
    T11 --> T10
    T09 -.->|"weaker protection class"| Y
    T08 -->|"conditions"| Y
    T07 -.-> T12
```

*Figure 1 — Technique dependencies. T08 is the yield mechanism; T10/T11 are reachability mechanisms; T09 is a protection-class modifier; T12 is availability-only.*

## 6. Cellular Technologies Involved

GSM (T08 conditions, T09 historical, T12), UMTS/LTE (T08 conditional, T10–T12), 5G SA (T07 camping only; T08 blocked by SUCI; T10–T11 via interworking paths), NSA (EPS column).

## 7. Protocols and Interfaces

Um/Uu broadcast and NAS opening procedures (T07/T08), security-mode procedures (T09), selection/interworking interfaces (T10/T11), failure handling (T12). Field-by-field specification anchors are in record 13s; Module 06 gives protocol detail.

## 8. Authentication and Security Mechanisms

The AKA/SUCI walls determine each record's ceiling: T08 is walled at P4/SUCI; T10 is walled only by configuration; T09 by policy; T11 by service architecture; T12 unaffected. This distribution is the module's central defensive map.

## 9. Attack Surface Analysis

Register linkage: T07→premise for ID-1; T08→ID-1; T09→ID-1-adjacent (protection class, Module 04 SM register); T10/T11→S-2/DG registers; T12→O-5 availability. Lanes: B for T07/T08/T10/T11; policy for T09; B/availability for T12.

## 10. Threat Model

- **Adversary B:** T07–T11 yields per ceilings. **Adversary A:** benefits from T08/T10 exposures passively. **C/D/E:** not in this family. **Configuration adversary:** T09/T10 standing conjuncts.
- Assumptions under test: admission path set, allow-lists, steering, interworking inventory, request restraint, SUCI provisioning.
- Confounders: coverage, maintenance, optimisation, device mix.

## 11. Documented Vulnerabilities and Research

Field 9 records are the summary: T07 standardised premise; T08 standardised+demonstrated (lab); T09 implementation-dependent (+documented GSM cryptanalysis classes); T10 standardised mechanisms/per-configuration exploitability; T11 standardised architecture; T12 availability class per incident. Negative: no consensus T08 yield on correct SA; no consensus T09/T10 breaking AKA cryptography (they route/weaken, not break).

## 12. Offensive Security Research Perspective

Use the records to grade statements: find the T-number(s), read field 9, check field 7, route to field 12 owner. No procedure is taught.

## 13. Defensive Security Analysis

Priority: close T08 yield (SUCI/request restraint/path) → shrink T10/T11 reach (admission, IMS, anchoring) → T09 policy hygiene → T12 resilience → corroborated detection (T07/T08/T10 indicators).

## 14. Detection and Mitigation

Indicators and limits per fields 10–11; cross-cutting: no single indicator suffices; passive visibility is prevention-weighted; per-episode labels enable measurement.

## 15. Research Exercise

1. Build the T07–T12 table: generation applicability | evidence grade | ceiling | owner | one indicator.
2. Rewrite three claims with T-numbers and grades: (a) "false base stations impersonate LTE and decrypt calls"; (b) "downgrade to 2G is the real catcher"; (c) "SA camping is harmless".
3. For T08, state the two evidence artefacts that would raise a field claim from lab to deployment grade.
4. For T10, write the K-conjunct audit questions with owners (no procedures).

## 16. Example Scenarios

Synthetic operator Fictional-01; synthetic identifiers only.

### Scenario A

A lab-reported LTE identity elicitation maps to T07→T08 with (iv) blocked. Report keeps both halves. **Lesson:** record discipline.

### Scenario B

A fictional steering change shifts idle UEs to GSM; the finding is T10 (K2), owner planning. **Lesson:** T-number with conjunct.

### Scenario C

A CSFB voice episode with legacy rows is T11, not T10; owner voice architecture. **Lesson:** distinguish reachability mechanisms.

### Scenario D

Repeated proximal failures with battery drain but no identity evidence: T12, availability owner; explicitly not an identity finding. **Lesson:** availability ≠ disclosure.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Ceiling check | Testing a claim against AKA/SUCI/configuration bounds |
| Downgrade evidence | K-conjunct-attributed observations for T10/T11 |
| Episode | Bounded weaker-regime period |
| Impersonation claim | A statement that a false element satisfied network beliefs |
| T-number | Technique record identifier |

## 18. Technical Interview Questions

1. Which record is the yield mechanism, and which are reachability mechanisms?
2. Why is T07 alone not a privacy harm?
3. What ceilings bound T08 in LTE vs SA?
4. Which record is availability-only, and why must it be reported separately?
5. What evidence raises T08 from lab to deployment grade?
6. How do T09 and T10 differ by owner and artefact?
7. Which record is unchanged by AKA reforms, and why?

## 19. Knowledge Assessment

**Short answers:**

1. Which T-record is the camping premise?
2. Which T-record covers CSFB episodes?
3. Which T-record is bounded by algorithm allow-lists?
4. Which T-record has no identity impact?

**Applied:**

5. Grade: (a) "SA false-cell camping observed" (T07 premise, standardised); (b) "LTE IMSI elicitation lab" (T08, demonstrated lab); (c) "GSM fallback IMSI capture field" (T10→T08, per deployment evidence).
6. Write the two-artefact evidence request for (c): path inventory entry + presentation record in episode.

**Answer-key outline:** (1) T07. (2) T11. (3) T09. (4) T12. (5) As above with grades; (c) requires K-conjunct and presentation evidence.

## 20. Summary

The rogue-base-station family separates into attraction (T07 premise), elicitation (T08 yield), protection-class and reachability modifiers (T09–T11), and availability effects (T12). Each record carries its ceiling, evidence grade, indicator set, and owner; the distribution shows that identity harm requires T08 conditions, that most modern residual risk is reachability (T10/T11), and that availability (T12) is a separate impact class. Lesson 03 now applies the structure to signalling-level technique records.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* (Release 1999 onward) — https://www.3gpp.org/ftp/Specs/html-info/23122.htm
2. 3GPP TS 36.304, *UE procedures in idle mode* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
3. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
4. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
5. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
6. 3GPP TS 23.272, *CS fallback in EPS; Stage 2* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/23272.htm
7. 3GPP TS 43.020, *Security related network functions* (GSM algorithm lineage) — https://www.3gpp.org/ftp/Specs/html-info/43020.htm

**Research context**

8. LTE false-base-station studies, downgrade-composition research, and GSM cryptanalysis classes are reviewed with full, verified citations in Module 15 (Lessons 02–03) and Module 04. No prevalence claim is asserted here.

---
