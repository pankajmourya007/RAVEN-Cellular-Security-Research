# Lesson 04: The Core Network — MSC/SGSN, MME/HSS, and the 5G Core Functions

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe the GSM/UMTS circuit- and packet-switched core (MSC, VLR, HLR, SGSN, GGSN), the LTE Evolved Packet Core (EPC: MME, SGW, PGW, HSS), and the 5G Core (5GC) service-based functions (AMF, SMF, UPF, AUSF, UDM, UDR, NRF, PCF).
2. State, for each core component, its purpose, interfaces, trust relationships, authentication mechanisms, security assumptions, attack surfaces, known weaknesses, relationship to IMSI catcher technology, and defensive controls.
3. Trace subscriber identity through the core: where the permanent identity is stored, where temporary identities are allocated, and where SUPI de-concealment occurs.
4. Explain control-plane/user-plane separation and service-based interfaces as architectural security decisions.
5. Distinguish home-network functions from serving-network functions, and explain why that distinction governs roaming identity exposure.

## 2. Introduction

The base station is where an IMSI catcher acts, but the core is where identity is decided. Whether a network requests the permanent identity, allocates a temporary one, protects signalling, or resolves a concealed identifier is determined by core functions and their policies — not by the radio. This lesson maps the core across generations so that later modules can assign each weakness to the component that actually owns it.

## 3. Technical Background

### 3.1 Serving versus home, control versus user plane

Two separations organise every core design:

- **Home vs. serving.** The *home* network holds the authoritative subscriber record and long-term secret. The *serving* (visited) network provides access on the home network's behalf, obtains authentication material from home, and allocates local temporary identities. In the home network the subscriber is "at home"; everywhere else, identity and authentication data cross operator/trust boundaries under roaming agreements (TB-5, Lesson 01).
- **Control plane vs. user plane.** Control functions handle registration, authentication, mobility, and session establishment. User-plane functions forward the subscriber's traffic. GSM blurred the planes (the MSC did both for voice). LTE separated them partially (MME control; SGW/PGW user plane). 5GC formalises the separation (AMF/SMF control; UPF user plane) linked by defined interfaces (N4/PFCP between SMF and UPF).

### 3.2 Where identity lives

- The **permanent identity and long-term key** live in the home subscriber database (HLR → HSS → UDM/UDR) and on the SIM/USIM.
- **Authentication vectors/credentials** are generated at home (HLR/HSS, or AUSF with UDM-held credentials in 5G) and delivered to the serving node over protected core interfaces.
- **Temporary identities** are allocated by serving nodes (VLR, SGSN, MME, AMF) and are meaningful only in that serving scope until reallocation.
- In 5G SA, **SUPI de-concealment happens only in the home UDM**. The serving AMF forwards the SUCI; it cannot reveal the SUPI. This single placement decision is the architectural core of 5G identity privacy.

## 4. Architecture and Internal Working

### 4.1 2G/3G core: MSC, VLR, HLR, SGSN, GGSN

**MSC (Mobile Switching Centre) / VLR (Visitor Location Register).** The MSC switches circuit-switched calls, anchors mobility signalling for voice, and (via the integrated VLR) holds working data for subscribers currently served, including their allocated TMSI/P-TMSI mappings. Interfaces: A (to BSC), Iu-CS (to RNC), E (to peer MSCs), MAP-based interfaces to HLR/VLRs (C, D, B), Gs (to SGSN for combined voice/data mobility coordination).

**HLR (Home Location Register).** Subscriber authority for 2G/3G: permanent identity, subscribed services, authentication centre (AuC) functions generating GSM triplets / UMTS quintuplets, and location data. Interfaces: MAP over SS7/TCAP/SIGTRAN toward MSC/VLR and SGSN.

**SGSN (Serving GPRS Support Node).** Packet-switched serving node: mobility management for data, TMSI/P-TMSI/Routing Area handling, tunnels to GGSN. Interfaces: Gb (to BSC, frame relay historically), Iu-PS (to RNC), Gn (to GGSN), Gr (to HLR).

**GGSN (Gateway GPRS Support Node).** Packet-data gateway to external IP networks; assigns IP addresses, applies charging/policy, anchors the PDP context. Interfaces: Gn/Gp (inter-GGSN), Gi (to data network).

**Trust/authentication.** Core-internal MAP signalling historically traversed SS7-domain networks whose security model assumed a closed, trusted operator club (network-domain security), later supplemented by SIGTRAN/IP and Diameter interworking. Subscriber authentication itself is SIM↔AuC (GSM: one-way; UMTS: mutual AKA). The VLR/SGSN identity-request policy — when a valid TMSI is absent, request the IMSI — is specified procedure, executed at this tier.

**IMSI-catcher relationship.** Indirect but decisive: a false cell launders its pre-AKA exchanges into this tier only if anchored; without core credentials it cannot complete genuine procedures. The core's identity-request conditions define what a false cell can elicit before rejection. Defensive leverage concentrates here (identity-request restraint, TMSI discipline, generational admission).

**Known weaknesses (research level).** SS7/MAP signalling exposure in interconnection (documented extensively in academic/industry research as an infrastructure threat — Module 06/08); absence of signalling integrity/confidentiality in legacy domain assumptions; GSM ciphering/authentication limitations (Module 04). Each is an infrastructure or legacy-assumption issue, distinct from false-cell mechanics.

### 4.2 4G EPC: MME, SGW, PGW, HSS

**MME (Mobility Management Entity).** LTE control-plane anchor: NAS termination, attach/TAU procedures, EPS-AKA execution with the UE (vectors from HSS), NAS security activation, GUTI allocation, idle/connected mobility state, paging. Interfaces: S1-MME (to eNodeB), S6a (to HSS, Diameter), S11 (to SGW, GTPv2-C), S10 (to peer MMEs), SGs (to MSC for CS fallback coordination).

**SGW (Serving Gateway).** User-plane anchor for inter-RAT mobility; tunnels eNodeB↔PGW traffic. Interfaces: S1-U, S4/S11, S5 to PGW.

**PGW (PDN Gateway).** User-plane gateway to the packet data network; IP allocation, policy/charging enforcement point, anchor mobility. Interfaces: S5/S8 (S8 for roaming), Gi/SGi to data network.

**HSS (Home Subscriber Server).** Home authority: IMSI↔MSISDN records, authentication vectors (EPS-AKA), subscription profiles, serving-node location. Interfaces: S6a (Diameter to MME), S6d (to SGSN for 2G/3G interworking), plus Cx/Sh toward IMS.

**Trust/authentication.** EPS-AKA mutual authentication, NAS integrity protection after activation, AS security key delivery to eNodeB over S1 under domain-security assumptions (Diameter/IPsec profiles, deployment-dependent). The MME is the identity-request decision point at initial attach: with no valid GUTI it follows specified procedures that can involve the IMSI (Module 02). That specified behaviour, executed/triggered at this tier, is what published false-base-station research exercised in laboratory settings.

**Known weaknesses.** Initial-attach cleartext IMSI conditions (standardised; experimentally demonstrated elicitation in laboratory false-cell research); Diameter/S6a exposure if transport/domain protection is misconfigured (infrastructure threat); CSFB-era interworking retention of 2G assumptions (deployment-dependent).

### 4.3 5G Core (SA): AMF, SMF, UPF, AUSF, UDM, UDR, NRF, PCF

The 5GC architecture is specified in 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, with NAS procedures in TS 24.501, *Non-Access-Stratum (NAS) protocol for 5GS; Stage 3*, and security architecture in TS 33.501 (Lesson 01 references). Control-plane functions expose services over the Service-Based Interface (SBI): HTTP/2 with TLS, JSON payloads, OAuth 2.0-based authorisation for inter-PLMN cases in later releases, and discovery via the NRF.

**AMF (Access and Mobility Management Function).** Registration management, connection/mobility management, access authentication orchestration, temporary-identity (5G-GUTI) allocation, NAS termination (N1), NG termination toward gNodeB (N2/NGAP). Interfaces: N1 (UE), N2 (gNodeB), Namf (SBI), Nudm/Nudr (to UDM/UDR, via SBI), Nausf (to AUSF), Ncp, plus interworking to MME (N26) in SA/EPC interworking deployments.

**SMF (Session Management Function).** PDU-session establishment/modification/release, IP allocation coordination, UPF selection/control over N4 (PFCP), policy interaction (Npcf). Interfaces: N11 (to AMF), Nsmf (SBI), N4 (PFCP to UPF), N7 (to PCF).

**UPF (User Plane Function).** User-plane forwarding between NG-RAN (N3, GTP-U) and the data network (N6); traffic steering, QoS enforcement points, edge deployments terminate here. Controlled via N4/PFCP by the SMF.

**AUSF (Authentication Server Function).** Home-network authentication: runs 5G AKA / EAP-AKA′ with the serving AMF (Nausf), deriving the home-side confirmation (HXRES*) so the home network controls authentication outcomes, including in roaming.

**UDM (Unified Data Management) / UDR (Unified Data Repository).** UDM holds subscription-data access logic and credential functions, including support for SUCI de-concealment (with the home private key) and identity handling; UDR stores structured subscription data accessed via Nudr. Successor in role to the HSS, with a split of data-store vs. access/credential functions reflecting cloud-native design.

**NRF (Network Repository Function).** Registry/discovery: network functions register profiles and discover peers; authorisation support for SBI interactions in later releases. A discovery-trust component: compromise or misconfiguration undermines SBI assumptions (infrastructure surface, Module 14).

**PCF (Policy Control Function).** Access/mobility and session policy (Npcf/Nbsf interactions): AMF/SMF obtain policy decisions here. Policy errors can weaken admission/ciphering posture by configuration.

**Trust/authentication.** 5G AKA with home control; SUPI concealment (SUCI) on N1; NAS integrity after security activation; SBI protected by TLS within the operator security domain (mutual authentication per profile), with SEPP (Security Edge Protection Proxy) mediating inter-PLMN SBI in roaming (Module 14). N2/N3 transport protection remains domain-policy dependent.

**IMSI-catcher relationship.** The AMF/UDM placement removes the serving network's ability — and a false cell's ability — to obtain cleartext SUPI from the UE: SUCI resolution is home-only. Residual core-side research topics are provisioning correctness, interworking (N26/EPC, NSA anchoring), and SBI/domain misconfiguration, each graded implementation-dependent until deployment evidence is produced.

### 4.4 Interworking functions worth naming now

- **CSFB / SGs / IMS-VoLTE:** voice continuity mechanisms that historically dragged LTE attachments back toward circuit-switched assumptions; modern deployments carry voice over IMS instead. Architectural residue matters for fallback analysis (Module 01, Lesson 07).
- **N26 (AMF–MME):** SA/EPC idle-mode interworking interface; identity translation between EPS and 5GS contexts occurs here in deployments that use it.
- **SEPP:** inter-PLMN 5G signalling protection proxy for roaming SBI (later releases) — the 5G answer to Diameter-era interconnection exposure; treated fully in Module 14.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph CS["2G/3G circuit + packet core"]
        direction LR
        MSC["MSC + VLR<br/>TMSI allocation"]
        SGSN["SGSN<br/>P-TMSI handling"]
        GGSN["GGSN"]
        HLR["HLR / AuC<br/>home authority"]
        MSC ---|"MAP"| HLR
        SGSN ---|"Gr MAP"| HLR
        SGSN ---|"Gn"| GGSN
    end
    subgraph EPS["4G EPC"]
        direction LR
        MME["MME<br/>GUTI allocation"]
        SGW["SGW"]
        PGW["PGW"]
        HSS["HSS<br/>home authority"]
        MME ---|"S6a Diameter"| HSS
        MME ---|"S11"| SGW
        SGW ---|"S5"| PGW
    end
    subgraph C5["5G Core (SA, service-based)"]
        direction LR
        AMF["AMF<br/>5G-GUTI, NAS"]
        SMF["SMF"]
        UPF["UPF"]
        AUSF["AUSF"]
        UDM["UDM / UDR<br/>SUCI resolution (home)"]
        NRF["NRF"]
        AMF <-->|"Nausf"| AUSF
        AMF <-->|"Nudm"| UDM
        AUSF <--> UDM
        AMF <--> SMF
        SMF ---|"N4 PFCP"| UPF
        AMF -.-> NRF
        SMF -.-> NRF
        UDM -.-> NRF
    end
    CS ~~~ EPS
    EPS ~~~ C5
```

*Figure 1 — Core evolution: MSC/SGSN/HLR → MME/SGW/PGW/HSS → service-based AMF/SMF/UPF/AUSF/UDM/UDR/NRF. Home-authority (HLR/HSS/UDM) and temporary-identity allocation (VLR/MME/AMF) persist as roles across all generations.*

```mermaid
sequenceDiagram
    participant UE as UE (USIM)
    participant RAN as RAN (eNodeB/gNodeB)
    participant SERV as Serving core (MME / AMF)
    participant HOME as Home (HSS / AUSF+UDM)
    UE->>RAN: camps, reads broadcast (PLMN/cell)
    UE->>RAN: initial registration/attach request
    RAN->>SERV: relay NAS (S1-MME / N2)
    alt No valid temporary identity
        SERV->>UE: identity request (via RAN)
        UE->>SERV: permanent identity — IMSI cleartext (2G/3G/4G conditions)<br/>or SUCI-concealed SUPI (5G SA)
    end
    SERV->>HOME: authentication data request
    HOME-->>SERV: authentication vectors/credentials
    SERV->>UE: AKA challenge (via RAN)
    UE-->>SERV: AKA response
    SERV->>UE: security activation + temporary identity (TMSI/GUTI/5G-GUTI)
    Note over UE,HOME: Permanent identity known to home;<br/>serving sees concealed/temporary forms in 5G SA
```

*Figure 2 — Conceptual identity/AKA flow across generations (simplified; per-generation procedure detail in Modules 02/04). The identity-disclosure step precedes AKA completion — the ordering problem of Lesson 01.*

## 6. Cellular Technologies Involved

- **Signalling transports:** SS7/MAP (TCAP/SIGTRAN) in 2G/3G core and interconnection; Diameter in LTE/roaming; HTTP/2 + TLS service-based interfaces in 5GC; GTPv1/v2 (Gn, S11, S5/S8) for tunnelling control; PFCP for SMF–UPF control; SCTP under NGAP (N2) and S1AP.
- **Service layer:** IMS carried over EPS/5GC packet cores for voice/video (VoLTE/VoNR), replacing circuit-switched continuity mechanisms.
- **Deployment models:** dedicated appliances → virtualised network functions (NFV) → cloud-native, containerised, API-driven functions with CI/CD lifecycles (5GC, and increasingly RAN-adjacent functions). Virtualisation changes infrastructure surfaces (Module 14) without altering the identity-ordering logic.
- **Subscriber data systems:** HLR → HSS (Diameter-era, unified CS/PS profile) → UDM/UDR (service-based access to stored structured data), including identity-resolution functions that privacy architecture depends on.

## 7. Protocols and Interfaces

| Interface/protocol | Plane | Identity/security relevance |
| --- | --- | --- |
| MAP (SS7/TCAP, SIGTRAN) | 2G/3G core + interconnection | Location-update, authentication data; legacy domain-trust assumptions |
| Gs, Gr, Gn/Gp | 2G/3G interworking/packet | Combined mobility; GTP tunnelling |
| S6a (Diameter) | LTE control | MME↔HSS authentication vectors, subscriber data |
| S11/S5/S8 (GTPv2-C) | LTE control | Session/bearer control SGW↔PGW, roaming anchor |
| S1-MME (S1AP/SCTP), X2-C | LTE RAN–core / inter-eNodeB | NAS relay, AS key delivery, handover |
| N1 (NAS), N2 (NGAP/SCTP) | 5G SA | Registration, SUCI, AKA relay, temporary identity |
| Nudm/Nudr, Nausf, Nnrf, Namf, Nsmf (SBI) | 5G SA control | Subscriber data, authentication, discovery over HTTP/2+TLS |
| N4 (PFCP), N3 (GTP-U), N6 | 5G SA user plane | Session control and forwarding; no identity content |
| N26 (AMF–MME) | Interworking | EPS↔5GS mobility/identity context transfer |

Protocol-level security analysis (message structure, weaknesses, documented findings, detection) is Module 06; roaming/interconnection security is Module 01 Lesson 07 and Module 14.

## 8. Authentication and Security Mechanisms

- **Where AKA authority sits:** AuC in HLR (2G/3G home), HSS (4G home), AUSF+UDM (5G home). Serving nodes (MSC/VLR, SGSN, MME, AMF) execute the exchange with UE using home-generated material. This home-control principle strengthens in 5G: AUSF confirms responses home-side (HXRES*) even when the subscriber roams.
- **Directionality:** GSM one-way (only UE proves itself); UMTS/LTE/5G mutual (UE also verifies network-side tokens). Core-side, this means the serving node must present home-consistent proof before the UE accepts security activation — a false cell without core anchoring fails here even if earlier identity steps succeeded.
- **Security contexts issued by the core:** NAS keys (UE–MME/AMF) and AS keys pushed to RAN (UE–RNC/eNodeB/gNB-CU) originate from the AKA run. The core therefore decides ciphering/integrity activation and temporary-identity issuance in the same procedures.
- **Domain security:** Diameter (S6a) and SBI (TLS) protections are profile/configuration matters. The specification provides the mechanisms; misconfigured certificates, open interfaces, or flat networks silently degrade TB-4/TB-5. Auditors verify configuration, not generation labels.
- **SUCI resolution:** UDM (home) holds the private key corresponding to the provisioned home-network public key on the USIM. Resolution is deliberately non-delegable: serving networks, and a fortiori false cells, cannot de-conceal SUPI. Key provisioning errors are the principal residual risk (Module 14).

## 9. Attack Surface Analysis

Core-side surfaces relevant to this course (mapped to trust boundaries TB-3/TB-4/TB-5):

1. **Identity-request policy (serving core):** the conditions under which VLR/SGSN/MME/AMF request a permanent (or concealed, in 5G) identity. Over-eager requests enlarge TB-1 exposure — the core-side half of the IMSI-catcher equation. Auditable by configuration and vendor-implementation review.
2. **Authentication-data interfaces (TB-4):** MAP/Diameter/SBI paths carrying vectors and subscriber data. Compromise here is an infrastructure threat (theft/manipulation at scale), distinct from false-cell elicitation. Documented signalling-network research (SS7/Diameter exposure) belongs here (Module 06/08).
3. **Subscriber-data stores (TB-4/home):** HLR/HSS/UDR concentration of permanent identities and credentials; insider and platform-compromise risk. Impact: mass identity disclosure, far beyond single-cell elicitation.
4. **Inter-operator interfaces (TB-5):** roaming Diameter/SBI, legacy MAP interconnection. Historic SS7 accessibility is the documented cautionary record; 5G SEPP/SBI security is the architectural response, deployment-dependent.
5. **Virtualised/cloud-native control plane:** container/API/orchestration exposure around network functions (NRF discovery trust, SBI authorisation), a growing Module 14 surface. SUCI does not mitigate these; platform security does.

No core item, correctly operated, gives a false cell valid authentication material. That is precisely why false-cell research concentrates on pre-AKA steps and fallback paths rather than on AKA forgery.

## 10. Threat Model

- **Assets:** permanent identities and long-term keys (home), authentication vectors in transit (TB-4), temporary↔permanent mappings (serving nodes), signalling integrity across TB-5.
- **Adversary D — signalling-network intruder:** reaches MAP/Diameter/SBI interfaces (via interconnection, misconfiguration, or compromise) to query/disrupt subscriber data at scale. Prerequisites are network-access based; detection is operator-side (Module 10/11). NOT an IMSI catcher — a frequent conflation in popular writing that this course rejects.
- **Adversary E — subscriber-data insider/platform attacker:** accesses HLR/HSS/UDR or virtualisation platform. Impact catastrophic for identity confidentiality; controls are access governance, auditing, encryption at rest, and segregation.
- **Adversary B (recap) — false cell:** lacks core anchoring; interaction with the *real* core is nil unless the UE's disclosures are relayed by a genuine serving node under genuine procedures. Core policy (identity-request restraint, SUCI, fallback admission) is therefore the primary mitigation tier for B.
- **Assumptions under test:** domain-security configuration correctness; roaming-partner trust; UDM key provisioning; SBI authorisation enforcement.

## 11. Documented Vulnerabilities and Research

- **Legacy MAP/SS7 interconnection exposure:** extensively documented in academic and industry research (location query/disclosure and signalling-manipulation classes) as an interconnection-trust failure. Grade: documented incident class + experimentally demonstrated in research settings; prevalence varies by interconnection governance. Treated in Modules 06/08, Lesson 04 — explicitly *not* an IMSI-catcher mechanism.
- **LTE initial-attach identity conditions:** standardised behaviour; elicitation demonstrated against false base stations in laboratory research. The core-side owner is the MME attach procedure and its identity-request conditions. Grade: standardised + experimentally demonstrated (lab). Module 15, Lesson 03.
- **Diameter/SBI domain misconfiguration:** recurring configuration-risk class in operator/vendor guidance; per-deployment findings. Grade: implementation-dependent.
- **5G SA core identity handling:** SUCI resolution placement (home UDM) is standardised; published research addresses provisioning pitfalls, null-scheme handling, interworking identity translation, and SBI security. No consensus finding of cleartext SUPI elicitation from a correctly provisioned SA network. Grade: standardised capability; residuals implementation-dependent. Modules 14/15.

## 12. Offensive Security Research Perspective

Analytical only. The core-side research method taught here:

1. From Stage-2 specifications (TS 23.401 for EPS aspects, TS 23.501 for 5GS; Stage-3 NAS in TS 24.501 for 5GS), locate the exact procedure and owner (VLR/SGSN/MME/AMF) for every identity request, allocation, and resolution step.
2. For each step, state the trust boundary crossed and the evidence grade; separate serving-policy findings from home-authority findings.
3. For interconnection/roaming claims, require deployment evidence (interfaces exposed, protections configured, governance) — interconnection risk is never inferable from generation alone.
4. Keep Adversary D/E findings (signalling/data compromise) in their own reporting lane; never present them as false-cell (Adversary B) results, or vice versa.

## 13. Defensive Security Analysis

- **Serving-core restraint:** minimise permanent-identity requests (maximise valid temporary-identity use), discipline temporary-identity allocation/reallocation, enforce security activation, and refuse downgrade paths by policy where feasible. This is the highest-leverage core control against Adversary B.
- **Home-core protection:** HSM-backed credential handling where applicable, strict access control and audit over HLR/HSS/UDR/UDM functions, correct SUCI key provisioning and lifecycle, vector/credential minimisation toward serving nodes.
- **Domain and interconnection security:** Diameter/IPsec/TLS profiles correctly implemented (certificates, authorisation), SEPP deployment for 5G roaming SBI, interconnection filtering and governance for legacy MAP, continuous configuration audit. Verify by review and authorised assessment (Module 12), not by assumption.
- **Generational policy:** restrict GSM/legacy admission and CSFB-era behaviours where service obligations permit; every retained fallback path must be a conscious, documented risk acceptance.
- **Platform security (virtualised 5GC):** secure NRF/discovery, SBI authorisation, container/platform hardening, and management-plane protection — the new TB-4 surface created by cloud-native design (Module 14).

## 14. Detection and Mitigation

Core-side detection complements RAN observation (Module 10/11):

- **Serving-node telemetry:** identity-request rates and reasons, temporary-identity allocation patterns, AKA failure rates by cell/node, downgrade-traversal counts. Spikes localise procedural anomalies that radio observation alone cannot explain.
- **Domain/interface monitoring:** MAP/Diameter/SBI message auditing against expected peer/operation profiles; alerting on anomalous queries (location/identity operations) inconsistent with roaming/interconnection agreements.
- **Subscriber-data access auditing:** HLR/HSS/UDR/UDM administrative and service access logs reviewed for least-privilege violations; provisioning changes (notably SUCI keys) under change control.
- **Limits:** core telemetry sees procedures the *real* core executed. A standalone false cell that never anchors to the core produces no core records — absence of core evidence does not clear a radio-environment suspicion, and radio suspicion does not prove core involvement. Correlate, do not substitute (Module 11).

Mitigation priority (core): identity-request restraint and SUCI correctness → domain/interconnection protection verified by audit → generational-admission policy → platform/management hardening → telemetry-driven detection/response.

## 15. Research Exercise

Using only published specifications and Section 22 references:

1. Build a component table (MSC, VLR, HLR, SGSN, GGSN, MME, SGW, PGW, HSS, AMF, SMF, UPF, AUSF, UDM, UDR, NRF, PCF): primary plane (control/user/both) | home or serving role | allocates which temporary identity (if any) | key interfaces.
2. Trace, for LTE and for 5G SA, the path of an authentication-vector request (serving → home → serving) naming each interface; mark TB-4 crossings.
3. Explain in one paragraph why SUCI de-concealment placement in the home UDM is an architectural — not merely cryptographic — privacy control. Name one provisioning failure that defeats it and its evidence grade.
4. Classify three findings (SS7 location query abuse; LTE false-cell IMSI elicitation; SBI certificate misconfiguration) by adversary class (B/D/E) and state the correct defensive owner for each.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only); fictional device **D-2001**.

### Scenario A — Home vs. serving in roaming (conceptual)

S-1001 roams onto fictional visited **Operator Fictional-02**. The visited AMF cannot resolve S-1001's SUCI; it forwards authentication interaction to Operator Fictional-01's AUSF/UDM, which de-conceals and authorises. Temporary 5G-GUTI is allocated by the visited AMF. **Lesson:** permanent identity remains home-anchored; serving scope holds only temporary linkage — privacy and trust both follow this split.

### Scenario B — Identity-request audit (fictional findings)

Operator Fictional-01's audit finds its MME requests the permanent identity in a share of attaches far above peer expectation because GUTI reallocation is infrequent and inter-MME context transfer is misconfigured (fictional). The corrective actions are core policy/configuration changes, not radio changes. **Lesson:** TB-1 exposure is often manufactured by TB-4-side policy; audit the serving core first.

### Scenario C — Keeping lanes separate

A review conflates two reports: (1) laboratory LTE false-cell IMSI elicitation (Adversary B, pre-AKA procedure), and (2) exposed interconnection signalling allowing location queries (Adversary D, MAP/Diameter governance). The professional report files them separately with different mitigations (initial-attach policy/SUCI migration vs. interconnection filtering/domain security). **Lesson:** lane discipline prevents both false reassurance and false alarm.

### Scenario D — NRF/SBI trust (fictional, forward-looking)

In Operator Fictional-01's cloud-native 5GC, an SBI authorisation misconfiguration lets a rogue internal workload discover services via NRF (fictional). No subscriber identity is exposed, but discovery trust (TB-4) is weakened. **Lesson:** virtualisation moved part of the core attack surface into platform/discovery security (Module 14); identity privacy now depends on SBI governance as well as NAS design.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| 5GC / EPC | 5G Core / Evolved Packet Core (LTE) |
| AMF | Access and Mobility Management Function (5G registration/mobility, NAS) |
| AuC | Authentication Centre (credential generation; within HLR/HSS/UDM heritage) |
| AUSF | Authentication Server Function (5G home AKA) |
| Diameter | AAA signalling protocol used on LTE core/roaming interfaces (e.g., S6a) |
| GGSN / SGW / PGW | Packet gateways: 2G/3G / LTE serving / LTE PDN gateway |
| GTP-C / GTP-U | GTP control plane / user plane tunnelling protocols |
| HLR / HSS | Home Location Register / Home Subscriber Server |
| MAP | Mobile Application Part (SS7 signalling for 2G/3G core/interconnection) |
| MME | Mobility Management Entity (LTE control plane, NAS, GUTI) |
| MSC / VLR | Mobile Switching Centre / Visitor Location Register |
| NRF | Network Repository Function (5G SBI discovery registry) |
| PCF | Policy Control Function |
| PFCP | Packet Forwarding Control Protocol (SMF–UPF, N4) |
| SBI | Service-Based Interface (HTTP/2, TLS) among 5G control-plane functions |
| SEPP | Security Edge Protection Proxy (inter-PLMN SBI protection in 5G roaming) |
| SGSN | Serving GPRS Support Node (2G/3G packet serving) |
| SMF / UPF | Session Management Function / User Plane Function |
| SUCI resolution | Home-UDM de-concealment of SUCI to SUPI using the home private key |
| UDM / UDR | Unified Data Management / Unified Data Repository |

## 18. Technical Interview Questions

1. For MSC/VLR/HLR, MME/HSS, and AMF/AUSF/UDM: who is the identity-request decision maker, who allocates temporary identities, and who holds long-term credentials?
2. Trace LTE authentication-vector flow (MME↔HSS) and 5G flow (AMF↔AUSF/UDM). Where does home control strengthen in 5G?
3. Why is SUCI de-concealment non-delegable to the serving network, and what provisioning failure undermines it?
4. Distinguish Adversaries B, D, and E in core terms. Give one documented research class for D and explain why it is not an IMSI-catcher finding.
5. What do SBI/TLS and SEPP protect that NAS security does not, and vice versa?
6. A serving MME requests permanent identity unusually often. List three core-side causes to investigate before suspecting radio-layer attack.
7. Control/user-plane separation: name the functions and interfaces in LTE and 5GC, and one security benefit of the separation.

## 19. Knowledge Assessment

**Short answers:**

1. Which LTE function allocates the GUTI, and which 5G function allocates the 5G-GUTI?
2. Over which Diameter interface does the MME obtain authentication vectors?
3. Which 5G function controls the UPF over N4, and by which protocol?
4. Where, and only where, is SUCI de-concealed?

**Applied:**

5. Classify: (a) SS7 location-query abuse via exposed interconnection; (b) laboratory false-eNodeB IMSI elicitation; (c) insider bulk export from an HSS. Assign adversary class (B/D/E), trust boundary, and primary defensive owner.
6. Operator Fictional-01 (5G SA) claims "IMSI catchers are impossible because the AMF never sees the SUPI." Evaluate the claim's logic, name its correct core (SUCI placement) and its missing conditions (provisioning, fallback/NSA, temporary-identity linkage).

**Answer-key outline:** (1) MME; AMF. (2) S6a. (3) SMF; PFCP. (4) Home UDM. (5) (a) D, TB-5/TB-4, interconnection governance + domain monitoring; (b) B, TB-1 triggered via serving attach policy at MME, identity-request restraint/SUCI migration; (c) E, TB-4 home, access governance/audit. (6) Correct that AMF sees SUCI (resolution home-only); incomplete without correct key provisioning, no cleartext fallback admission, and temporary-identity discipline — claim must be regraded accordingly.

## 20. Summary

The core decides identity outcomes. Across GSM/UMTS (MSC/VLR/HLR, SGSN/GGSN), LTE (MME/SGW/PGW/HSS), and 5GC (AMF/SMF/UPF/AUSF/UDM/UDR/NRF/PCF), the home network retains permanent identity and credentials, serving nodes execute AKA and allocate temporary identities, and control/user-plane separation progressively formalises. The serving node's identity-request policy — not the base station — determines cleartext exposure opportunities at the radio edge, which is why LTE's specified initial-attach conditions mattered despite mutual AKA, and why 5G's home-only SUCI resolution matters more than any single cipher. Core-side infrastructure threats (signalling interconnection, subscriber-data concentration, SBI/platform governance) are real, documented, and entirely distinct from false-cell mechanics; professional analysis keeps Adversaries B, D, and E in separate lanes with separate controls. Lesson 05 now systematises the interfaces and trust boundaries between RAN and core.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.401, *General Packet Radio Service (GPRS) enhancements for Evolved Universal Terrestrial Radio Access Network (E-UTRAN) access* (Release 8 onward; EPS Stage-2) — https://www.3gpp.org/ftp/Specs/html-info/23401.htm
2. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
3. 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS); Stage 3* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
4. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
5. 3GPP TS 33.401, *3GPP System Architecture Evolution (SAE); Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
6. 3GPP TS 36.300, *Evolved Universal Terrestrial Radio Access (E-UTRA) and Evolved Universal Terrestrial Radio Access Network (E-UTRAN); Overall description; Stage 2* — https://www.3gpp.org/ftp/Specs/html-info/36300.htm

**Research context**

7. SS7/MAP and Diameter interconnection research, LTE false-base-station identity research, and 5G SBI/SUCI implementation research are reviewed with full, verified citations in Modules 06, 08, 14, and 15. No prevalence claim about any commercial network is made in this lesson.

---
