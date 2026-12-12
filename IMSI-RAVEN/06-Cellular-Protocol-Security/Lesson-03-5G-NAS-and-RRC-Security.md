# Lesson 03: 5G NAS and RRC Security

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe the 5G SA control-plane blocks: NAS (5GMM/5GSM) between UE and AMF, RRC between UE and gNodeB (CU-CP), SDAP/PDCP/RLC/MAC/PHY beneath, plus NGAP relay to the AMF.
2. State the 5G security-context structure at property level: KSEAF-derived serving keys, AMF-held NAS keys, gNodeB-held AS keys, and the service-based home interactions (AUSF/UDM).
3. Explain the registration procedure's security ordering: SUCI presentation → home-anchored AKA → NAS security mode → AS security mode → 5G-GUTI, and where it differs from LTE's structure.
4. Analyse what RRC_INACTIVE adds to the state/context model at protocol level.
5. Identify 5G NAS/RRC protocol-level weakness classes (SUCI handling, N2/N1 transport, counter/failure paths, implementation defects) with implementation-dependent grading.
6. Explain why "5G protocol security" and "5G identity privacy" are related but separately graded claims.

## 2. Introduction

The 5G NAS/RRC design generalises the LTE split: NAS now terminates at the AMF, AS at the gNodeB (with the CU/DU split placing RRC in the CU-CP), while the home network keeps authentication authority through AUSF/UDM. The identity redesign (SUCI) sits precisely at the NAS registration boundary this lesson examines. As in Lesson 02, the treatment is structural.

## 3. Technical Background

### 3.1 Control-plane blocks (5G SA)

- **NAS:** 5G Mobility Management (5GMM) and 5G Session Management (5GSM), UE↔AMF, specified in 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (verified index). Carries registration, authentication, security mode, identity handling, service request, and PDU session procedures.
- **RRC:** UE↔gNodeB-CU-CP, specified in TS 38.331 (verified index): connection control, system information, paging, measurement, handover, AS security mode, and the inactive-state procedures.
- **Beneath:** SDAP (QoS flow mapping in user plane), PDCP (cipher/integrity), RLC, MAC, PHY.
- **Toward core:** NGAP over SCTP on N2 (TS 38.413) relays NAS and carries context/security messages.

### 3.2 Security contexts (property level)

- Home authentication (AUSF/UDM, TS 33.501) produces home confirmation and anchor key material.
- Serving derivation yields AMF-held NAS keys (5GMM integrity/ciphering; NAS COUNT counters) and gNodeB-held AS keys (RRC integrity/ciphering; user-plane configuration).
- SEPP mediates inter-PLMN SBI in roaming architectures; SUCI resolution occurs only in the home UDM.

### 3.3 Registration ordering

1. RRC setup (unprotected).
2. NAS registration request: SUCI (no accepted 5G-GUTI) or 5G-GUTI.
3. AUSF/UDM interaction (home) with USIM verification and home confirmation.
4. NAS security mode (AMF context active).
5. AS security mode (gNodeB context active, after N2 key delivery).
6. Registration accept with fresh 5G-GUTI; later procedures under temporary identity.

Structural delta vs. LTE (Lesson 02): step 2 presents a *concealed* permanent identity in SA, and step 3 is *home-confirmed*. The split itself is inherited.

### 3.4 RRC_INACTIVE

NR adds RRC_INACTIVE beside IDLE/CONNECTED (TS 38.304 procedures; TS 38.331 messages): the UE retains a suspended context (AS context held at the last serving gNodeB, UE and RAN-side state) and performs RAN-level resume procedures within a configured RAN notification area without a full NAS registration. Security reading: context custody extends in time and across resume attempts (freshness/replay handling per AS key derivations); it changes the *frequency* of NAS-level bootstrap without changing presentation logic when a full registration does occur.

## 4. Architecture and Internal Working

### 4.1 Peer/custody map (5G SA)

UE↔AMF (NAS). UE↔gNodeB-CU (RRC). AMF→gNodeB (N2 key delivery, TB-3). AMF↔AUSF↔UDM (SBI, TB-4; SEPP crossing in roaming). USIM↔UDM authentication (end-to-end via relays). CU↔DU (F1, TB-2). This is Module 04 Lesson 04's hierarchy shown at protocol level.

### 4.2 Protected vs. unprotected classes

Pre-security-mode NAS messages (registration request with identity, identity responses, authentication exchanges) are unprotected at the NAS layer apart from transport; post-activation messages carry integrity and optional ciphering with specification-defined exceptions. RRC messages are AS-protected post AS security mode; broadcast and paging are outside. Same classification discipline as Lesson 02 (LN-4).

### 4.3 Failure semantics

NAS rejects, authentication failures (including confirmation mismatches observable home-side), and AS integrity failures produce the retry/release paths of Lesson 05 (Module 04). Inactive-state resume failures add a state-specific retry class.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph UESIDE["UE protocol blocks"]
        NAS5["NAS: 5GMM / 5GSM<br/>UE↔AMF"]
        RRC5["RRC<br/>UE↔gNB-CU-CP"]
        PDCP5["PDCP/SDAP"]
        LOWER["RLC/MAC/PHY"]
        NAS5 --> RRC5 --> PDCP5 --> LOWER
    end
    subgraph NET5["Network"]
        GNB["gNodeB (CU/DU)<br/>AS keys"]
        AMFW["AMF<br/>NAS keys/counters"]
        AUSF["AUSF"]
        UDM["UDM<br/>SUCI resolution"]
        GNB -->|"N2 NGAP + key delivery"| AMFW
        AMFW -->|"Nausf"| AUSF
        AUSF -->|"Nudm"| UDM
    end
    LOWER -->|"Uu"| GNB
```

*Figure 1 — 5G SA protocol blocks and peers (no messages shown).*

```mermaid
sequenceDiagram
    participant UE
    participant GNB as gNodeB
    participant AMF
    participant HOME as AUSF/UDM
    UE->>GNB: RRC setup (unprotected)
    UE->>AMF: NAS registration request (SUCI or 5G-GUTI)
    AMF->>HOME: Authentication interaction (SUCI resolved home-only)
    HOME-->>AMF: Confirmation + key material
    AMF->>UE: AKA challenge (USIM verifies)
    UE-->>AMF: Response
    AMF->>UE: NAS security mode
    AMF->>GNB: N2 key delivery
    GNB->>UE: AS security mode
    AMF->>UE: Registration accept + 5G-GUTI
    Note over UE,AMF: Identity step concealed in SA; wall at AKA home-confirmed
```

*Figure 2 — Registration ordering at protocol level.*

## 6. Cellular Technologies Involved

5G SA (TS 23.501/23.502, TS 33.501, TS 24.501, TS 38.331, TS 38.413), NSA (EPS column), interworking (N26), USIM (Module 02), SUCI schemes (Module 14).

## 7. Protocols and Interfaces

Verified anchors: TS 24.501, TS 38.331, TS 38.413, TS 33.501, TS 23.501, TS 38.304 (inactive/idle procedures). Boundary map: Module 01 Lesson 05.

## 8. Authentication and Security Mechanisms

| Layer | Mechanism | Peer | Property |
| --- | --- | --- | --- |
| NAS | 5GMM integrity/ciphering after security mode | AMF | Counters, protected signalling |
| AS/RRC | Integrity/ciphering after AS security mode | gNodeB-CU | Inactive-state context handling |
| AKA | USIM verification + home confirmation | AUSF/UDM via AMF | Network proof + home authority |
| Identity | SUCI presentation at registration | Home UDM resolution | Concealment (provisioning-conditional) |
| Broadcast | None | n/a | Selection premise |

## 9. Attack Surface Analysis

1. **N5-1 SUCI presentation/handling:** provisioning, scheme policy, computation correctness (ID-3 register).
2. **N5-2 Pre-security NAS classes:** registration identity step; conditions per spec; legacy columns via interworking.
3. **N5-3 N2/N1 transport assurance:** TB-3 custody; key delivery.
4. **N5-4 Counter/failure paths:** retry/reject semantics (Lesson 05 of Module 04).
5. **N5-5 INACTIVE-state context custody:** resume handling, freshness.
6. **N5-6 Device/implementation variance:** stack conformance classes.
7. **N5-7 Interworking reversion:** EPS/legacy episodes.

## 10. Threat Model

- **B (false gNodeB):** SUCI-concealed presentation (SA), home-confirmed AKA wall, residual O-2/O-3/O-5 grading. No cleartext permanent identity as specified.
- **A (passive):** SUCI forms + metadata; lifecycle-bounded.
- **C:** N2/N1 transport and key-delivery custody; INACTIVE context custody.
- **D/E:** SBI/UDM/AUSF stores; SEPP policy in roaming.
- **F/T-7:** device stack variants.
- **Assumptions under test:** provisioning correctness, path set, transport profiles, SBI authorisation, device classes, inactive-state policy.

## 11. Documented Vulnerabilities and Research

- **Standardised:** NAS/AS split; SUCI; home confirmation; inactive-state model (TS families).
- **Demonstrated:** SA presentation yields no cleartext SUPI in published analyses of correct deployments; linkage/metadata residuals measured; implementation pitfalls (null scheme, provisioning) studied.
- **Implementation-dependent:** stack defects, counter handling, device variance, SBI misconfiguration.
- **Negative:** no consensus unanchored AKA bypass or cleartext SUPI elicitation against correctly provisioned SA.

## 12. Offensive Security Research Perspective

Analytical questions: which message class/protection state; which anchoring; which provisioning artefact; which device class; which path? Claims must answer all five.

## 13. Defensive Security Analysis

SUCI provisioning QA + scheme policy; N2/N1 domain protection; SBI authorisation/NRF governance; failure-path policy; inactive-context hygiene; device conformance scope; path closure (NSA/legacy).

## 14. Detection and Mitigation

- Signals: SUCI resolution failures by batch; scheme/null presentation rates; AKA confirmation mismatches; transport association anomalies; resume-failure clusters.
- Limits: conformant SA false-cell episodes are quiet; linkage isn't an authentication anomaly.
- Order: path closure → provisioning → custody/SBI → device → corroborated detection.

## 15. Research Exercise

1. Build the protection-state table for 5G NAS message classes (pre-security / protected / exception) from TS 24.501 structure.
2. Map N5-1…N5-7 to owners and evidence artefacts.
3. Rewrite three claims: "5G NAS security blocks IMSI catchers"; "SUCI makes RRC unnecessary to analyse"; "INACTIVE state is a privacy improvement by design" (grade each).
4. Compare LTE vs 5G NAS/RRC peer maps (one table: contexts, peers, key roles, identity form at registration, home control).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic SUPI `000000000000000`, illustrative only).

### Scenario A

SA registration trace shows SUCI presentation and confirmation before NAS security mode (synthetic). Report maps rows: presentation concealed; wall home-confirmed.

### Scenario B

SBI certificate misconfiguration in a fictional lab-to-prod path: TB-4 platform finding, no TB-1 implication.

### Scenario C

INACTIVE resume anomaly cluster after a gNodeB software update (fictional): per-vendor implementation finding, scoped.

### Scenario D

NSA district claimed as "SUCI-protected 5G": corrected by anchoring; EPS rows apply.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| 5GMM / 5GSM | 5G NAS mobility / session management sublayers |
| CU-CP / CU-UP / DU | gNodeB split roles (RRC in CU-CP) |
| NAS COUNT (5G) | Per-direction counter state for replay protection |
| RRC_INACTIVE | NR state with suspended context and RAN-level resume |
| SDAP | Service Data Adaptation Protocol (QoS flow mapping, user plane) |
| SUCI presentation | Concealed registration identity exchange |

## 18. Technical Interview Questions

1. Draw the 5G SA UE-side control plane and mark security functions with peers.
2. What did 5G change at the registration identity step, and what did it not change at P4 directionality?
3. Where do SUCI resolution and AKA confirmation each occur, and why does placement matter?
4. What does RRC_INACTIVE change about bootstrap frequency and context custody?
5. Which custody arrow feeds AS keys, and which adversary lane owns its exposure?
6. How do you scope a claim about UE NAS/RRC conformance?
7. Why are "protocol security" and "identity privacy" separately graded?

## 19. Knowledge Assessment

**Short answers:**

1. Which TS specifies 5G NAS Stage 3?
2. Which function terminates RRC in the split gNodeB?
3. Which entity resolves SUCI?
4. Which messages are NAS-unprotected by definition?

**Applied:**

5. Classify: (a) SUCI registration before security mode; (b) N2 key delivery over unprotected transport; (c) inactive resume after update regression; (d) paging with temporary identity.
6. Write the 100-word correct statement for "5G signalling is protected", with its two exceptions.

**Answer-key outline:** (1) TS 24.501. (2) gNB-CU-CP. (3) Home UDM. (4) Pre-security-mode registration/identity/authentication classes. (5) (a) concealed presentation (standardised); (b) TB-3 custody finding; (c) implementation-dependent vendor scope; (d) unprotected premise. (6) Statement names NAS/AS contexts and the pre-security + broadcast exceptions.

## 20. Summary

5G NAS/RRC security refines LTE's split under AMF/gNodeB-CU peers and adds SUCI presentation at registration with home-confirmed AKA. The protocol-level result is the strongest identity posture in the lineage (concealed presentation, home authority, protected signalling after activation), while pre-security classes, broadcast, custody arrows, inactive-state handling, and device variance remain the graded surfaces. Lesson 04 now turns to the core transport protocols beneath these messages.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
2. 3GPP TS 38.331, *NR; Radio Resource Control (RRC); Protocol specification* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38331.htm
3. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38413.htm
4. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
5. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
6. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38304.htm

**Research context**

7. SUCI implementation studies, 5G AKA analyses, SBI/SEPP deployment research, and device-conformance literature are reviewed with full, verified citations in Modules 14 and 15. No prevalence claim is asserted here.

---
