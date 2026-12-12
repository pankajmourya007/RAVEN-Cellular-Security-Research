# Lesson 02: LTE NAS and RRC Security

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe the LTE control-plane split: NAS (EMM/ESM) between UE and MME, RRC between UE and eNodeB, with PDCP/RLC/MAC beneath and S1AP relay to the core.
2. State security context ownership: NAS keys/counters at MME, AS keys at eNodeB, and the key-delivery arrow over S1 (Module 04 Lesson 03 custody model).
3. Explain the two security-mode procedures (NAS then AS) as property-level ordering, including what each protects and when it can first apply.
4. Analyse the pre-security window (attach request/identity branch) as the P3 surface in protocol terms, with its specified conditions and evidence-graded limits.
5. Identify protocol-level weaknesses classes (counter handling, unprotected message acceptance, replay windows, implementation defects) with implementation-dependent grading.
6. Compare LTE NAS/RRC security with UMTS's single access context and with 5G SA's AMF/gNB-CU split, naming what carried over and what changed.

## 2. Introduction

LTE's protocol architecture is where the module's abstraction pays off: the NAS/AS split creates two protegées with distinct peers, keys, counters, and failure semantics, and it is exactly this split that makes the presentation-branch analysis, the hop-scope integrity argument, and the custody-arrow model concrete rather than metaphorical. This lesson reads the LTE control plane structurally and grades its security properties as Module 04 established them.

## 3. Technical Background

### 3.1 Control-plane blocks

- **NAS (UE↔MME):** EPS Mobility Management (EMM) procedures (attach, TAU, authentication, security mode, identity, GUTI handling, service request) and EPS Session Management (ESM). Specified in 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (verified index).
- **RRC (UE↔eNodeB):** connection establishment, system information consumption, paging, measurement, handover, and the AS security mode. Specified in TS 36.331 (verified index).
- **Below RRC:** PDCP (ciphering/integrity for user and signalling radio bearers where configured), RLC, MAC, PHY.
- **Toward core:** S1AP (TS 36.413) relays NAS between eNodeB and MME and carries AS key delivery and context messages.

### 3.2 Security contexts (property level)

- **NAS context:** NAS integrity and ciphering keys derived from AKA outputs, MME-held; NAS COUNT (per-direction counters) for replay protection; activated by NAS security mode procedure.
- **AS context:** eNodeB-held keys derived from serving key material delivered over S1; RRC integrity/ciphering plus user-plane ciphering configuration; activated by AS security mode procedure.
- **Freshness:** AS keys refreshed across handovers via chain derivations (Module 04 Lesson 03); NAS keys refreshed on re-authentication.

### 3.3 Procedure ordering (the P-model in protocol terms)

Attach: RRC establishment (unprotected) → NAS attach request → optional identity procedure → AKA → NAS security mode → AS security mode → attach accept (GUTI). The protocol structure itself shows the identity branch precedes both activations; hence no post-activation protection is retrospective (Module 04 Lesson 03 §4.1).

### 3.4 Failure semantics (property level)

NAS integrity failures increment counters with reject/retry/connection-release responses per policy (Lesson 05 of Module 04 taxonomy); AS integrity failures trigger RRC re-establishment or release per procedure. Repeated failures strand the UE in bootstrap attempts (availability effects, Module 03 O-5).

## 4. Architecture and Internal Working

### 4.1 Peer and custody map

UE↔MME (NAS): keys at UE USIM/ME and MME. UE↔eNodeB (RRC): keys at UE and eNodeB. MME→eNodeB (S1AP): key delivery (TB-3 custody arrow). S6a: vector retrieval from HSS (TB-4). The map is Module 04 Lesson 03 Figure 2 verbatim at protocol level.

### 4.2 Protected vs. unprotected NAS messages

Property: before NAS security mode, NAS messages (attach request carrying identities; identity responses; authentication exchanges) are unprotected except for what the transport provides; after activation, ordinary NAS messages carry integrity (and ciphering as configured), with defined exceptions for specific procedure classes (specification detail, Module 04 anchor). The analyst's rule: classify every message by protection state from the procedure, never by intuition.

### 4.3 RRC protection and paging

RRC messages are integrity-protected after AS security mode; broadcast and paging are outside that protection by design (selection premise). Paging carries temporary or (failure-mode) permanent identities as Module 02 Lesson 03 discusses; the protocol structure is where that paging-identity choice lives.

### 4.4 What carries over vs. what changed (UMTS → LTE → 5G SA)

- Carried over: USIM mutual verification, NAS-class identity procedures pre-security, hop-scoped integrity, broadcast unauthenticated.
- Changed in LTE: two contexts/two peers vs. UMTS's RRC-centred AS; explicit NAS counters; S1 key delivery.
- Changed in 5G SA: NAS peer AMF, AS peer gNodeB-CU, SUCI presentation at registration, home-confirmed AKA. The split structure persists.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph CP["LTE control plane (UE side)"]
        NAS["NAS: EMM + ESM<br/>UE↔MME"]
        RRC["RRC<br/>UE↔eNodeB"]
        PDCP["PDCP (cipher/integrity per RB config)"]
        RLC["RLC / MAC / PHY"]
        NAS --> RRC --> PDCP --> RLC
    end
    subgraph NET["Network side"]
        ENB["eNodeB<br/>AS peer, AS keys"]
        MME["MME<br/>NAS peer, counters"]
        HSS["HSS<br/>vectors"]
        ENB -->|"S1AP relay + key delivery"| MME
        MME -->|"S6a"| HSS
    end
    RLC -->|"Uu"| ENB
```

*Figure 1 — Protocol blocks and peers (no messages shown).*

```mermaid
sequenceDiagram
    participant UE
    participant ENB as eNodeB
    participant MME
    UE->>ENB: RRC establishment (unprotected)
    UE->>MME: NAS attach request (via ENB)
    opt No valid context
        MME->>UE: identity request
        UE->>MME: identity response (P3 branch)
    end
    MME->>UE: AKA challenge/response
    MME->>UE: NAS security mode
    MME->>ENB: AS key delivery (S1AP)
    ENB->>UE: AS security mode
    MME->>UE: attach accept + GUTI
    Note over UE,MME: Protection begins after the identity branch
```

*Figure 2 — Procedure ordering at protocol level.*

## 6. Cellular Technologies Involved

- LTE/EPS as specified (TS 24.301, TS 36.331, TS 36.413, TS 33.401).
- NSA anchoring: this stack is the identity regime for NSA service (Module 01 Lesson 02).
- Interworking: EPS↔5GS transitions (N26), CSFB to legacy (Lesson 01 stack).
- USIM (Module 02) providing AKA core.

## 7. Protocols and Interfaces

Verified anchors: TS 24.301 (NAS), TS 36.331 (RRC), TS 36.413 (S1AP), TS 33.401 (security architecture), TS 33.102 (AKA lineage). Module 01 Lesson 05 maps interfaces to trust boundaries; this lesson places security functions within the protocol blocks.

## 8. Authentication and Security Mechanisms

| Layer | Mechanism | Peer | Property |
| --- | --- | --- | --- |
| NAS | Integrity + ciphering after security mode | MME | Replay counters, protected signalling |
| AS/RRC | Integrity + ciphering after AS security mode | eNodeB | Handover freshness |
| AKA | Mutual verification via USIM | MME/HSS | Network proof post-presentation |
| Identity branch | None (specified conditions) | MME policy | P3 exposure row |
| Broadcast | None | n/a | Selection premise |

## 9. Attack Surface Analysis

1. **LN-1 Pre-security NAS branch:** identity request/response conditions (P3); evidence-graded (lab demonstrated).
2. **LN-2 Context/counter handling:** replay window and counter-failure paths (implementation-dependent per spec-review literature).
3. **LN-3 S1 key-delivery custody:** C-lane assurance (Module 04 Lesson 03).
4. **LN-4 RRC unprotected classes:** broadcast/paging/initial RRC messages (premise).
5. **LN-5 Device-stack conformance:** UE handling of unprotected/protected transitions (T-7 classes).
6. **LN-6 Interworking reversion:** CSFB/N26 episodes (Lesson 01/Module 05 Lesson 03).

## 10. Threat Model

- **B (false cell):** reaches the pre-security branch; stopped at NAS AKA. Objectives O-1 conditional, O-2/O-3/O-5 residual.
- **A (passive):** observes unprotected phase and broadcast.
- **C/D/E:** key-delivery, core, and custody lanes.
- **F/T-7:** UE stack behaviour.
- **Assumptions:** request restraint; GUTI discipline; S1 profile realised; device classes evidenced.

## 11. Documented Vulnerabilities and Research

- **Standardised:** NAS/AS split, counters, mutual AKA, initial-attach identity conditions (TS families).
- **Demonstrated:** false-eNodeB IMSI elicitation in lab (Module 15 Lesson 03); LTE paging/linkage measurements.
- **Implementation-dependent:** stack defects, counter-handling findings, device variance (per vendor/class).
- **Negative:** no consensus bypass of mutual AKA by protocol manipulation alone.

## 12. Offensive Security Research Perspective

Analytical questions: which message, which protection state, which peer, which conditions? What record would falsify an anchoring claim? Which class evidence scopes a UE claim?

## 13. Defensive Security Analysis

Request restraint, GUTI validity/paging hygiene, S1 transport verification, stack update/conformance, failure-counter telemetry, path closure. Same owners as Module 04 Lesson 03, now at protocol artefact level.

## 14. Detection and Mitigation

- Signals: identity-request rates, AKA failure clusters, integrity-failure counters, RRC re-establishment patterns.
- Limits: conformant terminations quiet; faults confound.
- Order: P3 closure/path → custody/transport → device → corroborated detection.

## 15. Research Exercise

1. Build the protection-state table per NAS message class (pre-security / protected / exception) citing TS 24.301 structure.
2. Map LN-1…LN-6 to owners and evidence.
3. Rewrite: "NAS encryption stops IMSI catchers"; "RRC integrity protects broadcast"; "S1 keys are a core concern only" (three grades each).
4. Compare UMTS vs LTE vs 5G SA peer maps in one table (contexts, peers, keys, presentation form).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A

Attach without context shows identity branch before NAS security in a synthetic trace; report maps to LN-1 with conditions, no decryption claim.

### Scenario B

RRC integrity failure cluster after maintenance: correlated to a fictional misprovisioned AS algorithm list; policy finding, not attack.

### Scenario C

S1 transport certificate expiry: C-lane finding separately owned.

### Scenario D

NSA district claim of SUCI: corrected via anchoring (EPS rows; LN-4..6 context).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| AS security mode | eNodeB-centred activation |
| EMM / ESM | EPS mobility / session management NAS sublayers |
| NAS COUNT | Per-direction replay-protection counter state |
| Protection state | Whether a given message is integrity-protected / ciphered |
| PDCP | Packet-data convergence layer hosting cipher/integrity for bearers |

## 18. Technical Interview Questions

1. Draw UE-side LTE CP blocks and mark security functions with peers.
2. Which messages are unprotected by definition, and why is that ordering not a bug?
3. What does NAS integrity protect against that ciphering alone does not?
4. Which custody arrow feeds AS keys, and which adversary owns its exposure?
5. How does 5G SA change the peer map while retaining the split?
6. Which evidence scopes a claim about UE stack handling?
7. Which counter-state failures are security-relevant, at property level?

## 19. Knowledge Assessment

**Short answers:**

1. Which TS specifies LTE NAS Stage 3?
2. Which procedure activates NAS security?
3. Which peer terminates RRC integrity?
4. Which message class carries the initial identity branch?

**Applied:**

5. Classify: (a) identity response before NAS security; (b) AS security-mode completion; (c) paging with temporary identity; (d) S1 association to an unexpected MME.
6. Write a 100-word protocol-level statement for "LTE protects signalling" with its two exceptions.

**Answer-key outline:** (1) TS 24.301. (2) NAS security mode. (3) eNodeB. (4) EMM attach/identity procedures. (5) (a) pre-security branch; (b) post-activation AS; (c) unprotected premise; (d) TB-3 assurance finding. (6) Statement must cite NAS/AS contexts and the pre-security + broadcast exceptions.

## 20. Summary

LTE protocol security is the NAS/AS split in operation: two peers, two contexts, two counter regimes, with a protected phase beginning after an unprotected identity branch. Structural strengths (integrity, replay defence, handover freshness) and persistent limits (pre-security presentation, broadcast) are both visible in the stack itself. Lesson 03 now performs the same reading for 5G SA (AMF/gNB-CU, SUCI) and 5G NAS/RRC details.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
2. 3GPP TS 36.331, *E-UTRA; Radio Resource Control (RRC); Protocol specification* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36331.htm
3. 3GPP TS 36.413, *E-UTRAN; S1 Application Protocol (S1AP)* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36413.htm
4. 3GPP TS 33.401, *SAE Security architecture* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
5. 3GPP TS 33.102, *3G security; Security architecture* (AKA lineage) — https://www.3gpp.org/ftp/Specs/html-info/33102.htm

**Research context**

6. LTE false-base-station, paging/linkage, and NAS counter-handling primary literature is reviewed with full, verified citations in Modules 05, 09, and 15. No prevalence claim is asserted here.

---
