# Lesson 06: Ciphering, Integrity, and Security-Mode Procedures Compared

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Compare ciphering and integrity protection across GSM, UMTS, LTE, and 5G SA by scope (which planes/layers), direction (which keys/protocol peers), activation procedure, algorithm-negotiation model, and replay protection.
2. State the security-mode procedure pattern per generation (identity branch precedes activation; contexts per layer; failure semantics) as properties with specification anchors.
3. Explain what integrity protection buys that ciphering alone cannot, and what neither buys (presentation privacy, unlinkability, broadcast authenticity).
4. Evaluate the algorithm-negotiation model as a policy surface (allow-lists, capability advertisement, null acceptance) and its documented weak points by class.
5. Assemble the Module 04 synthesis: AKA lineage (GSM → UMTS → EPS → 5G), property deltas, and the persistent P3 row.
6. Grade a mixed set of ciphering/integrity claims correctly per generation and scope.

## 2. Introduction

Confidentiality, integrity, and the procedures that switch them on ("security mode") are where authentication's keys become channel protection. The four generations differ sharply in scope and assurance: GSM protects (optionally) the traffic channel without integrity; UMTS adds RRC integrity; LTE splits NAS and AS contexts with separate algorithm negotiations; 5G SA continues the split with home-anchored authentication feeding it.

This closing lesson of Module 04 builds the cross-generation comparison the rest of the course cites, then states the module's synthesis. Module 05 (Rogue Base Station Security) follows, applying these mechanisms to the false-cell question.

## 3. Technical Background

### 3.1 Security-mode procedure pattern (properties)

Common pattern across generations: after (successful) authentication, the network selects algorithms within UE-advertised capability and activates protection per context; the UE acknowledges; protected operation proceeds. Differences:

- **GSM:** ciphering-mode setting for the traffic channel (algorithm class or none); no integrity context exists; signalling protection limited to what ciphering covers after activation.
- **UMTS:** RRC security mode activating integrity (mandatory in intent) + ciphering for signalling/radio bearers at the RNC.
- **LTE:** two procedures: NAS security mode (UE↔MME) then AS security mode (UE↔eNodeB, after key delivery over S1). NAS counters and RRC counters separately maintained.
- **5G SA:** the same split (UE↔AMF NAS; UE↔gNodeB AS), following home-confirmed AKA; SUCI affects the initiating identity, not the activation structure.

Specification anchors: TS 43.020 (GSM), TS 33.102 (UMTS), TS 33.401 (EPS), TS 33.501 (5G); procedure placement in the NAS Stage-3 specs (TS 24.008/24.301/24.501).

### 3.2 Protection scope matrix

| Property | GSM | UMTS | LTE/EPS | 5G SA |
| --- | --- | --- | --- | --- |
| Traffic-channel confidentiality | Optional, class-dependent | Yes (ciphering) | Yes (user-plane ciphering config) | Yes (per config) |
| Signalling confidentiality | Limited/optional | Yes (RRC) | NAS + AS ciphering | NAS + AS ciphering |
| Signalling integrity | **None** | RRC integrity | NAS + AS integrity | NAS + AS integrity |
| Integrity peer/terminator | n/a | RNC (AS) | MME (NAS) / eNodeB (AS) | AMF (NAS) / gNodeB (AS) |
| Replay protection | RAND discipline only | RRC counters/state | NAS + RRC counters | NAS + RRC counters |
| Algorithm negotiation | A5-class allow-list (incl. none) | UE/network capability sets | Separate NAS/AS sets | Separate NAS/AS sets |
| Broadcast authenticity | None | None | None | None |
| Presentation protection | None | None | None | SUCI (SA paths) |

*Table 1 — Scope comparison. Rows 1–3 are the mechanism story; rows 6–7 restate this course's persistent limits.*

### 3.3 What ciphering and integrity each buy

- **Ciphering alone** hides content from eavesdroppers *if* the algorithm class holds and keys are secret; it says nothing about tampering (bit-flipping/insertion remain possible; error-detection codes are not authenticators).
- **Integrity** makes modification and reordering detectable to the terminating peer under the negotiated context; it does not hide content and does not prove who originated a message to third parties (it is hop-scoped: NAS to the core; AS to the RAN).
- **Neither** protects broadcast information (read before keys exist), the identity branch (pre-activation), or against a malicious terminating peer (a compromised eNodeB verifies AS traffic as itself).

The hop-scope point matters for IMSI-catcher research: AS integrity protects UE↔RAN; a false cell is the RAN, so AS-level guarantees are structurally unavailable against it (there is no legitimate peer to negotiate with). NAS-level guarantees are likewise post-presentation. This is why Module 03's walls are the P4 AKA and P3 SUCI mechanisms rather than ciphering or integrity per se.

### 3.4 Algorithm-negotiation as policy surface

Capability advertisement states what each side *can* do; policy decides what is accepted. Documented weak points by class (never generation-universal):

- Null/weak acceptance (GSM no-cipher heritage; device-class null-acceptance variance in later generations).
- Capability advertisement manipulation in the threat model (reported per research; not detailed here).
- Legacy algorithm retention in estates well after stronger options are standard.

The defensive artefact is always the same: the allow-list configuration per node class plus device-class conformance scope. Reports cite those artefacts, not the existence of a negotiation procedure.

## 4. Architecture and Internal Working

### 4.1 Activation ordering (all generations)

Identity branch (P2–P3) → AKA (P4) → security-mode activation(s) (per context) → protected operation (P5) → temporary identity issuance. The ordering is specification-structural (§8 of Lesson 03): protections activate *after* the identity branch, by procedure design. Every claim that ciphering/integrity protects identity presentation violates this ordering and is graded against the P3 row instead.

### 4.2 Context topology evolution

GSM: one (traffic) protection setting, no integrity context. UMTS: RRC-centred single access context. LTE/5G: two contexts (NAS at core peer; AS at RAN peer) with distinct algorithm negotiations and counters. The split improves blast-radius reasoning and detection attribution (Lesson 03 LA-2 mapping) and creates two independent policy surfaces to audit (NAS allow-list; AS allow-list).

### 4.4 Failure semantics (comparative)

Integrity failure in UMTS/LTE/5G triggers discard/reject handling with counters; repeated failures escalate (connection release or re-establishment per procedure). GSM has no integrity failure to detect. Ciphering failure (mismatch) differs by generation and policy. These semantics feed the Lesson 05 failure taxonomy; the comparison point here is simply that integrity creates *detectable* failure classes GSM lacks.

## 5. Architecture Diagram

```mermaid
flowchart TB
    subgraph LAYERS["Protection layering by generation"]
        direction LR
        G["GSM<br/>[traffic ciphering?]<br/>no integrity"]
        U["UMTS<br/>[RRC integrity + ciphering]"]
        L["LTE<br/>[NAS int/ciph @MME]<br/>[AS int/ciph @eNB]"]
        S["5G SA<br/>[NAS int/ciph @AMF]<br/>[AS int/ciph @gNB]"]
        G --> U --> L --> S
    end
    PRE["Pre-activation phase (identity branch)<br/>unprotected in ALL generations"]
    BCAST["Broadcast / selection<br/>unauthenticated in ALL generations"]
    PRE --- LAYERS
    BCAST --- LAYERS
```

*Figure 1 — Layering grows; the two outer limits never move (Table 1 rows 6–7).*

```mermaid
flowchart LR
    subgraph HOP["Integrity is hop-scoped"]
        direction LR
        UE1["UE"] -->|"AS integrity (UE↔RAN peer)"| RAN1["RAN"]
        UE1 -->|"NAS integrity (UE↔core peer)"| CORE1["Core"]
    end
    FALSE1["False cell = the RAN peer itself:<br/>no legitimate AS peer exists"]
    HOP ~~~ FALSE1
```

*Figure 2 — Why hop-scoped integrity cannot wall a false cell; only verification material (P4) and concealment (P3-SA) do.*

## 6. Cellular Technologies Involved

- **GSM:** A5 family (class-graded), no integrity.
- **UMTS:** RRC integrity/ciphering (TS 33.102/33.105).
- **LTE:** NAS/AS split (TS 33.401).
- **5G SA:** NAS/AS split with home-confirmed AKA (TS 33.501).
- **All:** broadcast channels outside protection by design (TS 36.304/38.304 selection premise).

## 7. Protocols and Interfaces

Placement table: NAS procedures in TS 24.008/24.301/24.501; RRC in TS 25.331/36.331/38.331 lineages (referenced as families; only 36.331/38.331 verified individually in this project); S1AP/NGAP relay lines for key delivery (TS 36.413/38.413). No message contents are reproduced.

## 8. Authentication and Security Mechanisms

Consolidated property table (module synthesis, specification-backed):

| Property | GSM | UMTS | LTE | 5G SA |
| --- | --- | --- | --- | --- |
| UE→network proof | Yes | Yes | Yes | Yes |
| Network→UE proof | No | Yes | Yes | Yes |
| Home-confirmed outcome | No | No | No | Yes |
| Signalling integrity | No | RRC | NAS+AS | NAS+AS |
| Presentation protection | No | No | No | SUCI (conditional) |
| Unlinkability | No | No | No | No (lifecycle-governed) |
| Broadcast authenticity | No | No | No | No |

Five columns, seven rows: the module in one artefact. The last four rows are where every honest 5G statement must live.

## 9. Attack Surface Analysis

1. **SM-1 Pre-activation surface (all generations):** identity branch (Module 03 P3).
2. **SM-2 Negotiation-policy surface:** allow-lists, null acceptance (Lesson 05 FV-4).
3. **SM-3 Context-custody surface:** NAS/AS key delivery, handover material (LA-2/NA-3).
4. **SM-4 Integrity-failure-path surface:** counters, rejects, re-establishment semantics.
5. **SM-5 Hop-scope misconception surface (analytical):** claims crediting AS/ NAS integrity with false-cell resistance.
6. **SM-6 Device-conformance surface:** UE algorithm/counter/enforcement variance (T-7).

## 10. Threat Model

- **Adversary B:** blocked by AKA/SUCI walls at P4/P3; SM-2/SM-6 do not change B's ceiling (no legitimate context negotiation exists with a false cell).
- **Adversary A:** post-activation content bounded by negotiated protection; pre-activation harvest per P3.
- **Adversary C:** SM-3 custody (compromised legitimate node holds AS keys; NAS at MME).
- **Adversaries D/E:** key stores/SBI.
- **Adversary F/T-7:** SM-6.
- **Policy adversary:** SM-2 weak configuration.
- **Assumptions under test:** allow-lists current; domain transport protection realised; failure semantics reviewed; device classes scoped.

## 11. Documented Vulnerabilities and Research

- **Standardised properties:** directionality, integrity introduction at UMTS, NAS/AS split at EPS, home confirmation at 5G (Table §8; TS families cited).
- **Cryptanalysis classes:** A5/GEA generation weaknesses and prohibitions (Lesson 01 record); UMTS/LTE/5G algorithm suites designed/completed later with public analysis processes (TS 33.105 lineage; closed-submission evaluation frameworks referenced only as existence).
- **Negotiation weaknesses:** null/legacy acceptance reported per class in device/research records (implementation-dependent).
- **Laboratory record:** LTE false-cell elicitation preceding any ciphering (the ordering demonstration). Grade: experimentally demonstrated.
- **Negative record:** no consensus that ciphering/integrity mechanisms break the false-cell model's walls (they are not the walls).

## 12. Offensive Security Research Perspective

Analytical questions only:

1. Which layer/peer does a claim attribute protection to, and is that peer legitimate in the modelled scenario?
2. Which negotiation artefacts exist per node class, and what do they permit?
3. Which failure-path semantics could mask or reveal anomalies for detection?
4. Which device classes scope UE-side claims?

## 13. Defensive Security Analysis

- Enforce modern allow-lists; prohibit null acceptance where policy allows.
- Verify NAS/AS key-delivery transport protection; harden terminating nodes.
- Review integrity-failure and reject semantics for detection telemetry value.
- Scope UE claims per device class.
- Anchor expectations in Table §8: never credit ciphering/integrity with P3/P0 protection.

## 14. Detection and Mitigation

- **Signals:** algorithm-choice distributions; integrity-failure counters; context re-establishment patterns; null/legacy mode incidence.
- **Limits:** pre-activation events are invisible to these counters (no context yet); false-cell terminations appear as failure clusters (confounded by faults).
- **Mitigation order:** allow-list/custody of keys → failure telemetry → corroborated attribution.

## 15. Research Exercise

1. Reproduce Table §8 from specifications with per-row citation families.
2. Given a mixed synthetic trace set (GSM, LTE, 5G SA), label each line's layer/context and whether integrity is applicable; mark impossible combinations explicitly.
3. Rewrite: (a) "LTE integrity stops IMSI catchers"; (b) "5G has better crypto so presentation is protected"; (c) "No ciphering means no authentication".
4. Draft a one-page Module 04 synthesis (≤300 words) using the AKA-lineage figure from Lesson 02 and Table §8, stating what changed, what did not, and the two persistent limits.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Layer attribution (fictional trace)

Synthetic trace lines: [NAS: ciphered+integrity-protected registration accept], [AS: integrity-protected RRC reconfiguration], [pre-activation: identity response in cleartext-class presentation]. Analyst labels lines 1–2 as post-activation protections and line 3 as the P3 branch with conditions recorded. **Lesson:** layer labels make the ordering claim self-evident.

### Scenario B — Miscredited integrity (fictional review)

Draft: "AS integrity prevented the false cell from learning the IMSI." Correction: no AS context exists with a false cell (no legitimate AS peer); presentation preceded any context. Re-graded to P3/path rows. **Lesson:** hop-scope misconception (SM-5) corrected by Table §8 + Figure 2.

### Scenario C — Null acceptance in policy (fictional audit)

One fictional device class and one area configuration both permit null ciphering (FV-4/SM-2, SM-6). Two findings: network allow-list (policy owner) and device class (procurement owner). No generation verdict. **Lesson:** policy surfaces per owner.

### Scenario D — Module synthesis (fictional learner output)

Short synthesis per Exercise 4 standard: directionality fixed 1999; integrity layered 3G→5G; home confirmation 5G; presentation-only protection SUCI (SA); persistent limits broadcast trust and unlinkability. **Lesson:** the module's whole claim set in five clauses.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| AS security mode | Access-stratum activation procedure (RAN peer) |
| Hop-scoped integrity | Per-peer signalling authentication (NAS vs. AS) |
| NAS security mode | Core-peer activation procedure |
| Null acceptance | Policy permitting no ciphering (class/device graded) |
| Protection scope | Which plane/layer/direction a mechanism covers |
| Security-mode procedure | Specification pattern activating negotiated protection post-AKA |

## 18. Technical Interview Questions

1. Complete Table 1's first three rows from memory for all four generations.
2. Why is integrity hop-scoped, and why does that make it structurally unable to wall a false cell?
3. Which layers negotiate algorithms in LTE/5G, and which artefacts evidence each allow-list?
4. Enumerate what neither ciphering nor integrity protects (three items with a sentence each).
5. How does home confirmation differ in kind from ciphering strength?
6. Which Module 03 achievement would a strong integrity suite on a false cell correspond to, and why is that incoherent?
7. Summarise Module 04 in one sentence stating one improvement and two persistent limits.

## 19. Knowledge Assessment

**Short answers:**

1. Which generation introduced signalling integrity?
2. Which peer terminates NAS integrity in LTE and in 5G?
3. What do GSM and GPRS generate per authentication run (bundle names)?
4. Is broadcast information integrity-protected in any generation covered?

**Applied:**

5. Classify: (a) RRC integrity failure escalation; (b) pre-activation identity response; (c) negotiated null cipher accepted; (d) home confirmation mismatch.
6. Write the 150-word synthesis paragraph for Exercise 4 for fictional Operator Fictional-01's learner file (SA/NSA/legacy paths).

**Answer-key outline:** (1) UMTS. (2) MME; AMF. (3) Triplets (GSM) / quintuplets (UMTS). (4) No (selection premise). (5) (a) SM-4 context; (b) SM-1 P3 branch; (c) SM-2 policy; (d) home-confirmation failure class (Lesson 05). (6) Per-path clauses: AKA lineage facts + Table §8 rows + persistent limits, no estate adjective.

## 20. Summary

Module 04 traced authentication from GSM's one-way triplet scheme through UMTS mutual AKA, EPS dual contexts, to 5G home-confirmed AKA. Ciphering moved from optional traffic-channel confidentiality to layered signalling + traffic protection with integrity and replay defence; algorithm negotiation remained a policy surface at every generation. What never moved: the pre-activation identity branch and broadcast trust. This module gives the course its wall vocabulary (P4 AKA, P3-SA SUCI) and its grading rules (property matrices, lanes, artefacts). Module 05 now applies it directly: rogue base station security as threat models and evidence.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.102, *3G security; Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
2. 3GPP TS 33.105, *3G Security; Cryptographic algorithm requirements* — https://www.3gpp.org/ftp/Specs/html-info/33105.htm
3. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
4. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
5. 3GPP TS 43.020, *Security related network functions* (GSM) — https://www.3gpp.org/ftp/Specs/html-info/43020.htm
6. 3GPP TS 36.331, *E-UTRA; Radio Resource Control (RRC); Protocol specification* (AS procedure lineage) — https://www.3gpp.org/ftp/Specs/html-info/36331.htm
7. 3GPP TS 38.331, *NR; Radio Resource Control (RRC); Protocol specification* (AS procedure lineage) — https://www.3gpp.org/ftp/Specs/html-info/38331.htm

**Research context**

8. Cipher/integrity cryptanalysis classes, negotiation-policy findings, and false-cell ordering demonstrations are reviewed with full, verified citations in Modules 05, 08, and 15. No constructions or parameters are reproduced in this lesson.

---
