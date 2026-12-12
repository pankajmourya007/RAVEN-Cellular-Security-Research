# Lesson 04: Infrastructure Techniques — Configuration, Interconnection, Roaming, Management Plane

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Record infrastructure technique classes (T18–T22) in the 13-field structure: transport/peer assurance, SBI/discovery governance, interconnection operation exposure, roaming policy, and management-plane access.
2. Keep these records strictly in the C/D/E lanes (node compromise, signalling/data intruder, insider/platform), never merging them into false-cell claims.
3. Grade evidence per record: standardised protection options, documented incident classes, implementation-dependent realisation.
4. State the artefacts an assessor requests per record (inventory, profile, certificate, peer policy, access model, monitoring).
5. Explain why infrastructure assurance and TB-1 presentation protection are orthogonal and jointly required.

## 2. Introduction

Lessons 01–03 treated what can be learned at or around the radio edge. This lesson records the infrastructure classes that dominate real-world telecom-security incidents: transport and peer trust inside the operator domain, service-based-interface governance, interconnection operation exposure, roaming-policy scope, and management access. Their correct home is Adversaries C/D/E with their own evidence standards. Their inclusion here is deliberate: a curriculum that omits them would teach a false picture of where harm concentrates, while a curriculum that merged them with false cells would teach a false picture of mechanism. Records T18–T22 keep both statements true simultaneously.

## 3. Technical Background

The records instantiate the 13-field structure for infrastructure families. Recurring vocabulary: trust boundary (TB-2 RAN-internal, TB-3 RAN–core, TB-4 core/home, TB-5 inter-operator), artefact (documented evidence of realised protection), lane (C/D/E), and grade (standardised option / documented class / implementation-dependent).

### T18 - Transport and peer-assurance gaps (TB-2/TB-3)

1. **Technique:** traffic observation or manipulation on operator-internal transport where domain protection is absent, misconfigured, or expired.
2. **Weakness mechanism:** protection is deployment-realised configuration (profiles, certificates, segmentation), not intrinsic to the protocols.
3. **Affected generation(s):** all.
4. **Protocol/component:** Abis/Iub/Iu, S1/NG/X2/Xn/F1 and core-internal interfaces (Module 01 Lesson 05 map).
5. **Adversary objective:** session/key-material exposure, signalling manipulation, topology knowledge.
6. **Prerequisites:** transport position or peer misconfiguration inside the operator domain.
7. **Security assumptions involved:** domain-security profiles correctly implemented and monitored.
8. **Potential impact:** attached-UE session exposure, core signalling integrity.
9. **Evidence status:** **implementation-dependent**; protection options **standardised** (TS 33.401/33.501 domain-security context).
10. **Defender indicators:** certificate expiry/anomalies, unexpected peers, profile drift, association anomalies.
11. **Operator detection:** transport security audits, association monitoring, configuration baselines.
12. **Mitigation:** verified profiles/segmentation, peer authentication, certificate lifecycle automation, O&M hardening.
13. **References:** TS 33.401; TS 33.501; TS 36.413; TS 38.413; Module 05 Lesson 05.

### T19 - SBI discovery and authorisation governance gaps (TB-4)

1. **Technique:** over-broad service authorisation, NRF discovery exposure, or certificate lifecycle failures allowing unintended NF interactions.
2. **Weakness mechanism:** service-based architecture trust depends on governance (authorisation scopes, discovery policy, PKI).
3. **Affected generation(s):** 5G SA (and SBI-adjacent interworking).
4. **Protocol/component:** HTTP/2 SBI, NRF, NDS/AF PKI (TS 29.500; TS 33.310).
5. **Adversary objective:** service abuse, data access, topology disclosure.
6. **Prerequisites:** platform/credential position (Adversary E-adjacent or D).
7. **Security assumptions involved:** least-privilege tokens, authorised discovery, current certificates.
8. **Potential impact:** subscriber-data or policy exposure at service level.
9. **Evidence status:** **implementation-dependent**; architecture **standardised** (TS 23.501/33.501).
10. **Defender indicators:** authorisation denials, unusual NF pairs, expired/unauthorised certificates, discovery anomalies.
11. **Operator detection:** SBI audit logs, NRF registration monitoring, certificate inventory.
12. **Mitigation:** scoped authorisation, discovery policy, PKI hygiene, platform hardening (Module 14).
13. **References:** TS 29.500; TS 33.310; TS 33.501; TS 23.501.

### T20 - Interconnection operation exposure (TB-5)

1. **Technique:** unauthorised Diameter/MAP/SIP operations from interconnection peers (location, registration, subscriber-data context classes).
2. **Weakness mechanism:** peer trust plus operation filtering is governance; legacy signalling assumptions persist across generations.
3. **Affected generation(s):** 2G-5G interworking paths.
4. **Protocol/component:** MAP, Diameter, SIP, SBI-SEPP paths.
5. **Adversary objective:** location/subscriber context disclosure at scale.
6. **Prerequisites:** interconnection reachability.
7. **Security assumptions involved:** agreement-scoped operations, filtering, monitoring.
8. **Potential impact:** privacy at population scale; historically documented class.
9. **Evidence status:** **documented incident class** (research and industry advisories); per-estate prevalence requires evidence.
10. **Defender indicators:** operation-rate/peer anomalies, unusual operation classes.
11. **Operator detection:** interconnection monitoring/firewalling analytics.
12. **Mitigation:** filtering, agreements, SEPP policy, audit rights.
13. **References:** TS 29.272; TS 24.229; TS 29.500; Module 06 Lesson 05.

### T21 - Roaming policy and translation custody (TB-4/TB-5)

1. **Technique:** identity/context mappings exposed or retained beyond necessity at roaming or interworking translation points.
2. **Weakness mechanism:** translation functions hold both sides' contexts; retention and access are governance choices.
3. **Affected generation(s):** all roaming.
4. **Protocol/component:** N26-class functions, visited mapping stores, S8/EPS-5GS interworking.
5. **Adversary objective:** cross-regime linkage.
6. **Prerequisites:** access to stores or logs (insider/platform).
7. **Security assumptions involved:** minimisation, retention limits, least privilege, audit.
8. **Potential impact:** retrospective linkage across regimes.
9. **Evidence status:** **implementation-dependent** governance.
10. **Defender indicators:** retention overruns, access anomalies.
11. **Operator detection:** data-access audits (Module 11).
12. **Mitigation:** purpose-limited retention, technical expiry, access control.
13. **References:** TS 23.501; TS 23.502; Module 01 Lesson 07; Module 02 Lesson 06.

### T22 - Management-plane access weakness (TB-2)

1. **Technique:** shared credentials, unsegmented O&M, or missing audit on RAN/core management systems.
2. **Weakness mechanism:** management plane is privileged by nature; controls are operational.
3. **Affected generation(s):** all.
4. **Protocol/component:** O&M platforms of BTS/BSC/NodeB/RNC/eNodeB/gNodeB/CU/DU and core NFs.
5. **Adversary objective:** node control, configuration change, key-path access.
6. **Prerequisites:** management access position.
7. **Security assumptions involved:** least privilege, segmentation, MFA-class controls, audit.
8. **Potential impact:** high (node trust, key delivery).
9. **Evidence status:** **implementation-dependent**; documented configuration-risk class.
10. **Defender indicators:** account anomalies, configuration drift, login anomalies.
11. **Operator detection:** O&M logs, change monitoring, access reviews.
12. **Mitigation:** identity governance, segmentation, logging, review.
13. **References:** TS 33.401/33.501 domain context; Module 05 Lesson 05; Module 14.

## 4. Architecture and Internal Working

Grouping: T18 (transport/peer) and T22 (management) are TB-2/TB-3 platform custody; T19 is TB-4 service governance; T20 is TB-5 interconnection; T21 is TB-4/TB-5 translation custody. None engages the UE; none produces camping, presentation, or AKA artefacts. Their impact is measured in sessions, records, and mappings.

The records' shared structure: protection *options* are standardised; protection *realisation* is audited configuration; evidence is artefact-based; owner is an infrastructure or governance function. That is why they belong in lane C/D/E registers regardless of generation.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph PLAT["Platform custody (TB-2/TB-3)"]
        direction TB
        T18["T18 Transport/peer gaps"]
        T22["T22 Management plane"]
    end
    subgraph DATA["Data/service custody (TB-4)"]
        direction TB
        T19["T19 SBI/discovery governance"]
        T21["T21 Roaming translation custody"]
    end
    subgraph INTER["Interconnection (TB-5)"]
        direction TB
        T20["T20 Interconnection operations"]
    end
    PLAT -.->|"enables"| DATA
    DATA -.->|"exposed via"| INTER
```

*Figure 1 - Infrastructure records by custody layer. Arrows show exposure relationships, not mergeability: each record keeps its own owner and evidence.*

## 6. Cellular Technologies Involved

All generations, concentrated in core/platform/interconnection functions: EPC, 5GC, IMS, signalling networks, O&M estates, and virtualised infrastructure (Module 14 depth). Radio-generation labels are irrelevant to these records except as deployment context.

## 7. Protocols and Interfaces

Module 01 Lesson 05's interface map applies: S1/NG/X2/Xn/F1 and transport (T18); SBI/NRF (T19); Diameter/MAP/SIP/SBI inter-PLMN (T20); N26-class and roaming paths (T21); O&M interfaces (T22). Protocol-level weakness analysis is Module 06; this lesson assigns assurance artefacts.

## 8. Authentication and Security Mechanisms

Peer authentication and authorisation at each interface (TLS/PKI, IPsec profiles, operation filtering, AAA of management users), plus data-governance controls (retention, access, audit) for stores. The subscriber AKA is not involved; no record cites it. Reports must state this absence explicitly to prevent lane borrowing.

## 9. Attack Surface Analysis

Register linkage: T18→RA-1..RA-3; T19→IS-3/IS-4; T20→IS-1; T21→AL-3/AL-4; T22→RA-2. Lanes: C (T18, T22, partly T19), D (T19, T20), E (T19, T21). None maps to ID-1/ID-2/ID-3.

## 10. Threat Model

- **Adversary C:** T18, T22 (node/platform custody) - session-key exposure for attached UEs, configuration control.
- **Adversary D:** T19 (SBI reach), T20 (interconnection reach) - service-level and cross-operator data.
- **Adversary E:** T19, T21 - insider/platform access to stores and mappings.
- **Adversary A/B:** not parties to these records; their appearance in a report alongside them must be as separate findings.
- **Assumptions under test:** interface inventory; realised profiles/certificates; authorisation scopes; retention/expiry; management identity governance; interconnection filtering and agreements.

## 11. Documented Vulnerabilities and Research

Field 9 summaries: T18 implementation-dependent (options standardised); T19 implementation-dependent (architecture standardised); T20 documented incident class (SS7/Diameter/SIP heritage); T21 implementation-dependent governance; T22 documented configuration-risk class. Negative: none of these records yields TB-1 presentation effects, and none is evidence of a false cell.

## 12. Offensive Security Research Perspective

For any infrastructure claim: name the record, the boundary, the artefact requested, and the owner. Claims that borrow TB-1 language ("the UE exposes...") for TB-4/TB-5 findings are returned. No access, configuration, or manipulation procedure is taught.

## 13. Defensive Security Analysis

Priority: inventory and segmentation (T18/T22) → certificate/authorisation hygiene (T19) → interconnection filtering and agreements (T20) → translation retention governance (T21) → monitoring per record. Each with a retest artefact. Infrastructure assurance is reported independently of TB-1 presentation status; neither credits the other.

## 14. Detection and Mitigation

Per record fields 10-11: association/certificate anomalies (T18), authorisation/discovery anomalies (T19), peer-operation anomalies (T20), retention/access anomalies (T21), account/change anomalies (T22). Cross-cutting: TB-4/TB-5 findings are audit-driven; radio-side detection does not apply.

## 15. Research Exercise

1. Build a table: T18-T22 | boundary | lane | evidence grade | artefact | owner | retest.
2. Rewrite three claims: (a) "IMSI catchers steal data from the core"; (b) "S1 is unencrypted, therefore IMSI exposure"; (c) "SS7 abuse proves false towers in our network". Assign correct records/lanes.
3. Draft the five-question assurance interview for fictional Operator Fictional-01 covering T18, T19, T20, T21, T22 (one question each, artefact-based).
4. Explain in one paragraph why a strong TB-1 posture (SA/SUCI) and strong TB-4 posture (SBI governance) are independent, citing one row each from Module 05 Lesson 06 Table 1.

## 16. Example Scenarios

Synthetic operator Fictional-01.

### Scenario A

An expired certificate on a redundant N2 transport link (fictional): T18, C-lane, transport owner. **Lesson:** artefact-level finding.

### Scenario B

An NRF authorisation scope broader than intended (fictional): T19, E-adjacent platform owner. **Lesson:** governance, not radio.

### Scenario C

A peer sends an operation class outside its agreement (fictional): T20, TB-5 governance owner. **Lesson:** filter + agreement review.

### Scenario D

A report merges a T20 finding with a T13 observation into "extended IMSI-catcher capability". Review splits them into separate records with separate evidence. **Lesson:** lane discipline in practice.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Domain security | Operator-internal transport/platform protection profile context |
| Mapping custody | Control and retention of temporary-to-permanent bindings |
| Operation filtering | Restricting allowed signalling operations per peer |
| Peer assurance | Verified identity/protection of an interface counterparty |
| SEPP | Inter-PLMN SBI security proxy |

## 18. Technical Interview Questions

1. Why is T18's grade implementation-dependent while its protection options are standardised?
2. What distinguishes T19 from T20 by boundary and owner?
3. How does T21 concentrate linkage, and what three controls bound it?
4. Why is management-plane weakness (T22) high-impact despite no UE interaction?
5. Which records are C-lane, D-lane, E-lane, and what evidence distinguishes them?
6. What artefact converts "S1 lacks encryption" into a professional finding?
7. Why must infrastructure findings never be summarised as IMSI-catcher capability?

## 19. Knowledge Assessment

**Short answers:**

1. Which record owns interconnection operations?
2. Which record owns translation custody?
3. Which record owns O&M access?
4. Which record owns SBI authorisation?

**Applied:**

5. Grade: (a) "Diameter operation outside agreement from peer" (T20 documented class); (b) "expired SBI certificate" (T19 implementation-dependent); (c) "retained N26 mappings 18 months" (T21 governance).
6. Write the retest artefact for T22 remediation.

**Answer-key outline:** (1) T20. (2) T21. (3) T22. (4) T19. (5) As above; each with lane and owner. (6) Access review report + configuration baseline confirmation + change log sample.

## 20. Summary

Infrastructure techniques T18-T22 cover transport/peer assurance, SBI governance, interconnection operations, roaming translation custody, and management plane. They are C/D/E-lane classes with artefact-driven evidence, standardised protection options but deployment-dependent realisation. Their correct treatment is simultaneous separation (from TB-1 claims) and inclusion (in the professional picture): neither merging nor omission. Lesson 05 now closes Module 08 with the evidence-grading framework that all T-records presuppose.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.401, *SAE Security architecture* - https://www.3gpp.org/ftp/Specs/html-info/33401.htm
2. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
3. 3GPP TS 33.310, *Network Domain Security (NDS); Authentication Framework (AF)* - https://www.3gpp.org/ftp/Specs/html-info/33310.htm
4. 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/29500.htm
5. 3GPP TS 29.272, *MME and SGSN related interfaces based on Diameter protocol* - https://www.3gpp.org/ftp/Specs/html-info/29272.htm
6. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23501.htm

**Research context**

7. Interconnection-abuse research, operator security guidance, and platform-governance literature are reviewed with full, verified citations in Modules 14 and 15. No estate-specific finding is asserted here.

---
