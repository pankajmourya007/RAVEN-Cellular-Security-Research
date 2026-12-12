# Lesson 01: GSM/UMTS Radio and Signalling Protocols

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe the GSM signalling stack by planes and layers (physical, LAPDm over Um, RR/MM/CC/SS/GMM/SM Layer 3, with BSSAP/SCCP/MTP heritage toward the MSC, and Gb toward the SGSN) at block level.
2. Describe the UMTS stack (W-CDMA physical, MAC, RLC, PDCP, RRC, NAS on Uu; NBAP/FP on Iub; RANAP/SCCP/M3UA on Iu; Iur counterparts) at block level.
3. Locate security functions on each stack: GSM ciphering below L3 with no integrity; UMTS RRC integrity/ciphering above RLC/PDCP and NAS MM-layer security.
4. Explain message-class structure at property level (Layer 3 classification: RR/MM/CC and NAS mobility/session classes) without reproducing encodings.
5. Identify the signalling attack surfaces implied by the stack (pre-security L3 openings, unprotected broadcast, transport trust at Iub/Iu) and map them to earlier modules' registers.
6. State which parts of the stack are legacy (2G/3G maintenance), which are interworking-relevant today, and how a protocol-security finding is graded from specification text alone.

## 2. Introduction

GSM and UMTS protocols are the foundation layer of the whole course: every later stack (EPS NAS/RRC, 5GS NAS/RRC) is a redesign of the same functional division into radio-resource control, mobility management, and session management, carried over increasingly IP-friendly transports. Their security placement decisions — where ciphering sits in GSM, where integrity enters in UMTS, which peer terminates what — explain why the legacy columns behave as they do in every model studied so far.

This lesson reads the stacks as architecture: layers, entities, peer relations, and security function placement. Message-level content is deliberately excluded (and would be for any generation: this course analyses properties, not encodings).

## 3. Technical Background

### 3.1 GSM stack (conceptual blocks)

- **Um air interface, control plane:** physical burst/FDMA layer; LAPDm (link access, unnumbered-information-capable framing); then Layer 3 carrying:
  - **RR (Radio Resource):** channel establishment, paging, measurement handling, ciphering-mode control;
  - **MM (Mobility Management):** location updating, authentication and identity procedures, TMSI handling;
  - **CC (Call Control) / SS (Supplementary Services):** call and service procedures;
  - **GMM/SM (GPRS):** packet-domain mobility and session management over the packet path.
- **Toward the core:** BSSAP over SCCP/MTP heritage (BSC↔MSC A-interface); Gb (frame-relay/NS/L-BSSGP heritage) BSC↔SGSN for the packet domain.
- **User plane:** traffic channels carrying speech/data under A5-class ciphering when active.

General Layer-3 organisation is specified in 3GPP TS 24.007, *Mobile radio interface signalling layer 3; General Aspects* (verified index), with MM/CC detail in the TS 24.008 family and RR in the GSM RR specifications.

### 3.2 UMTS stack (conceptual blocks)

- **Uu control plane:** W-CDMA physical layer; MAC; RLC; PDCP; **RRC** (TS 25.331, *RRC; Protocol specification*); **NAS** (MM/GMM/SM/CC classes) carried in RRC direct-transfer messages.
- **Uu user plane:** MAC/RLC/PDCP carrying speech, data, and MBMS-era services.
- **RAN internal:** NodeB↔RNC over Iub using NBAP (node control) and FP (frame protocol for user data) over transport.
- **Toward core:** RANAP over SCCP/M3UA on Iu-CS/Iu-PS; Iur carries RNSAP and FP counterparts.

### 3.3 Security placement (the decisive architectural reading)

- **GSM:** ciphering is a physical/link-layer stream applied to bursts under A5 classes after the authentication exchange; **no integrity** mechanism exists for L3 signalling. Identity procedures (MM class) run before ciphering activation.
- **UMTS:** RRC integrity (IK-based MAC-I on signalling PDUs) and ciphering (CK-based) are activated by the RRC security-mode procedure after core-driven AKA; NAS security is handled inside the NAS MM layer. This creates the first cellular *signalling integrity* context (Module 04 Lesson 02 property).
- **Peer termination:** GSM has no authenticated peer concept at L3 toward the network; UMTS integrity terminates UE↔RNC (AS) with NAS carried inside it.

### 3.4 Message-class structure at property level

| Layer | GSM classes | UMTS classes |
| --- | --- | --- |
| Radio-resource control | RR | RRC |
| Mobility management | MM (CS) / GMM (PS) | MM / GMM (NAS) |
| Call/session control | CC / SS / SM | CC / SS / SM |
| Direct transfer | n/a | RRC direct transfer carrying NAS |
| Link/transport toward core | BSSAP/SCCP/MTP; Gb | RANAP/SCCP/M3UA |

This table is the complete structural statement; no message types or fields are reproduced.

## 4. Architecture and Internal Working

### 4.1 Peer relations

- **GSM:** UE's L3 peers are the MSC/VLR (MM/CC via BSSAP relay) and SGSN (GMM/SM). The BTS/BSC terminate LAPDm/burst layers and relay L3; they hold no subscriber authentication role (Module 01 Lesson 03).
- **UMTS:** RRC peers are UE↔RNC; NAS peers are UE↔MSC/SGSN, carried transparently inside RRC direct transfer. Integrity terminates at the RNC, which is why a false NodeB cannot present valid network integrity to the UE (Module 04 Lesson 06 hop-scope argument).

### 4.2 Procedure placement (property level)

- Identity procedures live in MM/GMM classes (permanent/temporary identity request-response) at P3 of the phase model.
- Authentication lives in MM/GMM classes executed with core-generated material at P4.
- Ciphering/integrity activation follows in RR/RRC security-mode procedures.
- Session/call setup in CC/SM afterwards (P5).

The ordering (identity → authentication → security mode) is visible directly in the class structure, which is why this lesson is prerequisite to Module 03's phase model rather than a repetition of it.

### 4.3 Transport trust

Iub/Iu and Abis/A use operator-domain transport with peer authentication as a deployment property (Module 05 Lesson 05 assurance domains). The UE sees only the Uu/Um boundary; core-facing transport trust is invisible to it and irrelevant to TB-1 presentation (Lesson 05 of Module 05 orthogonality).

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph GSMU["GSM (2G)"]
        direction TB
        G1["UE L3: RR | MM | CC | GMM/SM"]
        G2["LAPDm / physical (Um)"]
        G3["BTS/BSC relay: BSSAP / SCCP / MTP heritage; Gb to SGSN"]
        G4["MSC/VLR (MM/CC peer); SGSN (GMM/SM peer); HLR home"]
        G1 --> G2 --> G3 --> G4
    end
    subgraph UMTS["UMTS (3G)"]
        direction TB
        U1["UE: RRC + NAS (MM/GMM/SM/CC)"]
        U2["Uu: PHY/MAC/RLC/PDCP"]
        U3["RNC: RRC peer; Iub (NBAP/FP); Iu (RANAP/SCCP/M3UA)"]
        U4["MSC/SGSN NAS peers; HLR home"]
        U1 --> U2 --> U3 --> U4
    end
    GSMU ~~~ UMTS
```

*Figure 1 — Stack and peer overview (blocks only). Security placement: GSM ciphering at burst stream (no L3 integrity); UMTS integrity/ciphering at RRC with NAS inside.*

```mermaid
flowchart TB
    P3["P3 identity procedures<br/>(MM/GMM class)"] --> P4["P4 authentication<br/>(core-generated material)"]
    P4 --> SM["Security-mode procedures<br/>(RR: ciphering setting; RRC: integrity+ciphering)"]
    SM --> P5["P5 session/call services<br/>(CC/SM)"]
    NOTE["Ordering visible directly in the<br/>Layer-3 class structure"]
    P5 ~~~ NOTE
```

*Figure 2 — Layer-3 class ordering mirroring the phase model.*

## 6. Cellular Technologies Involved

- GSM/GERAN and UMTS/UTRAN legacy stacks (maintained, interoperating columns).
- Interworking to EPS/5GS via NAS procedures carried over LTE/NR (Modules 01/04/06 Lesson 02+).
- Transport: TDM/ATM-era and IP/SIGTRAN realisations of the core-facing links (deployment-dependent).
- USIM/SIM applications (Module 02) hosting the identity and AKA functions the MM/GMM classes invoke.

## 7. Protocols and Interfaces

Normative anchors (verified): TS 24.007 (Layer-3 general aspects); TS 24.008 (Layer-3 core-network protocols; verified earlier); TS 25.331 (RRC); TS 25.401 (UTRAN architecture); TS 24.301/TS 24.501 for later generation counterparts (verified earlier). Iub/Iu user-plane protocols (FP, RANAP) are named as blocks only with architecture context from TS 25.401; no message detail is given. Full interface maps: Module 01 Lesson 05.

## 8. Authentication and Security Mechanisms

- **GSM:** one-way authentication in MM (Lesson 01 of Module 04); ciphering mode setting in RR; no integrity. NAS-class identity procedures precede both.
- **UMTS:** mutual AKA in MM/GMM; RRC security-mode establishing IK-based integrity and CK-based ciphering; NAS security inside MM.
- **Peer implications:** GSM has no authenticated L3 network peer; UMTS integrity is RRC(AS)-scoped with hop model as Module 04 Lesson 06 states.
- **What the protocols do not provide:** broadcast authenticity, presentation concealment, or protection of pre-security-mode messages (the persistent limits).

## 9. Attack Surface Analysis

Protocol-structural surfaces (register-linked; no procedures):

1. **PS-1 Pre-security L3 openings (GSM/UMTS):** identity and authentication messages before ciphering/integrity activation (Module 03 P2–P3). GSM: unprotected by any integrity; UMTS: integrity begins at security mode.
2. **PS-2 Broadcast/BCCH-BCH information:** unauthenticated selection data (Module 05 Lesson 04).
3. **PS-3 Downgrade/interworking transitions:** GERAN↔UTRAN mobility and legacy admission (Module 05 Lesson 03).
4. **PS-4 Transport trust (Iub/Iu/Abis/A):** assurance-domain question (Module 05 Lesson 05).
5. **PS-5 Implementation defects (UE/network stack):** conformance variance, memory-safety class historically reported in protocol-stack research (implementation-dependent, per vendor).
6. **PS-6 Legacy cipher/algorithm classes:** Module 04 Lesson 01 rows.

## 10. Threat Model

- **Adversary B (false cell):** exploits PS-1/PS-2 within the phase model; ceilings per Module 03 (GSM wall-less; UMTS P4-walled with conditional P3).
- **Adversary A (passive):** harvests pre-security L3 classes and broadcast.
- **Adversary C:** exploits transport/peer assurance (PS-4) at Iub/Iu-class links, and RNC-terminated AS key custody.
- **Adversaries D/E:** core-side MAP/serving paths and subscriber stores (Module 01/04 lanes).
- **Adversary F/T-7:** UE-side stack behaviour and conformance (PS-5).
- **Assumptions under test:** legacy admission scope; transport profiles realised; security-mode enforcement; device classes scoped; old message classes not re-enabled by configuration.

## 11. Documented Vulnerabilities and Research

- **Standardised:** GSM no-integrity/one-way; UMTS RRC integrity introduction; class ordering (TS 24.007/24.008/25.331/33.102 anchors).
- **Demonstrated (lab/field class):** GSM identity/session exposure compositions; UMTS presentation conditions; passive signalling studies. (Module 15 record.)
- **Implementation classes:** stack defects (memory-safety/state-machine classes) historically reported in protocol-stack research across vendors; per-vendor grading only (no generation verdict).
- **Negative record:** no consensus bypass of UMTS mutual verification via stack-level forgery without device defect.

## 12. Offensive Security Research Perspective

Analytical questions only:

1. Which L3 class owns the target procedure, and which peer terminates it?
2. Which security-mode boundary separates protected from unprotected phases?
3. Which transport boundary carries the claim (TB-1 vs TB-2/3)?
4. Which device/vendor class evidence exists?

## 13. Defensive Security Analysis

- Legacy-admission restriction and per-population scope.
- Transport/peer assurance at RAN–core links (Module 05 Lesson 05).
- Security-mode enforcement audits; integrity-failure telemetry.
- Device-class conformance scoping; stack update discipline.
- Algorithm-class allow-lists (Module 04 Lesson 01).

## 14. Detection and Mitigation

- **Signals:** identity-procedure rates pre-security, integrity-failure counters (UMTS), RAT-transition volumes, transport-association anomalies.
- **Limits:** pre-security exchanges are unprotected by design; false-cell terminations are expected and quiet; corroboration per Module 03 Lesson 05.
- **Mitigation order:** legacy admission/path closure → presentation conditions → transport assurance → telemetry.

## 15. Research Exercise

1. From TS 24.007/24.008 structure, list the L3 classes and their peers for GSM and UMTS in one table (blocks only).
2. For each PS-1…PS-6 surface, write the attacker's lane, defender's owner, and one evidence source.
3. Explain, from the stack placement, why UMTS integrity cannot be presented by a false NodeB (hop termination argument).
4. Rewrite three claims with stack attribution: "GSM messages are encrypted"; "3G is secure because of integrity"; "the core trust boundary starts at the UE".

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only).

### Scenario A — Class ordering observed

A synthetic trace shows identity exchange before authentication before ciphering mode. Analyst maps to PS-1 and the P2–P4 model; no adversary inferred without anchoring evidence. **Lesson:** stack order is the baseline, not an anomaly.

### Scenario B — Integrity scope

A false NodeB attempt terminates where network tokens cannot be produced; report states UMTS wall, not "stack bypass". **Lesson:** hop-scope argument.

### Scenario C — Transport finding separately filed

Expired certificate on an Iub link: C-lane assurance finding, no TB-1 implication. **Lesson:** boundary separation.

### Scenario D — Device class variance

Two modem classes differ in handling of unprotected messages before security mode (fictional conformance result): per-class finding, no generation claim. **Lesson:** F/T-7 scoping.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| BSSAP / RANAP | Core-facing signalling protocols (relay roles) in 2G / 3G |
| Direct transfer | RRC carrying NAS transparently (UMTS) |
| LAPDm | GSM link-layer protocol over Um |
| M3UA / SCCP / MTP | SS7-heritage transport stack layers |
| NAS classes | MM/GMM/SM/CC Layer-3 classes (UE↔core peers) |
| NBAP / FP | NodeB Application Part / Frame Protocol (Iub) |
| RR / RRC | Radio-resource control classes in GSM / UMTS |

## 18. Technical Interview Questions

1. Draw the GSM and UMTS control-plane stacks at block level, marking security functions.
2. Which peer terminates UMTS RRC integrity, and what does that imply for false-NodeB models?
3. Where do identity procedures sit in the L3 class ordering, and why does that matter?
4. What is BSSAP/RANAP's role, and why can't it provide UE-side protection?
5. Map PS-1…PS-6 to earlier registers (ID/DG/RA surfaces).
6. How do you grade a stack implementation defect without a generation-wide claim?
7. Which TS anchors general Layer-3 structure, and which anchors UMTS RRC?

## 19. Knowledge Assessment

**Short answers:**

1. Name the L3 classes for GSM CS and PS domains.
2. Which procedure activates UMTS integrity?
3. Which TS specifies UMTS RRC?
4. Does GSM L3 signalling have integrity protection?

**Applied:**

5. Classify: (a) identity response pre-ciphering; (b) RRC integrity failure; (c) Iub transport exposure; (d) broadcast parameter mismatch.
6. Write the one-paragraph stack-placement justification for why "3G integrity" does not imply "3G selection authenticity".

**Answer-key outline:** (1) RR/MM/CC; GMM/SM. (2) RRC security-mode. (3) TS 25.331. (4) No. (5) (a) PS-1; (b) post-activation integrity; (c) PS-4; (d) PS-2. (6) Integrity protects RRC after activation between UE and RNC; broadcast and pre-activation messages lie outside it (selection premise).

## 20. Summary

GSM and UMTS protocol stacks organise the same functional classes with a decisive security difference: GSM protects (optionally) traffic without L3 integrity or network proof; UMTS introduces RRC integrity/ciphering with NAS carried inside. Class ordering (identity → authentication → security mode) is visible in the stack and is the source of Module 03's phase model. Transport assurance at Iub/Iu and device-stack conformance are separate, owner-separated surfaces. Lesson 02 now applies this to LTE's NAS/RRC split in full.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.007, *Mobile radio interface signalling layer 3; General Aspects* (Release 1999 onward) — https://www.3gpp.org/ftp/Specs/html-info/24007.htm
2. 3GPP TS 24.008, *Mobile radio interface Layer 3 specification; Core network protocols; Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24008.htm
3. 3GPP TS 25.331, *Radio Resource Control (RRC); Protocol specification* (Release 1999 onward) — https://www.3gpp.org/ftp/Specs/html-info/25331.htm
4. 3GPP TS 25.401, *UTRAN overall description* — https://www.3gpp.org/ftp/Specs/html-info/25401.htm
5. 3GPP TS 33.102, *3G security; Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
6. 3GPP TS 43.020, *Security related network functions* (GSM) — https://www.3gpp.org/ftp/Specs/html-info/43020.htm

**Research context**

7. GSM/UMTS stack-implementation research and signalling-security literature are reviewed with full, verified citations in Modules 08 and 15. No product-specific finding is asserted here.

---
