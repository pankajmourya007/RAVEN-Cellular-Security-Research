# Lesson 03: The Radio Access Network — BTS/BSC, NodeB/RNC, eNodeB, gNodeB

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe the internal division of labour in each Radio Access Network (RAN) architecture: GSM Base Transceiver Station (BTS) and Base Station Controller (BSC), UMTS NodeB and Radio Network Controller (RNC), LTE eNodeB, and NR gNodeB including the Centralised Unit / Distributed Unit (CU/DU) split.
2. State, for each RAN component, its purpose, communication interfaces, trust relationships, authentication mechanisms, security assumptions, exposed attack surfaces, documented weaknesses, relationship to International Mobile Subscriber Identity (IMSI) catcher technology, and defensive controls.
3. Explain why hierarchical RAN (2G/3G) and flattened RAN (4G/5G) present different false-cell and infrastructure-compromise implications.
4. Explain what a cell is, how broadcast system information identifies a cell and operator, and why that broadcast information is the first identity-related surface a User Equipment (UE) encounters.
5. Distinguish RAN-internal compromise from rogue base station impersonation as separate threat classes.

## 2. Introduction

The Radio Access Network is the part of a cellular system that talks to the UE over the air. Everything an IMSI catcher does, it does by occupying — conceptually and in threat models — the role of a RAN base station. Understanding RAN internal structure is therefore not background colour; it determines what a false cell must imitate, what a legitimate cell can prove about itself, and what the core behind the RAN assumes about the node relaying signalling to it.

Lesson 02 gave the generational map. This lesson zooms into the RAN alone. Lesson 04 treats the core, Lesson 05 the interfaces between them, and Lesson 06 cell selection and broadcast information in procedural depth.

## 3. Technical Background

### 3.1 Cells, carriers, and sectors

A **cell** is the coverage area served by one logical base-station entity on one carrier (frequency assignment). A single physical site typically hosts several cells: different carriers, different sectors (directional antenna arrangements commonly described as 120-degree sectors), and often multiple radio-access technologies (multi-RAT sites). The UE does not initially know site geography; it discovers cells by scanning carriers, synchronising to broadcast channels, and reading system information that identifies the cell and the operator.

Three identity layers must be kept apart at the RAN:

- **Operator identity** in broadcast information (Mobile Country Code (MCC) and Mobile Network Code (MNC) forming the Public Land Mobile Network (PLMN) identity) tells the UE which network the cell claims to belong to.
- **Cell identity** (for example Cell Identity within a Tracking Area in LTE, or the NR Cell Identity (NCI)) locates the cell within that operator's plan.
- **Subscriber identity** (International Mobile Subscriber Identity (IMSI) in 2G/3G/4G, Subscription Permanent Identifier (SUPI) in 5G, and their temporary/concealed forms) identifies the subscription, and is handled between UE and core — relayed, but not originated, by the RAN.

Confusing the first two (network/cell identity, broadcast in the clear to any listener) with the third (subscriber identity, the protected asset) is the most common beginner error in this field. IMSI catcher research is about the third; false-cell attraction exploits the first two.

### 3.2 Why RAN structure changed

Early RANs centralised intelligence for economic and technical reasons: BTS hardware was comparatively simple and expensive to make fully autonomous, backhaul transmission was costly, and handover and power control benefited from a controller view across many cells. The BSC (GSM) and RNC (UMTS) were therefore substantial nodes concentrating many base stations.

LTE removed the controller tier. The eNodeB became a complete base station — radio, Radio Resource Control (RRC), and the termination of S1 toward the core — both because processing cheapened and because flattening reduced latency and handover signalling. NR/gNodeB followed the flat model and then, in standardised options, reintroduced a *logical* split (CU/DU over the F1 interface, and Radio Units (RU) over Open Fronthaul in Open RAN deployments) for virtualisation and pooling reasons. The security consequence is examined in Section 9: the trusted edge node became larger, more software-rich, and more valuable as a target, while remaining physically and topologically exposed.

## 4. Architecture and Internal Working

### 4.1 2G GSM: BTS and BSC

**Purpose.** The BTS terminates the Um air interface for one or more cells: it modulates/demodulates, powers and manages transceivers (TRXs), and reports measurements. The BSC controls a group of BTSs: radio-resource allocation, handover decisions within its domain, power-control commands, and concentration of traffic/signalling toward the Mobile Switching Centre (MSC) over the A interface.

**Interfaces.** Um (UE–BTS, air); Abis (BTS–BSC, typically TDM or packet transport within the operator domain); A (BSC–MSC, circuit-switched core); plus operations and maintenance (O&M) paths. Cell broadcast and location-area information are delivered on Um broadcast channels.

**Internal working.** The UE synchronises to a BTS broadcast control channel, reads the Broadcast Control Channel (BCCH) system information identifying the PLMN and Location Area, and initiates location updating or call establishment via Random Access Channel (RACH) and signalling channels. The BSC relays signalling to the MSC; in GSM the MSC/VLR decides whether the Temporary Mobile Subscriber Identity (TMSI) suffices or the IMSI must be requested (Module 02). Ciphering, when used, is applied on Um after authentication; the BTS/BSC tier itself performs no subscriber authentication — that is a core/SIM function.

**Trust and authentication.** BTS and BSC sit inside the operator domain and are trusted by construction: the MSC trusts BSC-relayed signalling, and the UE has no specified means to authenticate the BTS at all. RAN-internal links (Abis/A) historically relied on physical/operator transport protection rather than cryptographic peer authentication. There is no RAN-layer network authentication toward the UE in GSM.

**Relationship to IMSI catcher technology.** A false GSM cell imitates the BTS/BSC-facing behaviour on Um: it broadcasts a plausible BCCH and handles the opening signalling exchanges. Because GSM specifies one-way authentication (network authenticates UE; UE does not authenticate network) and no integrity protection, the UE-side checks that would expose an imitation are largely absent as specified. This is the classic, best-documented operating concept (treated at threat-model level in Module 03/05; no procedures are given).

**Defensive controls.** Operator-side: protect backhaul/Abis/A transport, monitor for anomalous cells and signalling patterns (Module 10), and progressively retire or restrict GSM admission (Lesson 02, Section 13). UE-side: modem policy on GSM acceptance and ciphering requirements, where the device platform supports it.

### 4.2 3G UMTS: NodeB and RNC

**Purpose.** The NodeB is the UMTS base station terminating the Uu air interface (W-CDMA). The RNC concentrates many NodeBs, controls radio resources, manages soft-handover combining (a UMTS feature in which the UE communicates with several NodeBs simultaneously), and connects to the core over the Iub (NodeB–RNC) and Iu interfaces (RNC–MSC for circuit-switched, RNC–SGSN for packet-switched). The architecture description is specified in 3GPP TS 25.401, *UTRAN overall description*.

**Interfaces.** Uu (air); Iub (NodeB–RNC); Iur (RNC–RNC, for inter-RNC handover); Iu-CS/Iu-PS (RNC–core); UTRAN O&M interfaces.

**Internal working.** As in GSM, the RNC acts as radio controller and signalling concentrator. The security advance over GSM sits above the RAN tier: UMTS Authentication and Key Agreement (AKA) is mutual, executed between USIM and the home network, and RRC signalling integrity protection begins from 3G. The RNC receives/relays security parameters from the core; it does not hold the subscriber's long-term key.

**Trust and authentication.** NodeB/RNC links are operator-trusted transport, as in GSM. The UE authenticates the network via AKA tokens — but only once AKA runs, which is after initial access. Broadcast system information on Uu remains unauthenticated in the sense relevant to false-cell attraction: a cell's claimed identity is accepted for camping/selection purposes before AKA can vouch for anything.

**Relationship to IMSI catcher technology.** A false UMTS cell can attract camping and participate in pre-AKA exchanges, but cannot complete a genuine mutual AKA without valid authentication material from the home network. The residual identity surface is the specified possibility of requesting the IMSI in cleartext when a valid TMSI is unavailable, plus fallback paths to GSM. Research claims must separate "attracted the UE" from "completed authentication" and from "learned the permanent identity" — three different adversary achievements.

**Defensive controls.** As for GSM, with the addition that integrity-protected RRC and mutual AKA, correctly enforced, raise the cost of active impersonation beyond the initial exchange. Fallback restriction remains architecturally decisive.

### 4.3 4G LTE: eNodeB (E-UTRAN)

**Purpose.** The eNodeB is the sole E-UTRAN base-station node: it terminates Uu (LTE air interface), executes RRC, performs radio-resource management and handover preparation, and connects directly to the Evolved Packet Core (EPC) over S1 and to peer eNodeBs over X2. There is no BSC/RNC tier. The architecture is described in 3GPP TS 36.300, *E-UTRA and E-UTRAN Overall description; Stage 2*, and TS 36.401, *E-UTRAN Architecture description*.

**Interfaces.** Uu (air); S1-MME (eNodeB–MME, control plane, SCTP-based); S1-U (eNodeB–SGW, GTP-U user plane); X2 (eNodeB–eNodeB, handover and coordination); O&M/management.

**Internal working.** The eNodeB terminates Access Stratum (AS) security (RRC integrity/ciphering with keys derived from the EPS security context delivered by the MME). NAS signalling (registration/attach, authentication, security mode, GUTI allocation) passes transparently between UE and MME over S1-MME; initial attach procedures may require the network to learn the IMSI when no valid GUTI is presented (Module 02/04). The eNodeB is thus a *security participant* (AS keys) but not the *authentication authority* (MME/HSS run EPS-AKA).

**Trust and authentication.** Mutual EPS-AKA between UE and MME/HSS. The eNodeB must be authenticated to the core by transport/network-domain mechanisms (deployment-dependent: IPsec profiles and configuration are the usual controls), because the MME issues AS key material into the S1 relationship. A high-value edge node with core-issued keys is precisely why eNodeB compromise is an infrastructure threat distinct from false-cell impersonation.

**Relationship to IMSI catcher technology.** Published laboratory research (mid-2010s onward; full record in Module 15) demonstrated false-eNodeB elicitation of the cleartext IMSI during initial attach under defined conditions: the false cell need not complete EPS-AKA to provoke the identity-disclosure step that precedes it. This finding is what makes LTE a continuing research subject despite mutual authentication — it separates "cannot impersonate the network" from "cannot cause identity disclosure". No procedures are described in this course.

**Defensive controls.** Correct S1 transport protection and eNodeB hardening; MME policy minimising unnecessary permanent-identity requests and disciplining GUTI allocation; device policy on initial-attach behaviour is largely constrained by specification, so network configuration and (in 5G) concealment carry the mitigation load.

### 4.4 5G NR: gNodeB and NG-RAN, including CU/DU split

**Purpose.** The gNodeB is the NR base station of the NG-RAN, connecting to the 5G Core (5GC) over NG (N2 control to the Access and Mobility Management Function (AMF); N3 user plane to the User Plane Function (UPF)) and to peer gNodeBs over Xn. Architecture descriptions: 3GPP TS 38.300, *NR and NG-RAN Overall description; Stage 2*, and TS 38.401, *NG-RAN Architecture description*.

**Internal working and logical split.** A gNodeB may be implemented monolithically or split into:

- **gNB-CU (Centralised Unit):** hosts RRC and, in the CU-CP/CU-UP refinement, PDCP control/user-plane functions; connects northbound over NG.
- **gNB-DU (Distributed Unit):** hosts RLC/MAC and physical-layer-adjacent functions; connects to the CU over F1 (F1-C/F1-U).
- **RU (Radio Unit)** in further disaggregated/Open RAN deployments, below the DU over fronthaul.

The split is a deployment/virtualisation choice, not a change to the UE-facing security model: RRC security terminates in the CU (RRC in CU-CP), NAS passes transparently to the AMF, and initial registration uses SUCI-concealed SUPI in 5G Standalone (SA) (Module 02/14).

**Trust and authentication.** 5G AKA mutual authentication (UE–AUSF/UDM via AMF). NG transport between gNodeB and core should be protected per operator domain-security policy; the CU/DU and fronthaul interfaces inside a site/operator domain inherit the trust assumptions of that domain, which virtualisation and Open RAN make more complex (Module 14). Broadcast system information (SSB, SIB1) remains the unauthenticated entry point for cell selection, as in earlier generations.

**Relationship to IMSI catcher technology.** In SA, a false gNodeB acting alone cannot elicit the cleartext SUPI, because the UE transmits SUCI; de-concealment requires the home network private key held in UDM. Residual false-cell research questions concern downgrade/interworking (NSA anchoring to LTE/EPC; fallback to earlier RATs), implementation defects in SUCI handling, and temporary-identity/linkability issues — each graded separately in Modules 08/14. In NSA, NR radio with an LTE/EPC anchor inherits LTE identity handling (Lesson 02, Section 4.5).

**Defensive controls.** Correct SUCI provisioning (home network public key on USIM); protected NG/F1/fronthaul transport; CU/DU platform hardening in virtualised deployments; generational-admission policy controlling fallback.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph GSM["2G GSM — hierarchical"]
        direction LR
        MS1["UE (MS)"] --> BTS["BTS"]
        BTS --> BSC["BSC"]
        BSC --> MSC1["MSC / VLR<br/>HLR (home)"]
    end
    subgraph UMTS["3G UMTS — hierarchical"]
        direction LR
        UE2["UE"] --> NB["NodeB"]
        NB --> RNC["RNC"]
        RNC --> CORE2["MSC / SGSN<br/>HLR (home)"]
    end
    subgraph LTE["4G LTE — flattened"]
        direction LR
        UE3["UE"] --> ENB["eNodeB"]
        ENB -->|"S1-MME / S1-U"| EPC["MME, SGW, PGW<br/>HSS (home)"]
        ENB -.->|"X2"| PENB["peer eNodeB"]
    end
    subgraph NR["5G NG-RAN — flattened, splittable"]
        direction LR
        UE4["UE"] --> GNB["gNodeB<br/>(gNB-CU + gNB-DU)"]
        GNB -->|"N2 / N3 (NG)"| C5["AMF, SMF, UPF<br/>UDM/AUSF (home)"]
        GNB -.->|"Xn"| PGNB["peer gNodeB"]
    end
    GSM ~~~ UMTS
    UMTS ~~~ LTE
    LTE ~~~ NR
```

*Figure 1 — RAN evolution: controller tiers (BSC/RNC) disappear in LTE; NR retains the flat model with an optional CU/DU logical split for virtualisation.*

```mermaid
flowchart TB
    subgraph SITE["One site, many cells (logical view)"]
        C1["Cell A — carrier 1<br/>sector 1<br/>PLMN + Cell ID broadcast"]
        C2["Cell B — carrier 1<br/>sector 2"]
        C3["Cell C — carrier 2 / other RAT"]
    end
    UE["UE scans, synchronises,<br/>reads system information"]
    UE -->|"camp on suitable cell"| C1
    C1 -->|"broadcast: PLMN, TA/LA, cell params<br/>(unauthenticated for selection)"| UE
    UE -->|"initial access signalling<br/>(identity handling per generation)"| C1
```

*Figure 2 — Cells and broadcast identity. Broadcast PLMN/cell information guides selection but, in every generation studied here, is not by itself proof of legitimate network operation.*

## 6. Cellular Technologies Involved

- **2G GSM:** TDMA/FDMA air interface; narrowband control channels carrying BCCH system information; Location Area (LA) mobility granularity.
- **3G UMTS:** W-CDMA; soft handover via RNC combining; broadcast on BCH; Routing Area (RA) for packet domain.
- **4G LTE:** OFDMA downlink / SC-FDMA uplink; always-on cell-specific reference signals and Master Information Block (MIB) / System Information Block (SIB) broadcast; Tracking Area (TA) granularity; connected-mode RRC state machine with idle-mode camping.
- **5G NR:** OFDM with flexible numerology and bandwidth parts; synchronisation signal blocks (SSB) for discovery; SIB1 broadcast; Registration Area (RA) mobility granularity in SA.

For identity research, the common thread is procedural, not physical: **discovery and camping precede AKA in every generation**, and broadcast information is the first thing a false cell imitates.

## 7. Protocols and Interfaces

| Interface | Between | Security posture (research level) |
| --- | --- | --- |
| Um | UE ↔ BTS (GSM) | Ciphering optional/weak historically; no integrity; no network authentication of UE side |
| Abis / A | BTS–BSC / BSC–MSC | Operator transport; cryptographic peer protection deployment-dependent |
| Uu | UE ↔ NodeB/eNodeB/gNodeB | RRC integrity/ciphering after security activation (3G onward); initial messages unprotected |
| Iub / Iur / Iu | UMTS RAN internal / to core | Operator transport trust; core-delivered security parameters |
| S1-MME / S1-U / X2 | eNodeB ↔ MME/SGW, eNodeB ↔ eNodeB | SCTP/GTP-U over IP transport; IPsec/domain protection deployment-dependent |
| NG (N2/N3), Xn, F1 | gNodeB ↔ AMF/UPF, peer, CU–DU | IP transport; protection per domain policy; CU-internal split assumes trusted site/domain |

Detailed protocol security (NAS, RRC, NGAP, GTP, Diameter, SBI) is Module 06. Lesson 05 of this module maps these interfaces to trust boundaries systematically.

## 8. Authentication and Security Mechanisms

The RAN's role in authentication is *participant and relay*, never *authority*:

- **Long-term keys and AKA authority** reside in USIM and the home network (HLR/HSS/UDM-AUSF). No base station or controller holds the subscriber's permanent secret.
- **Serving-side security contexts** are delivered into the RAN: the core supplies AS key material so the RNC/eNodeB/gNodeB-CU can integrity-protect and cipher RRC (and, per generation/configuration, user plane). Compromise of a legitimate base station therefore yields session keys for attached UEs, not reusable subscriber credentials — an important impact boundary.
- **GSM exception in assurance:** with one-way authentication and optional ciphering, the RAN-delivered context offered the UE no proof of network identity. From UMTS onward, AKA tokens let the UE verify that the *authentication exchange* was produced with home-network material; they do not authenticate broadcast cell information.
- **5G relocation of trust:** in SA, RRC terminates at gNB-CU-CP, NAS at the AMF, and authentication authority at AUSF/UDM; SUPI de-concealment is home-only. A false gNodeB without core anchoring cannot obtain de-concealed SUPI from the UE's SUCI.

## 9. Attack Surface Analysis

Two distinct RAN surfaces must never be merged in analysis:

**Surface R1 — Radio-edge impersonation (the IMSI-catcher surface).** Broadcast-driven camping and pre-AKA signalling on Um/Uu. Behaviours are generation-specific: widest in GSM (no network authentication; cleartext IMSI conditions); conditional in LTE (identity disclosure preceding AKA completion); largely closed for permanent identity in 5G SA by SUCI, subject to downgrade and implementation correctness. Treated at architectural/threat-model level in Modules 03/05/08.

**Surface R2 — RAN infrastructure compromise.** A legitimate BTS/BSC, NodeB/RNC, eNodeB, or gNodeB (or its CU/DU/RU components, O&M systems, and transport) is itself compromised or misconfigured. Consequences include session-key exposure for attached UEs, signalling manipulation toward the core, and use as a trusted platform. Flattening and virtualisation enlarge R2: a modern eNodeB/gNodeB is a software-rich, IP-connected node, and CU/DU disaggregation multiplies interfaces (NG, F1, fronthaul, O&M) whose protection is deployment-dependent.

Secondary surfaces: O&M/management plane access to RAN nodes; GNSS/timing dependence for synchronisation (relevant to detection baselines, Module 10); physical site security. Each is an infrastructure-research topic (Module 08, Lesson 04), not an IMSI-catcher mechanism.

## 10. Threat Model

Instantiating the course model (Lesson 01, Section 10) at the RAN:

- **Asset:** permanent subscriber identity and linkability; confidentiality/integrity of signalling and traffic after security activation; integrity of core signalling relayed through the RAN.
- **Adversary A — passive radio observer:** listens to broadcast and cleartext procedures. Defeated for permanent identity only by concealment (5G SA) plus temporary-identity discipline; strongest against GSM, conditional against LTE initial attach.
- **Adversary B — false-cell operator (IMSI-catcher class):** presents broadcast information and pre-AKA behaviour without valid core anchoring. Achievements must be decomposed: (i) attracting camping, (ii) eliciting an identity-bearing response, (iii) sustaining a connection, (iv) completing mutual AKA. Generations differ sharply on which steps are possible as specified: GSM permits (i)–(ii) and historically weak (iii); LTE research demonstrated (ii) without (iv); 5G SA blocks cleartext (ii) by SUCI design.
- **Adversary C — RAN infrastructure intruder:** compromises legitimate RAN nodes/transport/management. Different prerequisites (network access, credentials, platform vulnerabilities), different impact (session keys, trusted signalling injection). Conflating B and C inflates false-cell claims and misdirects defences.
- **Assumptions under test:** whether broadcast information can be trusted for selection (it cannot, beyond selection); whether the serving node will request permanent identity unnecessarily; whether fallback re-opens closed surfaces.

## 11. Documented Vulnerabilities and Research

- **GSM specified properties** (one-way authentication, no integrity, cleartext IMSI conditions, optional/weak A5 ciphering): standardised behaviour, experimentally demonstrated in laboratory and field research over two decades. Grade: standardised + experimentally demonstrated.
- **UMTS:** mutual AKA and RRC integrity as specified closed unauthenticated-network impersonation of the AKA exchange; cleartext IMSI request conditions and GSM fallback remained deployment-sensitive. Grade: standardised capability; exposure implementation-dependent.
- **LTE:** false-base-station elicitation of cleartext IMSI at initial attach demonstrated in published research (mid-2010s onward); subsequent work studied conditions, prevalence factors, and mitigations. Grade: experimentally demonstrated (laboratory); real-world prevalence implementation-dependent. Full citations: Module 15, Lesson 03.
- **5G SA:** SUCI specified; no published consensus finding of trivial cleartext SUPI elicitation from a correctly provisioned SA deployment. Research addresses provisioning errors, null-scheme and downgrade paths, and linkability. Grade: standardised capability; residual exposure implementation-dependent. Module 14.
- **RAN transport/management hardening** (S1/NG/F1 protection, O&M access control): documented configuration-risk area in operator/vendor security guidance; findings are per-deployment, not per-generation. Grade: implementation-dependent.

## 12. Offensive Security Research Perspective

No offensive procedure is described. The analytical perspective taught here:

1. From the Stage-2 RAN specification (TS 25.401 UTRAN; TS 36.300/TS 36.401 E-UTRAN; TS 38.300/TS 38.401 NG-RAN), extract the exact pre-AKA message sequence and every condition under which the network side may request a permanent identity.
2. Decompose any claim into achievements (i)–(iv) of Section 10 and grade each separately; "the UE camped on a false cell" is not evidence that "the permanent identity was learned" or that "authentication was bypassed".
3. Identify the RAN generation, core anchoring (EPC vs 5GC), and admitted fallback of the deployment under study before asserting exposure; classify NSA separately from SA.
4. Express adversary prerequisites abstractly (control of a radio environment the UE can camp on, absence of core anchoring credentials, conditions X/Y from the specification) so that detection (Module 10) and configuration (Module 12) work can proceed without operational detail.

## 13. Defensive Security Analysis

- **Remove the surface:** 5G SA SUCI with correct provisioning; disciplined temporary-identity allocation in the serving core; generational-admission policy limiting GSM (and, where applicable, legacy) camping/fallback. These are specification/configuration defences and outrank all others.
- **Serve-side restraint:** RAN relays NAS transparently; the defensive decision — whether to request permanent identity — belongs to core policy (MSC/MME/AMF configurations and vendor implementations). Researchers audit that policy, not merely the radio.
- **Harden the legitimate RAN (Surface R2):** authenticated/encrypted backhaul and inter-node transport (Abis/A, Iub/Iu, S1, NG, Xn, F1, fronthaul) per domain-security policy; O&M access control, patching, and platform hardening proportionate to flattened/virtualised nodes; site physical security. In Open RAN, additional interface security applies (Module 14).
- **Device-side policy:** modem/baseband restrictions on acceptable generations and ciphering where platform policy permits; users cannot be expected to compensate for network-side identity-request behaviour.
- **Detect residual anomalies:** cell-parameter, broadcast, and registration-behaviour monitoring with corroborated indicators and calibrated confidence (Module 10). Detection does not rehabilitate a cleartext-disclosure procedure; it bounds its exploitation window.

## 14. Detection and Mitigation

RAN-layer detection indicators (full methodology, false-positive/false-negative analysis, and decision flows in Module 10):

- Broadcast parameter anomalies: unexpected PLMN/cell parameters, duplicated cell identities in implausible locations, broadcast configurations inconsistent with operator planning data.
- Radio-environment anomalies: abrupt best-server changes without corresponding legitimate site events; signal characteristics inconsistent with the claimed cell.
- Procedural anomalies: registration/identity-request patterns inconsistent with the serving core's policy; downgrade traversals (for example 5G-capable UE repeatedly settling on GSM) without benign explanation.
- Limits: each indicator has legitimate causes (optimisation, maintenance, new sites, load balancing, refarming, indoor systems). A single indicator never proves a rogue base station. Passive-only adversaries emit nothing to detect and are addressed by concealment, not monitoring.

Mitigation priority at the RAN: (1) generational/concealment configuration, (2) serving-core identity-request restraint, (3) transport/O&M hardening, (4) corroborated detection and response playbooks agreed with the operator/regulator framework.

## 15. Research Exercise

Using only published specifications and Section 22 references:

1. For GSM, LTE, and 5G SA, complete a table: RAN node(s) | Controller tier? | Air-interface name | Base station terminates which security? | Permanent identity elicitable pre-AKA as specified? (Yes / Conditional / No, with clause basis).
2. Explain, referencing TS 38.401 options, what changes and what does not change when a gNodeB is split into CU/DU, from a UE-security perspective.
3. Rewrite three exaggerated claims ("a stronger signal proves an IMSI catcher", "5G NR means SUPI is protected", "mutual authentication makes identity exposure impossible") into precise, decomposed (achievements i–iv), evidence-graded statements.
4. For Surface R2, list five hardening controls for a flattened eNodeB/gNodeB deployment and state which trust boundary each protects (TB-1…TB-5 from Lesson 01).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only); fictional device **D-2001**.

### Scenario A — Reading broadcast identity correctly

D-2001 camps on a fictional LTE cell broadcasting Operator Fictional-01's PLMN and a Tracking Area identity. The analyst records: PLMN/cell broadcast = *claimed* network/cell identity (selection-grade evidence). No subscriber identity has yet been exposed. **Lesson:** broadcast data answer "which cell may I camp on?", not "is this cell legitimate?" and not "which subscriber is this?".

### Scenario B — Decomposing a false-cell claim (LTE conditions, analysis only)

A published laboratory result shows a UE under LTE initial-attach conditions disclosed its IMSI to a false base station that never completed EPS-AKA. Decomposition: achievement (i) camping — yes; (ii) identity elicitation — yes, under stated conditions; (iv) AKA completion/impersonation — no. **Lesson:** the finding is serious for privacy and simultaneously *not* evidence of authentication bypass. Both halves must be reported.

### Scenario C — 5G SA contrast

The same fictional device registers on Operator Fictional-01's 5G SA network. It sends SUCI; the AMF/UDM path resolves the SUPI only in the home network; a 5G-GUTI follows. A false-cell threat model now requires an additional, explicitly stated condition (mis-provisioning, downgrade path, implementation defect) before cleartext exposure can even be hypothesised. **Lesson:** SUCI changes the burden of proof for claims; generation/anchoring classification comes first.

### Scenario D — R2 versus R1 in an incident review

Operator Fictional-01 investigates anomalous signalling. Evidence shows a legitimate eNodeB with weakened O&M access control relaying manipulated messages (Surface R2), while a separate report of a "strong mystery cell" resolves to an authorised temporary site (no R1). **Lesson:** infrastructure compromise and false-cell impersonation demand different evidence, different owners, and different fixes; merging them corrupts the investigation.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Abis / A | BTS–BSC / BSC–MSC interfaces in GSM |
| AS | Access Stratum (RRC and below; RAN-terminated security) |
| BCCH | Broadcast Control Channel (GSM system-information broadcast) |
| BSC / BTS | Base Station Controller / Base Transceiver Station (GSM RAN) |
| CU / DU | Centralised Unit / Distributed Unit in split gNodeB (F1 interface) |
| eNodeB | LTE base station (E-UTRAN node) |
| F1-C / F1-U | CU–DU control-plane / user-plane interface in NG-RAN split |
| gNodeB | NR base station (NG-RAN node) |
| Iub / Iur / Iu | NodeB–RNC / RNC–RNC / RNC–core interfaces (UMTS) |
| LA / TA / RA | Location Area (GSM/UMTS-CS) / Tracking Area (LTE, 5G) / Registration Area (5G) |
| MIB / SIB | Master Information Block / System Information Block (LTE/NR broadcast) |
| NCI | NR Cell Identity |
| NG | gNodeB–5GC interface family (N2 control, N3 user plane) |
| NodeB / RNC | UMTS base station / Radio Network Controller |
| PLMN | Public Land Mobile Network (MCC+MNC operator identity) |
| RAN | Radio Access Network |
| RRC | Radio Resource Control (AS control protocol; security terminates in RAN) |
| RU | Radio Unit (lowest disaggregation tier, fronthaul-connected) |
| S1-MME / S1-U | eNodeB–MME control / eNodeB–SGW user-plane interfaces (LTE) |
| SSB | Synchronisation Signal Block (NR discovery broadcast) |
| Uu / Um | Air interface (UMTS/LTE/NR) / (GSM) |
| X2 / Xn | eNodeB–eNodeB (LTE) / gNodeB–gNodeB (NR) inter-base-station interfaces |

## 18. Technical Interview Questions

1. Walk through GSM, UMTS, LTE, and NR RAN node structures. Where did the controller tier go, and why?
2. What does a base station actually terminate for security in LTE and in 5G SA? What does it never hold?
3. Distinguish PLMN identity, cell identity, and subscriber identity. Which are broadcast, and what trust may the UE place in each during selection?
4. Decompose "IMSI catcher works against LTE" into achievements (i)–(iv). Which steps did the published laboratory research actually demonstrate?
5. In a CU/DU-split gNodeB, where do RRC, NAS, and SUPI de-concealment terminate? Does splitting change UE-facing identity protection?
6. Contrast Surface R1 (false cell) with Surface R2 (RAN compromise): prerequisites, impact, detection, and owner.
7. Why does flattened, virtualised RAN increase the value of legitimate-node hardening even as SUCI reduces false-cell identity exposure?

## 19. Knowledge Assessment

**Short answers:**

1. Which GSM node concentrates many BTSs, and which UMTS node concentrates many NodeBs?
2. Over which LTE interface do eNodeBs hand over to each other, and over which does S1-MME run?
3. In 5G SA, to which core function does N2 connect the gNodeB, and where is SUPI de-concealed?
4. Name the broadcast blocks a UE reads to discover an NR cell.

**Applied:**

5. A report states: "A rogue gNodeB broadcast the operator's PLMN, therefore 5G SUPI protection is broken." Identify every logical gap and restate the strongest conclusion the evidence supports.
6. Operator Fictional-01 plans CU/DU splitting. Give three security-review questions (interfaces/trust) the split raises, citing TB numbers.

**Answer-key outline:** (1) BSC; RNC. (2) X2; S1-MME. (3) AMF; UDM (home network). (4) SSB and SIB1 (with MIB content in NR broadcast). (5) PLMN broadcast is unauthenticated selection data; camping ≠ identity elicitation ≠ AKA bypass; SUCI must be addressed; SA/NSA/fallback classification missing. (6) F1 protection and CU/DU platform trust (TB-2/TB-3); O&M/virtualisation management exposure (TB-2); transport protection NG/F1 under new topology (TB-3).

## 20. Summary

The RAN evolved from hierarchical BTS/BSC and NodeB/RNC structures to flattened eNodeB and gNodeB nodes, with NR adding an optional CU/DU logical split. Across all generations the base station relays and terminates Access Stratum security but never holds subscriber credentials or AKA authority. Broadcast PLMN/cell information — unauthenticated for selection purposes in every generation — is the entry point a false cell imitates, while pre-AKA identity procedures determine what (if anything) the UE discloses. GSM's specified properties made both steps exploitable; LTE retained an initial-attach disclosure condition despite mutual AKA; 5G SA SUCI closes cleartext permanent-identity elicitation as specified, leaving downgrade, provisioning, and implementation correctness as research questions. Separately, legitimate-RAN compromise (Surface R2) grew as nodes flattened and virtualised. Keeping R1 and R2 distinct — and decomposing every false-cell claim into camping, elicitation, connection, and AKA completion — is the analytical discipline this module requires.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 25.401, *UTRAN overall description* (Release 1999 onward) — https://www.3gpp.org/ftp/Specs/html-info/25401.htm
2. 3GPP TS 36.300, *Evolved Universal Terrestrial Radio Access (E-UTRA) and Evolved Universal Terrestrial Radio Access Network (E-UTRAN); Overall description; Stage 2* — https://www.3gpp.org/ftp/Specs/html-info/36300.htm
3. 3GPP TS 36.401, *Evolved Universal Terrestrial Radio Access Network (E-UTRAN); Architecture description* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36401.htm
4. 3GPP TS 38.300, *NR; NR and NG-RAN Overall description; Stage-2* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38300.htm
5. 3GPP TS 38.401, *NG-RAN; Architecture description* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38401.htm
6. 3GPP TS 23.003, *Numbering, addressing and identification* — https://www.3gpp.org/ftp/Specs/html-info/23003.htm

**Research context**

7. Published LTE false-base-station identity-elicitation research and 5G SUCI implementation research are reviewed with full, verified citations in Module 15 (Lessons 03–04) and Module 14. No prevalence claim about any commercial network is made in this lesson.

---
