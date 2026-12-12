# Lesson 03: Signalling Techniques — NAS/RRC and Registration Procedure Weaknesses

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Record signalling-level technique classes (T13–T17) in the course's 13-field structure across NAS and RRC procedure families.
2. Distinguish procedure-structure weaknesses (pre-security message classes, failure-path policy, counter/retry behaviour, paging identity, unprotected broadcast) from cryptographic weaknesses (none assumed absent evidence).
3. Grade each record's evidence: specified structure, laboratory demonstration, field measurement, implementation-dependence.
4. State the P4/SUCI ceilings per record and the lane (B false cell, A passive, policy, F device) that owns it.
5. Convert each record into the audit questions and telemetry artefacts a defender or assessor would use.

## 2. Introduction

Signalling techniques are the procedural substrate of everything demonstrated earlier: the attach/registration exchange, security-mode activation, failure handling, paging, and broadcast. This lesson records them individually so that claims can be graded per procedure rather than per generation. As with Lessons 01–02, the records stay at specification-analysis level: what the procedure structure permits, under which conditions, and what evidence exists for each statement.

## 3. Technical Background

The records below instantiate the 13-field structure for NAS/RRC procedure families. The recurring vocabulary: protection state (pre/post security activation), context (NAS at MME/AMF, AS at RAN), condition (bootstrap, policy, failure), ceiling (mutual AKA; SUCI in SA), lane (B/A/policy/F), and evidence grade (standardised / demonstrated-lab / measured-field / implementation-dependent / hypothesis).

### T13 - Pre-security NAS message classes (identity and opening procedures)

1. **Technique:** presentation/handling of identities in NAS messages sent before security activation (registration/attach request, identity request/response, authentication exchange).
2. **Weakness mechanism:** procedure ordering is specification-structural: identity branch precedes NAS security mode (Module 04 Lessons 02–04). Cleartext presentation is permitted in specified 2G/3G/4G initial-access circumstances.
3. **Affected generation(s):** GSM/UMTS/LTE/NSA conditions; SA presents SUCI.
4. **Protocol/component:** NAS mobility management (TS 24.008/24.301/24.501 families); serving-node identity policy (MME/AMF).
5. **Adversary objective:** obtain permanent identity via false-cell position (or passively in legacy regimes).
6. **Prerequisites (abstract):** campable environment; bootstrap state or request-policy conditions; admitted column.
7. **Security assumptions involved:** T-1 broadcast trust; T-2 bootstrap presentation; P4 wall afterwards.
8. **Potential impact:** permanent-identity disclosure; targeting/linkage.
9. **Evidence status:** **standardised** structure; **demonstrated (lab)** for LTE false cells; GSM extensively demonstrated. Field prevalence implementation-dependent.
10. **Defender indicators:** pre-security identity request/response in traces; P4 termination clusters; permanent-presentation rate anomalies at serving nodes.
11. **Operator detection:** identity-request telemetry; plan-diff corroboration (Module 10 workflow).
12. **Mitigation:** SUCI (SA), request restraint, valid-context reuse, admission/path closure.
13. **References:** TS 24.301; TS 24.501; TS 33.401; TS 33.501; Module 15 Lesson 03.

### T14 - Failure-path policy (reject/retry/resync/re-identify)

1. **Technique:** the response set chosen after authentication failures influences exposure: re-identification returns the UE to the identity branch; refusal protects privacy at availability cost.
2. **Weakness mechanism:** permitted response ranges are policy-mediated (Module 04 Lesson 05).
3. **Affected generation(s):** all.
4. **Protocol/component:** NAS failure handling; MME/AMF configuration.
5. **Adversary objective:** benefit when policy re-identifies; observe resync/retry signalling.
6. **Prerequisites:** the policy option is configured; attacker can induce failures (threat model) or benefit passively.
7. **Security assumptions involved:** minimal re-identification triggers; protected identity request.
8. **Potential impact:** enlarged presentation frequency; resync privacy leakage classes.
9. **Evidence status:** **standardised** option space; **implementation-dependent** policy; resync analyses published.
10. **Defender indicators:** re-identification event rates; resync-rate anomalies; vector-exhaustion patterns.
11. **Operator detection:** failure-path telemetry with fault-baseline discrimination.
12. **Mitigation:** bounded retries before re-identification; protected request; documented risk acceptance.
13. **References:** TS 24.301; TS 24.501; TS 33.102 lineage; Module 04 Lesson 05.

### T15 - Counter and retry handling defects (UE/implementation)

1. **Technique:** defects in UE handling of NAS/AS counters, rejects, or retry limits (ignoring a failure class, looping) enable abnormal persistence or unexpected re-exchanges.
2. **Weakness mechanism:** implementation variance against specified state machines.
3. **Affected generation(s):** per device class.
4. **Protocol/component:** UE NAS/RRC stacks (TS 24.301/24.501/36.331/38.331 families).
5. **Adversary objective:** prolong interaction, force fallback, or exploit denial effects.
6. **Prerequisites:** a specific device-class defect exists.
7. **Security assumptions involved:** conformance of UE state machines.
8. **Potential impact:** availability; increased exposure windows in weak columns.
9. **Evidence status:** **implementation-dependent**; per-vendor evidence required (no product asserted here).
10. **Defender indicators:** anomalous retry patterns per device class in aggregate telemetry.
11. **Operator detection:** failure/retry distributions by device class (privacy-preserving).
12. **Mitigation:** conformance procurement; baseband update discipline.
13. **References:** TS 24.301; TS 24.501; Module 03/10.

### T16 - Paging identity weaknesses (permanent/stable paging)

1. **Technique:** permanent-identity paging or stable temporary paging exposes identity/presence passively (cross-reference T03/T04).
2. **Weakness mechanism:** paging-identity policy and lifecycle.
3. **Affected generation(s):** all.
4. **Protocol/component:** paging procedures under core policy.
5. **Adversary objective:** passive identification/linkage.
6. **Prerequisites:** passive reception only.
7. **Security assumptions involved:** paging uses fresh temporary identities.
8. **Potential impact:** disclosure/linkage for the affected population.
9. **Evidence status:** **documented class** in privacy research; prevalence deployment-dependent.
10. **Defender indicators (operator side):** paging-identity type mix.
11. **Operator detection:** paging record audits.
12. **Mitigation:** prohibit permanent paging; reallocation discipline.
13. **References:** Module 02 Lesson 03; Module 09/15.

### T17 - Broadcast/system-information exposure (unprotected selection data)

1. **Technique:** passive reading of broadcast/system information for presence/context inference and selection modelling.
2. **Weakness mechanism:** broadcast must be obeyable pre-authentication; no authenticity is available at selection.
3. **Affected generation(s):** all.
4. **Protocol/component:** BCCH/BCH/MIB/SIB families.
5. **Adversary objective:** infer presence/plan structure; model selection.
6. **Prerequisites:** passive reception.
7. **Security assumptions involved:** T-1 (by design).
8. **Potential impact:** metadata/presence inference; no permanent identity.
9. **Evidence status:** **standardised** premise; measurement studies of inference exist.
10. **Defender indicators:** n/a adversary-side; operator tracks plan accuracy for detecting false claims.
11. **Operator detection:** plan-diff and corroboration for false-cell claims.
12. **Mitigation:** minimise information where possible; rely on identity concealment, not broadcast secrecy; detection discipline.
13. **References:** TS 36.304; TS 38.304; Module 05 Lesson 04.

## 4. Architecture and Internal Working

Grouping the records: T13 is the presentation mechanism; T14 is policy that modulates its frequency; T15 is device-realisation variance; T16/T17 are passive/metadata classes around the procedure. The P4 wall bounds T13–T15 active outcomes; T16–T17 involve no AKA. Ownership splits cleanly: serving core (T13/T14/T16), procurement (T15), planning/detection (T17).

## 5. Architecture Diagram

```mermaid
flowchart LR
    REG["Registration/attach opening"]
    PRE["Pre-security classes (T13)"]
    FAIL["Failure path (T14)"]
    DEV["UE handling (T15)"]
    PAGE["Paging identity (T16)"]
    BCAST["Broadcast exposure (T17)"]
    YIELD["Permanent/linkable identity yield"]
    REG --> PRE --> YIELD
    FAIL -->|"re-identify option"| PRE
    DEV -.->|"retry variance"| REG
    PAGE --> YIELD
    BCAST -.->|"selection/metadata"| REG
```

*Figure 1 - Signalling records and their relation to yield.*

## 6. Cellular Technologies Involved

All generations; NAS families per record; RRC families for T15; paging and broadcast across 2G–5G; SA presentation form only in T13's SUCI column.

## 7. Protocols and Interfaces

UE-to-core NAS (TB-1 relayed via TB-3), RRC on Uu, paging/broadcast channels, serving-node policy interfaces. No messages or fields are reproduced; Module 06 provides property-level protocol analysis.

## 8. Authentication and Security Mechanisms

T13/T14 sit around AKA (pre- and post-failure). T15 is UE-side realisation of integrity/reject handling. T16/T17 are outside AKA. The AKA walls (P4, SUCI) are the reference; none of these records defeats them, and none is claimed to.

## 9. Attack Surface Analysis

Register linkage: T13→ID-1; T14→ID-1/FV-1; T15→SM-6/LN-5 device; T16→ID-2; T17→BC-1/BC-2. Lanes: B for T13/T14 active, A for T16/T17, F for T15, policy for T14.

## 10. Threat Model

- **Adversary B:** T13 yield under conditions; T14 frequency modulation.
- **Adversary A:** T16/T17 passive yields.
- **Adversary F/T-7:** T15 device classes.
- **Policy owner:** T14/T16 configuration.
- **Assumptions under test:** request restraint, paging hygiene, lifecycle discipline, conformance scope, plan currency.

## 11. Documented Vulnerabilities and Research

Field 9 of each record is the graded summary: T13 standardised+demonstrated (lab); T14 standardised options/implementation-dependent policy; T15 implementation-dependent; T16 documented class; T17 standardised premise with measurement studies. Negative: no consensus that NAS/RRC procedure manipulation alone bypasses mutual AKA.

## 12. Offensive Security Research Perspective

Read any claim, locate its T-number, check field 9 grade and field 7 conditions, then route to the field 12 owner. No procedure is taught.

## 13. Defensive Security Analysis

Priority: T13 closure (SUCI/request restraint/path) → T14 policy hardening → T16 paging hygiene → T15 device conformance → T17 corroborated detection and plan integrity.

## 14. Detection and Mitigation

Per record fields 10–11; cross-cutting: pre-security events are structurally invisible to cryptographic telemetry, so serving-node procedural telemetry and plan corroboration carry detection weight; passive classes are prevention-weighted.

## 15. Research Exercise

1. Complete a table: T13–T17 | protocol family | lane | evidence grade | ceiling | owner | one telemetry artefact.
2. Rewrite three claims with T-numbers: (a) "extended IMSI attach attack breaks NAS security"; (b) "paging leaks everything on 5G"; (c) "counter bugs are an IMSI-catcher capability".
3. For T14, write the four policy response classes with privacy–availability ordering.
4. For T15, state two conformance-evidence artefacts an assessor would request (no procedures).

## 16. Example Scenarios

Synthetic operator Fictional-01; synthetic identifiers only.

### Scenario A

A fictional trace shows an identity request before NAS security mode. Record T13; owner serving policy; no decryption claim. **Lesson:** map to record, not narrative.

### Scenario B

A fictional MME re-identifies on the first failure. Record T14; recommend bounded retries. **Lesson:** policy, not attack.

### Scenario C

A fictional modem loops on a reject class. Record T15 device-class; procurement owner. **Lesson:** F-lane, per-class.

### Scenario D

A fictional report says "paging proved a tracking attack". Correction: T16 class documented; deployment prevalence requires evidence; passive lane. **Lesson:** grade before asserting.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Failure-path policy | Configured response set after authentication failures |
| Paging identity type | Temporary vs. permanent identity used to page |
| Protection state | Pre/post security activation for a message |
| Re-identification | Serving request for permanent identity after failure |

## 18. Technical Interview Questions

1. Which records are active (B-lane) and which passive (A-lane)?
2. Why is T13 structurally pre-security in every generation?
3. What makes T14 a policy finding rather than an attack finding?
4. How does T15 stay per-device (F-lane)?
5. Which record directly undermines temporary-identity privacy, and how is it detected operator-side?
6. What can broadcast inference (T17) never establish?
7. Which single control closes T13's permanent-identity yield on SA paths?

## 19. Knowledge Assessment

**Short answers:**

1. Which record is the presentation mechanism?
2. Which record is UE-side?
3. Which records are passive?
4. Which record is failure-policy?

**Applied:**

5. Grade: (a) "identity response pre-security in a synthetic LTE trace"; (b) "stable GUTI enabled linkage in one measured network"; (c) "SUCI-only SA presentation but null scheme present".
6. For T16, write the operator audit question and its artefact.

**Answer-key outline:** (1) T13. (2) T15. (3) T16/T17. (4) T14. (5) (a) standardised structure / lab-demonstrated class; (b) measured-field, implementation-dependent; (c) policy/provisioning finding. (6) Audit question: "Is paging restricted to temporary identities, and is every exception justified?" Artefact: paging record audit for a stated period.

## 20. Summary

Signalling techniques (T13–T17) are recorded per procedure: pre-security presentation, failure-path policy, device counter handling, paging identity, broadcast exposure. Their evidence grades span standardised structure to implementation-dependent classes, their lanes span B/A/F/policy, and none defeats the AKA/SUCI walls. The record structure forces each claim to name its conditions and owner. Lesson 04 now applies it to infrastructure techniques (configuration, interconnection, roaming, management plane) in the C/D/E lanes.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
2. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
3. 3GPP TS 36.331, *E-UTRA; RRC; Protocol specification* - https://www.3gpp.org/ftp/Specs/html-info/36331.htm
4. 3GPP TS 38.331, *NR; RRC; Protocol specification* - https://www.3gpp.org/ftp/Specs/html-info/38331.htm
5. 3GPP TS 33.401, *SAE Security architecture* - https://www.3gpp.org/ftp/Specs/html-info/33401.htm
6. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm

**Research context**

7. NAS/RRC procedure-security analyses, paging/linkage measurements, and device-conformance findings are reviewed with full, verified citations in Module 15 and Module 09. No product-specific defect is asserted in this lesson.

---
