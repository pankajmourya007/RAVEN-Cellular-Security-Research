# Lesson 03: LTE EPS-AKA and Security Contexts (NAS/RRC)

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe EPS-AKA conceptually as the UMTS-AKA foundation with LTE-specific vector handling and separate NAS/AS security contexts.
2. Explain the two-context model: NAS security between UE and MME, Access Stratum (AS/RRC) security between UE and eNodeB, and how key material flows between them at role level.
3. State which procedures activate which context (initial NAS security mode, AS security after attach), and what protection each context provides (integrity, ciphering, replay window).
4. Analyse the initial-attach identity branch against context existence: why valid EPS context avoids permanent presentation, and why its absence reaches the specified IMSI-involvement conditions studied in false-cell research.
5. Evaluate context-transfer and handover trust (S1/X2 key propagation) as infrastructure-lane security distinct from TB-1 presentation.
6. Grade LTE security claims separating AKA strength (mutual, standardised) from presentation conditions (specified, demonstrated-lab) from integration choices (interworking, CSFB heritage).

## 2. Introduction

LTE kept UMTS AKA's mutual-verification core and reorganised the security architecture around a flattened RAN: the MME became the NAS security endpoint, the eNodeB the AS peer, and the key hierarchy was split so each layer could be protected and reasoned about separately. This separation is genuinely stronger architecture than UMTS's RNC-centric access security, and it is exactly why LTE's residual identity exposure is so instructive: even with clean, layered, mutual authentication, the pre-context presentation branch remained, by specification, reachable.

This lesson covers the mechanism and contexts; Lesson 04 moves to 5G's home-confirmed evolution; Lessons 05–06 compare vector handling, failure paths, and ciphering/integrity procedures across generations.

## 3. Technical Background

### 3.1 EPS-AKA relationship to UMTS AKA

EPS-AKA (specified in the TS 33.401 family, *SAE Security architecture*) reuses the USIM AKA core: token verification + sequence freshness in-module, mutual proof, cipher/integrity key derivation. LTE-specific properties:

- **Vector handling:** EPS authentication vectors carry key material in a hierarchy serving the split contexts (root material at home → MME-held serving material → AS keys delivered to RAN). Vector contents are referenced by role only in this course.
- **Serving-entity separation:** the MME is the NAS peer and the AS-key distributor; the eNodeB terminates AS security without holding long-term or NAS keys (the custody boundary Module 02 Lesson 01 predicted).
- **Home role:** HSS provides vectors (S6a/Diameter lineage, Module 01/06); home-side confirmation-strengthening arrives later in 5G (Lesson 04).

### 3.2 The two-context model

After a successful attach sequence, the UE holds:

- **NAS context (UE↔MME):** integrity protection and ciphering of NAS signalling (registration, authentication, session management). Activated by the NAS security mode procedure using MME-selected algorithms within UE-advertised capability sets.
- **AS context (UE↔eNodeB):** RRC signalling integrity/ciphering and user-plane ciphering configuration. Activated by the AS security mode procedure after the eNodeB receives AS key material over S1 from the MME.

Properties worth stating: contexts are bound to the AKA-derived keys and to the algorithms negotiated; replay protection uses NAS sequence counters (uplink/downlink) whose handling discipline belongs to failure analysis (Lesson 05); re-keying occurs on re-authentication/handover per procedure. The *split* lets a researcher attribute a protection failure to the correct layer (NAS policy vs. RAN configuration) instead of a generation-wide verdict.

### 3.3 The initial-attach branch (context existence)

Attach flow at property level: UE sends attach request → optionally identity request/response (permanent identity involved when no valid GUTI/context mapping) → authentication and NAS security mode → AS security mode → attach accept with fresh GUTI. The identity branch is the Module 02/03 presentation surface; the security modes follow it. LTE's specified conditions for permanence involvement here, and their laboratory demonstration by false base stations, anchor the course's "AKA strength ≠ presentation protection" rule (TS 24.301 Stage-3 procedures; TS 36.304 camping premise).

### 3.4 Handover and context transfer (infrastructure lane)

X2/S1 handover propagates AS/NAS contexts between nodes with key freshness handling per specification (NH-chain concepts at property level: forward-secure derivation across handovers, referenced by role only). Security reading belongs to the R2/C lane: a compromised or misconfigured legitimate node receives keys for attached UEs. This is categorically distinct from false-cell presentation and must be reported separately (Module 03 Lesson 05 fork).

## 4. Architecture and Internal Working

### 4.1 Attach sequence at property level

1. RRC connection establishment (P0–P2 premise: camped on claims, TS 36.304).
2. Attach request carrying GUTI/IMSI conditionally (Module 02 identity branch).
3. MME-driven authentication (EPS-AKA with HSS vectors).
4. **NAS security mode:** algorithms selected within capability, NAS integrity/ciphering activated (MME context).
5. **AS security mode:** MME delivers serving key material to eNodeB over S1; eNodeB activates RRC/AS integrity/ciphering (AS context).
6. Attach accept carrying temporary identity (GUTI) → context established for future attach-free operation.

The branch order is the lesson's load-bearing fact: identity involvement (2) precedes both security activations (4–5). False cells stop between (2) and (4). Legitimate networks proceed. No configuration at (4–5) retroactively protects (2).

### 4.2 Key-material flow (role names only)

Home root material (HSS) → serving material (MME) [S6a] → NAS context (MME↔UE, algorithm-negotiated) and AS serving keys (MME→eNodeB over S1) → AS context (eNodeB↔UE) → handover-derived fresh material (peer nodes). Each arrow is a custody boundary: home custody, core custody, RAN custody, peer-RAN custody. Infrastructure-lane findings attach to arrows 2–4; presentation findings attach to step (2) of §4.1. This mapping is the analytic separation the module trains.

### 4.3 Failure and rejection semantics (preview: Lesson 05)

AKA MAC-failure, sequence-failure resync, and response mismatch produce reject/retry paths with counters and optional serving-node responses (including re-identification or attachment refusal per MME policy). Security reading: failure handling is both a robustness surface (storm/denial classes) and a privacy surface (re-identification triggers). Formalised in Lesson 05; this lesson fixes only that failures are *policy-mediated*, not automatic re-exposure.

### 4.4 Interworking retention

CSFB (TS 23.272 lineage), SGs-class coordination, and EPS↔legacy mobility keep GSM/UMTS episodes reachable within LTE estates (Module 01 Lesson 07; Module 04 Lesson 02 UA-5). EPS-AKA assurance is therefore per-episode for the same reasons UMTS's is; LTE adds nothing to mutual strength, only better context separation.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
    participant UE as UE + USIM
    participant eNB as eNodeB (AS peer)
    participant MME as MME (NAS peer)
    participant HSS as HSS (home)
    UE->>eNB: RRC establishment (camped claims)
    UE->>MME: Attach request (GUTI or IMSI per context)
    MME->>HSS: Authentication data request
    HSS-->>MME: EPS vectors
    MME->>UE: AKA challenge (mutual verification in USIM)
    UE-->>MME: Response
    MME->>UE: NAS security mode (NAS context active)
    MME->>eNB: Serving key material (S1)
    eNB->>UE: AS security mode (AS context active)
    MME->>UE: Attach accept + fresh GUTI
    Note over UE,HSS: Presentation (step 2) preceded all protections (steps 4+)
```

*Figure 1 — EPS attach with context split. The identity branch sits before the security modes by procedure design.*

```mermaid
flowchart TB
    subgraph CTX["Contexts after attach"]
        NAS["NAS context UE↔MME<br/>integrity + ciphering<br/>replay counters"]
        AS["AS context UE↔eNodeB<br/>RRC integrity/ciphering<br/>user-plane config"]
    end
    subgraph CUST["Custody arrows (infra lane)"]
        H["Home: root material"]
        M["MME: serving material"]
        E["eNodeB: AS keys"]
        P["Peer nodes: handover-derived"]
        H --> M --> E
        M --> P
    end
    M --> NAS
    E --> AS
    NOTE["Presentation findings attach BEFORE contexts;<br/>infra findings attach to custody arrows"]
    CTX ~~~ NOTE
```

*Figure 2 — Context and custody separation. Two lanes, two evidence sets, two owners.*

## 6. Cellular Technologies Involved

- **LTE RAN:** eNodeB AS termination (TS 36.300/36.401 architecture lineage), S1 interfaces (S1AP for NAS relay and key delivery, TS 36.413), X2 handovers.
- **EPC:** MME NAS endpoint + vector consumption; HSS home authority; SGW/PGW user plane (identity-light).
- **USIM:** in-module AKA core (TS 31.102).
- **NAS Stage-3:** TS 24.301 (attach, security modes, GUTI, failure handling).
- **Interworking:** CSFB/SGs heritage; EPS↔UMTS/GSM mobility.
- **5G NSA:** EPS anchoring (Module 01 Lesson 02) inherits this lesson's model wholesale.

## 7. Protocols and Interfaces

| Interface | Security content (research level) | Boundary |
| --- | --- | --- |
| Uu (RRC + NAS over it) | AS context (RRC), NAS relay | TB-1 |
| S1-MME (S1AP) | NAS relay; AS key delivery | TB-3 |
| S6a (Diameter) | Vector/subscription retrieval | TB-4 |
| X2 | Handover contexts (freshness chain) | TB-2 |
| NAS (TS 24.301) | Attach/identity branch, security modes, GUTI, failure handling | UE↔MME end-to-end |

Module 06 gives protocol-level analysis (message structures, weaknesses, detection). This lesson fixes the context semantics and custody arrows.

## 8. Authentication and Security Mechanisms

| Property | LTE/EPS provision | Note |
| --- | --- | --- |
| Network→UE proof | Yes (USIM token verification, as UMTS) | Home-confirmation not yet (Lesson 04) |
| NAS integrity/ciphering | Yes, separate context | MME-terminated |
| AS/RRC integrity/ciphering | Yes, separate context | eNodeB-terminated |
| Replay protection | NAS sequence counters (per direction) | Failure-handling discipline (Lesson 05) |
| Handover key freshness | NH-chain forward derivation (property level) | Infra-lane custody per arrow |
| Presentation protection | **Still none** (pre-SUCI) | The LTE lesson |
| Vector home control | Vector-based (serving verifies) | 5G adds home confirmation |

Composition reading: rows 2–3 deliver strong session protection *downstream* of an unprotected branch; rows elsewhere are unchanged from UMTS in directionality terms. The table is the entire LTE story in one artefact.

## 9. Attack Surface Analysis

1. **LA-1 Presentation branch (TB-1):** context-absence conditions → permanent involvement (Module 02/03 registers; demonstrated-lab). Primary residual.
2. **LA-2 Context-transfer custody (TB-2/TB-3):** S1 key delivery, X2 handover freshness, MME-HSS vector paths → infrastructure compromise lane (C/D). Separate reporting.
3. **LA-3 Failure-path surface:** rejection counters, resync storms, policy-driven re-identification (Lesson 05).
4. **LA-4 Algorithm-negotiation surface:** capability advertisement and policy allow-lists (e.g., null-ciphering acceptance policy) determine actual protection strength where configured. Implementation-dependent.
5. **LA-5 Interworking retention:** CSFB/mobility episodes reverting to legacy rows (UA-5 analogue).
6. **LA-6 Device-conformance surface:** UE handling of identity requests, security-mode enforcement, failure counters (F/T-7 lane; per-class evidence).

## 10. Threat Model

- **Adversary B (false eNodeB):** camping premise; P3 branch conditional (LA-1); P4 blocked (mutual wall). Objectives: O-1 conditional, O-2/O-3/O-5 available; O-4 unavailable (contexts and integrity). Ceiling statement identical to the Module 03 M-LTE model.
- **Adversary A (passive):** P3/pre-activation signalling harvest where conditions emit; post-activation bounded by negotiated algorithms (LA-4 policy-dependent).
- **Adversary C (compromised legitimate node):** LA-2 arrows 3–4 (AS keys, handover material) → attached-UE session exposure; separate lane and owner.
- **Adversaries D/E:** MME/HSS vector and subscription custody (arrows 1–2), including interworking translation stores.
- **Adversary F (device-side):** LA-6 conformance variance.
- **Defender assumptions under test:** GUTI context reuse maximised; request/paging policy restrained; S1/X2 domain protection realised; algorithm allow-lists current; failure-policy review current; interworking path inventory current.

## 11. Documented Vulnerabilities and Research

- **Specification properties:** NAS/AS split, mutual AKA, sequence counters, NH-chain freshness, and the P3-before-P4 ordering are standardised (TS 33.401; TS 24.301; TS 36.413 for S1AP placement). Grade: standardised.
- **Laboratory record:** false-eNodeB IMSI elicitation under initial-attach conditions (2010s peer-reviewed/public research); LTE paging/linkage measurement studies showing temporary-identity privacy limits in studied deployments. Grade: experimentally demonstrated (conditions attached); prevalence deployment-dependent. Module 15, Lesson 03.
- **Analysis literature:** EPS key-hierarchy and handover-freshness analyses; NAS counter/failure-path analyses. Grade: peer-reviewed property findings, informing Lesson 05.
- **Negative record:** no consensus unanchored (iv) against conformant EPS-AKA; no consensus that contexts alone prevent P3 involvement at bootstrap.
- **Implementation classes:** algorithm-negotiation and conformance findings per device/network class (implementation-dependent).

## 12. Offensive Security Research Perspective

Analytical method (no procedures):

1. **Branch attribution:** place every observed identity event before/after NAS security mode in a reconstructed timeline (Module 11 evidence discipline).
2. **Context-correct reading:** determine which context (NAS vs. AS) a protection claim concerns; a NAS-integrity success says nothing about AS configuration and vice versa.
3. **Custody separation:** map infrastructure findings to the four custody arrows with the C-lane owner; never file them as presentation results (fork discipline).
4. **Policy audits:** extract negotiated-algorithm allow-lists, request/paging policies, and failure-handling settings as artefacts for authorised review (Module 12).

## 13. Defensive Security Analysis

- **LA-1:** maximise GUTI validity/reuse; restrained permanent-identity requests; paging hygiene; path/interworking closure toward legacy columns; SUCI migration is the structural fix (5G).
- **LA-2:** S1/X2/N2-class transport protection verified by audit (certificates, profiles, segmentation); eNodeB/MME hardening and O&M access control; monitoring of key-delivery relationships.
- **LA-3:** failure-counter baselines, resync-storm alerting with fault discrimination, policy review for re-identification triggers (Lesson 05 detail).
- **LA-4:** current allow-lists (prohibit null/legacy where policy allows), capability-advertisement review, per-device-class conformance scope.
- **LA-5:** interworking inventory; per-episode labelling in telemetry; sunset progression for legacy columns.
- **LA-6:** device-class evidence scoping in any UE-behaviour claim.

## 14. Detection and Mitigation

- **Signals:** P3-branch involvement spikes (identity-request rates), P4-termination clusters, resync-rate anomalies, key-delivery relationship changes, downgrade-traversal volumes. Each with benign confounders (provisioning faults, coverage, maintenance) per the Module 03 Lesson 05 attribution workflow.
- **Limits:** conformant terminations are expected and quiet; absence of core records for claimed cells is the anchoring discriminator, not AKA telemetry alone.
- **Mitigation order:** P3 closure/path discipline → context/custody assurance → failure-path governance → corroborated detection.

## 15. Research Exercise

Using TS 33.401/TS 24.301 property statements and §8:

1. Build the UMTS→LTE delta table: contexts, key flow roles, vector handling, failure semantics, presentation row (explicit "unchanged").
2. Attach-to-timeline exercise (synthetic): given a fictional NAS trace summary (request → identity → auth → NAS SMC → AS SMC → accept), mark which events a false cell could produce before termination, and which records defenders would expect absent.
3. Rewrite three claims: (a) "NAS integrity prevents IMSI catchers"; (b) "AS keys at eNodeB mean the MME is bypassed"; (c) "Handover freshness eliminates infrastructure key custody risk".
4. Draft LA-2 custody-audit questions (four arrows) for fictional Operator Fictional-01 with artefact per arrow.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only). No key values appear.

### Scenario A — Context reuse (fictional, normal operation)

S-1001's device attaches with a valid fictional GUTI: no permanent involvement; NAS/AS security modes activate; fresh GUTI issued. Passive observers see pseudonym-level procedure. **Lesson:** the context's existence is a privacy control; its maintenance is operator-owned.

### Scenario B — Bootstrap branch (conceptual, laboratory-class)

Without valid context, attach reaches the identity branch before NAS security. A false cell in the modelled position obtains the presented permanent identity and terminates at AKA (published lab class). **Report:** (ii) under conditions; (iv) blocked; remediation to context/policy owners; no decryption claim.

### Scenario C — Custody finding (fictional audit)

A fictional eNodeB O&M account over-permissioned (fictional) could reach key-delivery relationships. Filed LA-2, C-lane, infrastructure IR owner; not filed as IMSI-catcher finding. **Lesson:** fork discipline keeps severity and response correct.

### Scenario D — Failure-path storm (fictional)

Post-maintenance resync storm: initial suspicion of attack; correlation shows fictional vector-batch mismatch; policy refusal thresholds tuned; residual telemetry kept as baseline. **Lesson:** LA-3 attribution requires custody/ops correlation (Lesson 05).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| AS/RRC context | Access-stratum security state at eNodeB |
| EPS-AKA | LTE authentication/key agreement (TS 33.401 family) |
| EPS vector | Home-generated authentication bundle for EPS |
| NAS context | Non-access-stratum security state UE↔MME |
| NAS SMC / AS SMC | NAS / AS security mode procedures |
| NH chain | Handover freshness derivation concept (property level) |
| Seq counters | NAS replay-protection state per direction |

## 18. Technical Interview Questions

1. Draw the EPS attach at property level; mark the identity branch and both security modes. Why can't later modes protect the earlier branch?
2. NAS vs. AS contexts: who holds which keys, and which failures does each detect?
3. What does EPS-AKA inherit from UMTS AKA, and what does the split add architecturally?
4. Map LA-1…LA-6 to owners: which are TB-1, TB-2/3 custody, failure-path, device lanes?
5. "Handover NH freshness means node compromise is harmless" — refute with the custody-arrow model.
6. GUTI reuse: which failure classes does it mitigate, and which does it leave (paging, allocation, interworking)?
7. What does 5G add to vector handling that changes the home's control position (Lesson 04 preview)?

## 19. Knowledge Assessment

**Short answers:**

1. Which TS family specifies EPS security architecture?
2. Which context is activated first in the attach, and which entity terminates each?
3. Where does the eNodeB obtain AS key material?
4. Which Module 03 achievement is blocked by EPS-AKA, and which persists conditionally?

**Applied:**

5. Classify: (a) IMSI presented before NAS SMC in a synthetic trace; (b) S1 key-delivery path exposed; (c) null-ciphering accepted by policy in one area.
6. Complete Exercise 2's absent-records expectations for the synthetic false-cell window (core-side records list).

**Answer-key outline:** (1) TS 33.401. (2) NAS security mode at MME; AS at eNodeB. (3) From the MME over S1. (4) (iv) blocked; (ii) conditional at bootstrap. (5) (a) TB-1 presentation branch, standardised conditions; (b) TB-3 custody, C-lane; (c) algorithm policy, implementation-dependent. (6) Expected absent for a false cell: S1 associations for claimed cell, AKA success, contexts, paging/handover records in window (timed absence with logging completeness).

## 20. Summary

LTE sharpens UMTS AKA into layered contexts: NAS at the MME, AS at the eNodeB, key material flowing through named custody arrows with handover freshness. This yields the strongest session protection of its era and the clearest separation of presentation versus infrastructure findings. But the identity branch precedes the security modes by procedure design, so EPS-AKA's strength bounds impersonation and content exposure without touching bootstrap presentation conditions. That ordering, demonstrated in the LTE laboratory record and closed only by 5G SUCI, is the module's central lesson; Lesson 04 now covers 5G AKA's home-confirmed evolution and EAP-AKA′ alternative.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.401, *3GPP System Architecture Evolution (SAE); Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
2. 3GPP TS 24.301, *Non-Access-Stratum (NAS) protocol for Evolved Packet System (EPS); Stage 3* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
3. 3GPP TS 36.413, *E-UTRAN; S1 Application Protocol (S1AP)* (key-delivery/NAS-relay placement) — https://www.3gpp.org/ftp/Specs/html-info/36413.htm
4. 3GPP TS 36.304, *UE procedures in idle mode* (camping premise) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
5. 3GPP TS 31.102, *Characteristics of the USIM application* — https://www.3gpp.org/ftp/Specs/html-info/31102.htm
6. 3GPP TS 23.272, *Circuit Switched (CS) fallback in EPS; Stage 2* (interworking retention) — https://www.3gpp.org/ftp/Specs/html-info/23272.htm

**Research context**

7. LTE false-base-station and paging/linkage primary literature, EPS key-hierarchy analyses, and device-conformance records are reviewed with full, verified citations in Modules 05, 09, and 15. No prevalence claim beyond studied deployments is asserted here.

---
