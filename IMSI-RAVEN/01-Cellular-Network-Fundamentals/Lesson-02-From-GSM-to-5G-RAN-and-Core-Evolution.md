# Lesson 02: From GSM to 5G — Radio Access and Core Architecture Evolution

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe the 2G GSM, 3G UMTS, 4G LTE/EPS, and 5G System (5GS) architectures, identifying the principal Radio Access Network (RAN) and core-network functions in each.
2. Explain the architectural direction of travel: hierarchical to flat RAN, circuit-switched to packet-switched, appliance-based to virtualised and cloud-native core, and control-plane/user-plane separation.
3. Distinguish 5G Non-Standalone (NSA) from 5G Standalone (SA) deployment and state the identity-protection consequence of each.
4. Map the principal interfaces (Um/Uu, Iub/Iu, S1, NG, and core-internal interfaces) to trust boundaries and security assumptions.
5. For each major component, state its purpose, trust relationships, authentication mechanisms, exposed attack surfaces, known weaknesses, and defensive controls at research level.
6. Explain how architectural evolution changed — and in interworking cases preserved — subscriber-identity exposure.

## 2. Introduction

Lesson 01 established why identity is disclosed before full authentication, and where the trust boundaries lie. This lesson supplies the architectural map on which all later weakness analysis depends. Each cellular generation reorganised the same three problems — radio access, mobility and session control, and subscriber-data authority — in a different shape. The shapes matter because a rogue base station acts at the radio edge, but its impact is determined by what the core behind that edge trusts, requests, and records.

The treatment is deliberately architectural rather than procedural: message-level detail belongs to Modules 04 and 06. The learner who finishes this lesson should be able to sketch any generation's architecture, name its functions and interfaces, and state where identity is handled and protected.

## 3. Technical Background

### 3.1 Three recurring design problems

Every generation must solve:

1. **Radio access** — converting spectrum into managed cells, allocating radio resources, and handing connections between cells as the UE moves.
2. **Mobility and session control** — tracking where the UE is, authenticating it, and anchoring its traffic so service continues across cells and networks.
3. **Subscriber authority** — holding the permanent identity and long-term secret key, and deciding what service a subscription may receive.

Generational differences are largely differences in how these problems are distributed among network functions, and in how much they are centralised.

### 3.2 Circuit-switched heritage and the packet transition

GSM was designed around circuit-switched voice: a call reserved a path end-to-end. General Packet Radio Service (GPRS) and UMTS added packet data by overlaying packet-switched core nodes, but voice remained circuit-switched for years. LTE (Evolved Packet System, EPS) removed circuit switching from the architecture entirely: voice became an application (Voice over LTE, VoLTE, over the IP Multimedia Subsystem, IMS) running over an all-packet core. 5GS continued the all-packet, service-based design and formalised separation of control plane from user plane. This transition matters for security research because signalling that was once confined to a small set of circuit procedures became IP-based protocols (Diameter, GTP, HTTP/2 service-based interfaces) with their own attack surfaces, examined in Module 06.

## 4. Architecture and Internal Working

### 4.1 2G GSM

GSM splits the RAN into the Base Transceiver Station (BTS), which terminates the Um air interface, and the Base Station Controller (BSC), which manages radio resources across several BTSs and performs handovers within its domain. The circuit-switched core is centred on the Mobile Switching Centre (MSC), which switches voice calls and handles mobility signalling, supported by the Home Location Register (HLR) as the subscriber-data authority and the Visitor Location Register (VLR) function, typically integrated with the MSC, holding data for subscribers currently served. GPRS added the Serving GPRS Support Node (SGSN) for packet data and the Gateway GPRS Support Node (GGSN) as the packet-data gateway toward external networks.

Architecturally, GSM is hierarchical and trusted internally: the BSC concentrates many BTSs, and the MSC concentrates many BSCs. The air interface was protected only by optional ciphering (A5 family) after one-way authentication; there was no integrity protection of signalling and no UE-side authentication of the network. These are specification properties, graded *standardised* in Lesson 01.

### 4.2 3G UMTS

UMTS replaced the BTS/BSC pair with the NodeB/Radio Network Controller (RNC) pair and a wideband code-division radio interface, while retaining a recognisably GSM-like core: MSC/HLR for circuit-switched service and SGSN/GGSN for packet-switched service. The principal security advances were mutual authentication in UMTS AKA and integrity protection of radio-resource signalling. The IMSI remained the permanent identity, with TMSI (and P-TMSI for packet) as temporary identities. Architecturally, UMTS demonstrates that changing the core slowly while changing the radio and AKA quickly was a viable evolution path — and that identity-disclosure conditions at initial access survived the transition.

### 4.3 4G LTE / EPS

LTE flattened the architecture decisively. The eNodeB (evolved NodeB) absorbs the functions of both NodeB/RNC and, in part, BSC/RNC intelligence: radio control and much of the former controller role collapsed into a single node type connected directly to the core over the S1 interface. The EPS core consists of the Mobility Management Entity (MME) for control-plane mobility, authentication, and NAS security; the Serving Gateway (SGW) and PDN Gateway (PGW) for user-plane anchoring (later combined in many deployments); and the Home Subscriber Server (HSS) as home authority over a Diameter-based S6a interface. Inter-eNodeB handover signalling moved onto the X2 interface.

For identity research the decisive properties are: flat RAN with powerful edge nodes; all-IP core signalling; EPS-AKA mutual authentication; temporary GUTI allocation by the MME; and — critically — specified initial-attach circumstances in which the permanent IMSI could still be transmitted before security activation when no valid temporary identity was usable. The published consequences are reviewed in Module 15.

### 4.4 5G Standalone (SA)

5G SA pairs the New Radio (NR) gNodeB — the NG-RAN base station — with the 5G Core (5GC), a service-based, cloud-native core. Control-plane functions are discrete network functions communicating over service-based interfaces (HTTP/2 with TLS, specified in TS 23.501 and TS 29.500 series):

- **AMF (Access and Mobility Management Function)** — registration, mobility, and access security; the successor in role to the MME, terminating N1 NAS and N2 signalling from the gNodeB.
- **SMF (Session Management Function)** — establishes and manages Protocol Data Unit (PDU) sessions; controls the User Plane Function (UPF) over N4 (PFCP).
- **UPF (User Plane Function)** — forwards user traffic to the data network over N6; user-plane anchor, separated from control plane by design.
- **AUSF (Authentication Server Function)** — runs 5G AKA at the home network side.
- **UDM (Unified Data Management)** with **UDR (Unified Data Repository)** — subscription data authority, successor in role to the HSS; UDM handles credential and identity functions including SUCI resolution support.
- **NRF (Network Repository Function)** — registry by which network functions discover services.
- **PCF (Policy Control Function)** — policy control.

Interfaces: N1 (UE–AMF NAS), N2 (gNodeB–AMF, NGAP over SCTP), N3 (gNodeB–UPF, GTP-U), N4 (SMF–UPF, PFCP), N6 (UPF–data network), and SBI reference points among control-plane functions (for example Nudm, Nudr, Nrf, N11, N12).

Security properties relevant to identity research: 5G AKA with home-network control; SUPI concealment as SUCI for over-the-air transmission; temporary 5G-GUTI thereafter; integrity-protected NAS after security activation; TLS on service-based interfaces within the security domain. Residual exposure is implementation- and configuration-dependent (key provisioning, fallback policy, temporary-identity discipline) — see Module 14.

### 4.5 5G Non-Standalone (NSA)

NSA (EN-DC, E-UTRA–NR Dual Connectivity) anchors the UE to an LTE eNodeB as master node connected to the Evolved Packet Core (EPC), with an NR gNodeB as secondary node adding capacity/coverage. Signalling and identity handling therefore follow LTE/EPS procedures: EPS-AKA, GUTI, and the LTE initial-attach identity circumstances. **Identity-protection consequence:** the 5GS SUCI mechanism is a 5GC/SA property; an NSA attachment does not gain SUPI concealment merely because NR radio is involved. Researchers must classify deployments as NSA or SA before making identity-privacy claims. This distinction is a frequent source of error in popular 5G security writing.

### 4.6 Component overview (summary; detail in Lessons 03–04)

| Component | Generation(s) | Purpose | Trust / authentication notes | Identity-research relevance |
| --- | --- | --- | --- | --- |
| UE + SIM/USIM | All | Holds permanent identity and long-term key; proves possession in AKA | Untrusted by network until AKA; limited ability to authenticate network pre-AKA | Source of disclosed identity; SUCI computed here in 5G |
| BTS / BSC | 2G GSM | Radio termination / radio-resource control | Operator-trusted wiring; air interface weakly protected | False cell acts at BTS role on Um |
| NodeB / RNC | 3G UMTS | Wideband radio / RNC control | Mutual AKA at core level; RAN internal trust assumed | IMSI request conditions persist |
| eNodeB | 4G LTE | Flattened RAN node, S1 to EPC, X2 to peers | Rich edge node; transport security configuration-dependent | Demonstrated IMSI elicitation research surface |
| gNodeB | 5G NR | NG-RAN node, N2 to AMF, N3 to UPF | SA identity protection strong as specified | SUCI path in SA; NSA caveat applies (Section 4.5) |
| MSC/VLR, SGSN | 2G/3G core | Circuit switching, packet serving, mobility | Trusted core domain | TMSI allocation in GSM/UMTS |
| MME / HSS | 4G EPS | Mobility/auth control; home subscriber authority | Diameter S6a within network-domain security | GUTI allocation; IMSI handling at attach |
| AMF / SMF / UPF | 5G SA | Registration/mobility; session; user plane | SBI protected by TLS within domain; N2/N3 configuration-dependent | SUPI/SUCI resolution path; 5G-GUTI |
| AUSF / UDM / UDR | 5G SA home | Authentication server; unified data management/repository | Hold long-term credentials | SUCI de-concealment only in home network |
| NRF | 5G SA | Service registry/discovery | Discovery trust within domain | Indirect: SBI security assumptions |

*Table 1 — Component summary. Lessons 03 (RAN) and 04 (core) expand purpose, interfaces, trust, weaknesses, and controls per component. Note the deliberate correction in the gNodeB row discussion above: NSA vs SA, not the radio alone, determines identity protection.*

## 5. Architecture Diagram

```mermaid
flowchart TB
    subgraph GEN["Generational evolution of the serving path (simplified)"]
        direction LR
        G2["2G GSM<br/>MS — BTS — BSC — MSC/HLR<br/>SGSN/GGSN overlay"]
        G3["3G UMTS<br/>UE — NodeB — RNC — MSC/SGSN<br/>HLR retained"]
        G4["4G LTE/EPS<br/>UE — eNodeB — MME/SGW/PGW<br/>HSS (Diameter)"]
        G5["5G SA<br/>UE — gNodeB — AMF/SMF/UPF<br/>AUSF/UDM/UDR/NRF (SBI)"]
        G2 --> G3 --> G4 --> G5
    end
    subgraph NSA["5G NSA (EN-DC)"]
        direction LR
        EN["eNodeB (master, EPC)<br/>EPS-AKA, GUTI"] --- NR["gNodeB (secondary)<br/>capacity booster"]
    end
    G4 -.->|"NSA reuses EPS identity handling"| NSA
```

*Figure 1 — Simplified generational evolution and the NSA interworking case. Hierarchical (2G/3G) → flattened (4G) → service-based/cloud-native (5G SA) RAN and core.*

```mermaid
flowchart LR
    UE["UE<br/>SIM/USIM"]
    subgraph RAN5["NG-RAN (5G SA)"]
        GNB["gNodeB"]
    end
    subgraph CORE5["5G Core (service-based)"]
        AMF["AMF"]
        SMF["SMF"]
        UPF["UPF"]
        AUSF["AUSF"]
        UDM["UDM / UDR"]
        NRF["NRF"]
    end
    UE -->|"N1 NAS<br/>SUCI, then 5G-GUTI"| GNB
    GNB -->|"N2 NGAP/SCTP"| AMF
    GNB -->|"N3 GTP-U"| UPF
    AMF <-->|"Nudm / Nausf (SBI, TLS)"| UDM
    AMF <--> AUSF
    SMF -->|"N4 PFCP"| UPF
    AMF -.->|"discovery"| NRF
    SMF -.-> NRF
    UDM -.-> NRF
    UPF --> DN["Data network (N6)"]
```

*Figure 2 — 5G SA architecture: N1/N2/N3/N4/N6 user and control reference points with service-based interfaces (SBI) among control-plane functions.*

## 6. Cellular Technologies Involved

- **Radio access technologies:** GSM (TDMA/FDMA), UMTS (W-CDMA), LTE (OFDMA/SC-FDMA), NR (OFDM-based, flexible numerology). Radio technology determines cell-selection behaviour and broadcast channels; identity procedures are largely core/NAS matters layered over them.
- **Core technologies:** circuit-switched (MSC), packet-switched (SGSN/GGSN, SGW/PGW), EPS (MME/HSS), 5GC service-based architecture.
- **Interworking:** multi-mode UE and inter-RAT mobility/handover reintroduce earlier-generation procedures. Architectural evolution is therefore additive in deployed networks, not a clean replacement — the central reason legacy identity surfaces persist.
- **Virtualisation:** NFV/cloud-native deployment (prominent in 5GC, growing in RAN) changes infrastructure attack surfaces (Module 14) without changing the identity-procedure ordering established in Lesson 01.

## 7. Protocols and Interfaces

| Interface / protocol | Generations | Carries (identity-relevant) | Trust note |
| --- | --- | --- | --- |
| Um / Uu air interface | 2G–5G | Cell broadcast, initial access, identity request/response | TB-1: physically exposed |
| NAS (MM/GMM, SM) | 2G–5G (evolving) | Registration, authentication, security mode, temporary identity | Protected only after security activation |
| Iub/Iu, S1, NG | 3G, 4G, 5G SA | Relayed NAS/auth signalling RAN↔core | TB-3: transport security varies |
| Diameter (S6a etc.) | 4G, interworking | MME↔HSS authentication vectors, subscriber data | TB-4: network-domain security |
| SBI HTTP/2 + TLS (Nudm, Nausf, Nrf…) | 5G SA | AMF↔UDM/AUSF authentication and data | TB-4: TLS within security domain |

Module 06 treats each protocol's message structure, security mechanisms, and documented weaknesses. This lesson fixes only the architectural placement needed to reason about trust boundaries.

## 8. Authentication and Security Mechanisms

Architecture determines *where* authentication happens; Module 04 details *how*. The architectural facts needed here are:

- **Authentication authority migrated:** HLR (2G/3G) → HSS (4G) → AUSF/UDM (5G SA). In each case the home network holds the long-term key and generates authentication vectors; the serving network runs the exchange with the UE.
- **Mutual authentication arrived at 3G** and was retained thereafter. It authenticates the network side of the AKA exchange, but does not authenticate broadcast cell information and does not conceal pre-AKA identity disclosure (Lesson 01, Section 8).
- **Security contexts split:** LTE separated NAS security (UE–MME) from AS/RRC security (UE–eNodeB). 5G SA similarly separates NAS (UE–AMF) from RRC (UE–gNodeB), with distinct key hierarchies. A false cell may therefore relay or terminate different layers depending on generation and adversary capability — a distinction Module 05 keeps explicit.
- **5G home-network control:** 5G AKA is anchored so the home network controls authentication even when roaming, and SUCI de-concealment occurs only in the home network (UDM). This is an architectural privacy improvement, not merely a cryptographic one.

## 9. Attack Surface Analysis

Mapped to Lesson 01's trust boundaries, the generational architecture yields these identity-relevant surfaces:

1. **TB-1 (air interface), all generations:** unauthenticated broadcast information and pre-security identity procedures. Surface shrinks dramatically in 5G SA (SUCI), persists in LTE initial attach under defined conditions, and is widest in GSM (no network authentication, cleartext IMSI conditions, optional/weak ciphering).
2. **TB-2 (RAN internal):** historically trusted wiring (BTS–BSC, NodeB–RNC); in flattened/virtualised RAN a larger, more software-rich edge (eNodeB/gNodeB, Open RAN in Module 14). Compromise here is an infrastructure threat, distinct from the false-cell threat.
3. **TB-3 (RAN–core):** S1/NG transport. Weak transport protection exposes relayed signalling; strength is deployment-dependent and must be verified per network, not assumed from the generation label.
4. **TB-4 (core internal):** Diameter in LTE; HTTP/2 SBI with TLS in 5G SA. Protocol weaknesses here (injection, redirection, metadata exposure) are documented in signalling-security research and treated in Module 06 — but they are not the IMSI-catcher mechanism and must not be conflated with it.
5. **TB-5 (inter-operator):** roaming exposes identity and signalling across administrative domains. 5G roaming security (including SEPP-mediated interconnection in later releases) improves properties; LTE roaming and legacy interworking retain older assumptions. Module 14.

The architectural lesson is that *flattening and virtualisation moved trust toward the edge and into software*, while *identity procedure ordering* — the IMSI-catcher root cause — was only finally addressed by SUCI in 5G SA. Two different improvements, two different decades.

## 10. Threat Model

This lesson's threat model is the Lesson 01 model (asset: permanent identity and linkability; adversaries: passive observer, active false-cell operator without core credentials, privileged insider) instantiated per generation:

- **GSM instantiation:** false-cell adversary needs no core credentials; UE cannot authenticate network; identity elicitation and (historically unencrypted) traffic exposure are standardised possibilities. Highest exposure.
- **UMTS/LTE instantiation:** mutual AKA prevents trivial impersonation of the *authentication exchange*, but initial-access identity disclosure conditions and fallback paths remain. Exposure is conditional and deployment-sensitive.
- **5G SA instantiation:** cleartext SUPI elicitation is closed as specified; residual models concern mis-provisioning, downgrade/interworking, temporary-identity linkage, and passive traffic analysis. Claims must specify which residual condition is asserted.
- **5G NSA instantiation:** model collapses to the LTE instantiation for identity purposes (Section 4.5). Architectural labelling error is itself a threat-model failure.

## 11. Documented Vulnerabilities and Research

At consensus level (full treatment in Modules 08 and 15):

- The GSM properties in Section 10 are specified behaviour, demonstrated experimentally in published research many times under laboratory conditions. Grade: standardised + experimentally demonstrated.
- LTE cleartext-IMSI elicitation by false base station under laboratory conditions: experimentally demonstrated in peer-reviewed/public research from the mid-2010s; mitigations and device/network variations studied subsequently. Grade: experimentally demonstrated (laboratory), with deployment prevalence implementation-dependent. Module 15, Lesson 03 provides the citation record.
- 5G SA SUCI: specified concealment; research focuses on implementation pitfalls (null-scheme acceptance, key management, downgrade paths) and residual linkability. Grade: standardised capability; field prevalence implementation-dependent.
- Claims that a given commercial network "is vulnerable" require deployment-specific evidence (generation admitted, SA vs NSA, fallback policy, provisioning). Generation label alone is insufficient evidence — a grading rule applied throughout this course.

## 12. Offensive Security Research Perspective

No offensive procedure is described. The research perspective for architectural analysis is:

1. Draw the generation's architecture from its Stage-2 specification (for example TS 25.401 for UTRAN, TS 36.300 for E-UTRAN, TS 38.300 for NG-RAN, TS 23.501 for 5GS) and mark every interface carrying identity before security activation.
2. For each marked interface, state the trust boundary crossed and the assumption made by the receiver.
3. Classify the deployment in question (SA vs NSA, fallback admitted, transport protected) from published operator/device documentation before asserting exposure.
4. Express any adversary step only as prerequisites and conditions ("requires UE to camp on a cell presenting parameters X under rules Y"), sufficient for defenders to build detection and configuration controls (Module 10, Module 12).

## 13. Defensive Security Analysis

Per component, at research level (expanded in Lessons 03–08):

- **UE/SIM-USIM:** correct SUCI computation and home-network key storage; modem policy restricting weaker generations/ciphering where the user/operator policy so dictates. Defensive control strength is device-dependent.
- **RAN:** authenticated/protected backhaul and internal interfaces; monitoring for anomalous cell parameters (Module 10); in Open RAN, securing new interfaces (Module 14).
- **Serving core (MME/AMF):** disciplined temporary-identity allocation; requiring security activation; rejecting downgrade where policy allows. The AMF/MME must not be induced to request permanent identity unnecessarily — request policy is a defensive configuration surface.
- **Home core (HSS/UDM/AUSF):** correct SUCI public-key provisioning; authentication-vector security; roaming protections.
- **Transport/domain security:** IPsec/TLS as specified for inter-domain and SBI protection; correct certificate and key management. Mis-configuration silently re-opens TB-3/TB-4 surfaces.
- **Generational policy:** 2G/3G sunset or restricted admission is the single most effective architectural mitigation where regulators and operators have pursued it, because it removes the weakest instantiation entirely. Availability of emergency and legacy services constrains this choice; researchers must note the trade-off rather than assert a universal prescription.

## 14. Detection and Mitigation

Architectural knowledge directs detection (full methodology in Module 10):

- A detection claim must first name the generation and deployment mode (SA/NSA, fallback admitted) of the observed network; an indicator meaningful in GSM may be meaningless in 5G SA where the surface is closed by design.
- Flattened/virtualised RAN and cloud-native core generate legitimate rapid change (scaling, software updates, optimisation). Detection baselines must therefore be learned per environment; novelty is not malice.
- Mitigation hierarchy from Lesson 01 applies unchanged: remove the surface (SUCI deployment correctness, generational policy), then configure serving nodes not to request permanent identity unnecessarily, then detect residual anomalies with corroborated indicators.

## 15. Research Exercise

Using only published specifications and Section 22 references:

1. From TS 23.501 (5GS architecture) and TS 36.300 (E-UTRAN overall description), list the network functions/interfaces for 5G SA and LTE respectively. For each, state whether it terminates NAS, relays NAS, or handles user plane.
2. Explain in one paragraph why an NSA-attached UE does not automatically obtain SUCI protection, citing the Stage-2 architecture basis (master-node/core anchoring).
3. Build a table: Component | Generation | Interfaces | Trust boundary | One defensive control. Cover at least BTS, BSC, NodeB, RNC, eNodeB, gNodeB, MSC, SGSN, MME, HSS, AMF, SMF, UPF, AUSF, UDM, UDR, NRF.
4. Take a popular claim of the form "5G is immune to IMSI catchers" (or the reverse) and rewrite it as two precise, evidence-graded statements, one for SA and one for NSA/interworking conditions.

## 16. Example Scenarios

Synthetic operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only); fictional device **D-2001**.

### Scenario A — Same subscriber, three architectures

D-2001 attaches under three successive fictional deployments. (i) GSM: identity handling follows TMSI discipline with one-way authentication; no integrity protection. (ii) LTE: EPS-AKA mutual authentication; routine operation uses GUTI; defined initial-attach conditions could still elicit the IMSI. (iii) 5G SA: SUCI-concealed SUPI at registration, then 5G-GUTI; NAS integrity-protected after activation. **Lesson:** the subscriber and device are constant; exposure changes because ordering, authentication, and concealment changed — precisely the variables Modules 02–05 isolate.

### Scenario B — The NSA labelling error

An analyst observes NR bars on D-2001 and reports "SUPI-protected 5G attachment." Architecture review shows the fictional cell is NSA: eNodeB master node to the EPC, gNodeB secondary. Correct conclusion: identity handling is EPS; SUCI does not apply. **Lesson:** classify by core anchoring and registration procedure, not by radio icon.

### Scenario C — Defence-in-depth review (fictional)

Operator Fictional-01's review finds: 5G SA with correctly provisioned SUCI keys (good); unrestricted GSM fallback retained for legacy machine devices (residual TB-1 surface for those devices); disciplined GUTI reallocation (good). The report grades each finding separately rather than issuing a single "secure/vulnerable" verdict. **Lesson:** professional assessment is per-surface and per-generation (Module 12).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| 5GC / 5GS | 5G Core / 5G System |
| AMF | Access and Mobility Management Function (5G SA registration/mobility) |
| AUSF | Authentication Server Function (5G SA home authentication) |
| BSC / BTS | Base Station Controller / Base Transceiver Station (2G GSM RAN) |
| EN-DC | E-UTRA–NR Dual Connectivity (5G NSA architecture) |
| EPC | Evolved Packet Core (4G LTE core) |
| eNodeB / gNodeB | LTE base station / NR (5G) base station |
| HLR / HSS | Home Location Register (2G/3G) / Home Subscriber Server (4G) |
| IMS | IP Multimedia Subsystem (voice/services over packet core) |
| MME | Mobility Management Entity (LTE control plane) |
| MSC / SGSN | Mobile Switching Centre / Serving GPRS Support Node (2G/3G core) |
| NG-RAN | NR (5G) Radio Access Network |
| NodeB / RNC | UMTS base station / Radio Network Controller (3G RAN) |
| NRF | Network Repository Function (5G SA service discovery) |
| NSSI / NF | Network Slice Subnet Instance / Network Function |
| NSA / SA | Non-Standalone (LTE-anchored) / Standalone (5G-core) 5G deployment |
| PDU session | 5G user-plane session established via SMF/UPF |
| PFCP | Packet Forwarding Control Protocol (SMF–UPF, N4) |
| SBI | Service-Based Interface (5G SA control-plane HTTP/2 interfaces) |
| SMF / UPF | Session Management Function / User Plane Function |
| UDM / UDR | Unified Data Management / Unified Data Repository |
| UTRAN / E-UTRAN | UMTS RAN / Evolved (LTE) UTRAN |

## 18. Technical Interview Questions

1. Contrast the GSM (BTS/BSC/MSC), UMTS (NodeB/RNC), LTE (eNodeB/MME), and 5G SA (gNodeB/AMF) architectures along two axes: RAN centralisation and core control/user-plane separation.
2. Why does LTE flattening matter for security? Name one benefit and one new concern.
3. Define 5G NSA and SA from the core-anchoring perspective. Why is the distinction decisive for SUCI claims?
4. For the MME and the AMF: which interfaces do they terminate, which identities do they allocate, and to which home function do they delegate authentication data?
5. What is the SBI security model in 5G SA, and which trust boundary does it protect?
6. Give two reasons a generation label ("this is a 5G network") is insufficient evidence for an identity-privacy conclusion.
7. Which single architectural policy most reduces legacy identity exposure where feasible, and what legitimate constraint limits it?

## 19. Knowledge Assessment

**Short answers:**

1. Which component allocates the GUTI in LTE, and the 5G-GUTI in 5G SA?
2. Over which interface do the MME and HSS communicate, and over which service-based interface does the AMF obtain subscription data in 5G SA?
3. In EN-DC/NSA, which node is the master node and to which core is it connected?
4. Name the 5G SA functions that anchor user-plane traffic and that manage sessions, respectively.

**Applied:**

5. Sketch (in words) the path of a SUCI from UE to UDM in 5G SA, marking each trust boundary crossed.
6. An assessment states "the network is 5G, therefore IMSI-catcher resistant." Identify at least three missing facts required before that sentence is evidence-based.

**Answer-key outline:** (1) MME; AMF. (2) S6a (Diameter); Nudm/Nudr (UDM/UDR) — AMF interacts via UDM. (3) eNodeB master node, connected to EPC. (4) UPF anchors; SMF manages PDU sessions. (5) UE→gNodeB (TB-1, concealed form) →AMF via N2 (TB-3) → AUSF/UDM (TB-4), de-concealment in home UDM only. (6) SA vs NSA; fallback/generations admitted; SUCI provisioning and null-scheme policy; serving-node identity-request policy; device behaviour.

## 20. Summary

GSM, UMTS, LTE, and 5GS solve radio access, mobility/session control, and subscriber authority with steadily flatter, more packet-based, and finally service-based architectures. Each step changed where trust sits — hierarchical controllers gave way to powerful edge base stations and then to cloud-native core functions — but subscriber-identity exposure was governed less by shape than by procedure ordering, authentication directionality, and concealment. Mutual authentication arrived at 3G; SUCI concealment arrived with 5G SA; NSA and fallback paths preserve earlier properties in deployed networks. The researcher must therefore always classify the actual deployment — generation, anchoring, admitted fallback, provisioning — before drawing privacy conclusions. Lessons 03–05 now expand the RAN, core, and interface views component by component.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
2. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
3. 3GPP TS 23.003, *Numbering, addressing and identification* — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
4. 3GPP TS 33.401, *3GPP System Architecture Evolution (SAE); Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
5. 3GPP TS 36.300, *Evolved Universal Terrestrial Radio Access (E-UTRA) and Evolved Universal Terrestrial Radio Access Network (E-UTRAN); Overall description; Stage 2* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36300.htm
6. 3GPP TS 38.300, *NR; NR and NG-RAN Overall description; Stage-2* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38300.htm
7. 3GPP TS 25.401, *UTRAN overall description* (Release 1999 onward) — https://www.3gpp.org/ftp/Specs/html-info/25401.htm
8. 3GPP TS 33.102, *3G security; Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33102.htm

**Research context**

9. Published research on LTE identity exposure and 5G SUCI implementation considerations is reviewed with full citations in Module 15 (Lessons 03–04) and Module 14. No prevalence claim about any commercial network is made in this lesson.

---
