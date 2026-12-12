# Lesson 05: Interfaces and Trust Boundaries — Um/Uu, Iub, S1, NG, and Core Internal Interfaces

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Enumerate the principal radio, RAN-internal, RAN-to-core, inter-RAN, and core-internal interfaces across GSM, UMTS, LTE, and 5G SA/NSA.
2. For each interface, state its purpose, protocol stack at research level, security mechanisms, trust assumptions, exposed attack surfaces, known weaknesses, relationship to IMSI catcher technology, and defensive controls.
3. Map every interface to the trust boundaries TB-1 to TB-5 established in Lesson 01 and explain what changes when a boundary is crossed.
4. Distinguish interface *specification* security properties from *deployment* security properties, and explain why the latter must be audited.
5. Explain why protecting TB-3/TB-4 transport cannot compensate for a weak TB-1 identity procedure, and vice versa.

## 2. Introduction

Interfaces are where trust assumptions become concrete. A cellular architecture diagram with labelled lines — Um, Iub, S1, NG — is not decoration; each labelled line is a protocol boundary at which a receiving function decides how much to believe what arrives across it. IMSI-catcher research is dominated by one such boundary, the air interface (TB-1), but professional assessment must also reason about RAN-internal transport, RAN-to-core signalling, core-internal service interfaces, and inter-operator links (TB-2 to TB-5), because confusion between these surfaces produces both exaggerated and missed findings.

This lesson systematises interfaces generationally. Protocol message-level detail belongs to Module 06; cell-selection behaviour on the air interface belongs to Lesson 06 of this module.

## 3. Technical Background

### 3.1 Reference points versus physical interfaces

A 3GPP **reference point** names a logical interface between functions (for example S1 between eNodeB and EPC, split into S1-MME and S1-U). A deployment may realise several reference points over shared transport, tunnels, or service-based interfaces. Security analysis must therefore ask two questions separately:

1. **What does the specification provide?** (authentication, integrity, confidentiality mechanisms available or mandated at that reference point.)
2. **What does the deployment realise?** (transport protection configured or absent, certificates managed or neglected, network segmentation present or flat.)

Most real-world interface findings are failures of the second kind. A generation label ("LTE", "5G") is evidence about the first question only.

### 3.2 Trust boundaries revisited

From Lesson 01:

- **TB-1 — UE ↔ RAN (Um/Uu):** physically exposed radio; unauthenticated broadcast; pre-AKA identity procedures.
- **TB-2 — RAN internal:** operator-domain links between base stations and controllers/CU components; historically assumed trusted wiring.
- **TB-3 — RAN ↔ serving core:** relayed NAS/authentication signalling and AS key delivery; transport security is configuration-dependent.
- **TB-4 — Core internal / home:** authentication-vector and subscriber-data flows; Diameter/SBI domain security.
- **TB-5 — Inter-operator:** roaming and interconnection; contractual plus technical trust, legacy MAP exposure as the cautionary record.

An interface finding is only meaningful when the boundary it crosses is named. "Unencrypted interface" is incomplete analysis; "S1-MME without configured domain protection, crossing TB-3, exposing relayed NAS to a transport-path observer" is a finding.

## 4. Architecture and Internal Working

### 4.1 The air interface: Um (GSM) and Uu (UMTS/LTE/NR)

**Purpose.** The only interface to the UE. Carries broadcast system information, random-access and dedicated signalling, radio-resource control, and user traffic.

**Security mechanisms (by generation).** GSM: optional A5 ciphering after one-way authentication; no integrity protection; no network authentication toward the UE. UMTS: mutual AKA; RRC integrity protection and ciphering from security activation. LTE: EPS-AKA; NAS security (UE–MME) and AS/RRC security (UE–eNodeB) with separate contexts. NR: 5G AKA; NAS security (UE–AMF) and RRC security (UE–gNodeB-CU); SUCI concealment for permanent identity in SA initial registration.

**Trust assumption.** The UE must camp and begin procedures on the basis of broadcast information that is not authenticated as network proof. From 3G onward it can verify the AKA exchange; it cannot verify broadcast cell identity or pre-AKA requests with the same assurance.

**Attack surface.** TB-1 in full: passive observation of cleartext procedures, false-cell attraction, pre-AKA identity elicitation conditions, downgrade camping. This is Surface R1 (Lesson 03).

**Known weaknesses (research level).** GSM specified properties (standardised + experimentally demonstrated). LTE initial-attach cleartext-IMSI conditions (standardised; laboratory-demonstrated elicitation). 5G SA: broadcast unauthenticated for selection remains by design; permanent-identity elicitation closed as specified by SUCI, residuals are provisioning/fallback/linkability (implementation-dependent).

**IMSI-catcher relationship.** Direct: the false cell exists only at TB-1. Everything else in this lesson is about what the false cell *cannot* obtain without core anchoring, and what defenders control outside TB-1.

**Defensive controls.** Generational admission policy; SUCI correctness; serving-core identity-request restraint (the request originates in the core, relayed by the RAN); device modem policy where supported; corroborated detection (Module 10).

### 4.2 GSM RAN-internal and to-core: Abis, A, and MAP anchoring

**Abis (BTS–BSC).** Purpose: control and traffic between base stations and their controller. Realisations have included TDM and packet transport. Security: historically operator-transport trust; cryptographic protection is deployment-dependent. Trust crossing: TB-2. Weakness class: exposed/misconfigured transport or O&M access reaching BSC/BTS infrastructure (Surface R2). IMSI relevance: indirect — a compromised legitimate BTS/BSC can manipulate relayed signalling, a different adversary from a false cell.

**A (BSC–MSC).** Purpose: circuit-switched call control and mobility signalling concentration. Security: operator-domain signalling (and, in later realisations, SIGTRAN/IP with domain protections per deployment). Trust crossing: TB-3. The MSC/VLR identity-request decision (TMSI validity, else IMSI request) is executed here.

**MAP (MSC/VLR/SGSN ↔ HLR; peer-to-peer across operators).** Purpose: subscriber-data retrieval, authentication-data delivery (GSM triplets, UMTS quintuplets), location management. Security heritage: SS7 closed-club assumption; modern interconnection governance and filtering are deployment/policy properties, extensively studied in signalling-security research. Trust crossings: TB-4 intra-operator, TB-5 inter-operator. IMSI relevance: infrastructure lane (Adversary D) — powerful for data access at scale, unrelated to false-cell mechanics. Defences: interconnection filtering and monitoring, domain segmentation, migration governance (Module 06/14).

### 4.3 UMTS interfaces: Iub, Iur, Iu

**Iub (NodeB–RNC).** Purpose: transport of radio protocols and user plane between NodeBs and their RNC; RNC-centric control (soft-handover combining). Security: operator transport trust (TB-2); RNC receives core-issued security parameters for Uu protection. Weakness class: transport exposure / node compromise (Surface R2).

**Iur (RNC–RNC).** Purpose: inter-RNC handover support. Trust crossing: TB-2 (operator domain). Security relevance: handover signalling integrity depends on domain transport protections.

**Iu-CS / Iu-PS (RNC–MSC / RNC–SGSN).** Purpose: UTRAN-to-core user/signalling separation for circuit and packet domains. Trust crossing: TB-3. UMTS AKA execution and TMSI/P-TMSI handling anchor at MSC/VLR and SGSN; the RNC relays. Defensive focus mirrors GSM: identity-request restraint, transport protection, generational admission (GSM fallback discipline).

### 4.4 LTE interfaces: S1-MME, S1-U, X2 (+ S6a, S11, S5/S8 introduced in Lesson 04)

**S1-MME (eNodeB–MME; S1AP over SCTP).** Purpose: NAS relay, AS security-context delivery, paging, handover signalling toward the core. Stage-3 protocol: 3GPP TS 36.413, *S1 Application Protocol (S1AP)*. Security: SCTP association within an operator IP transport whose protection (IPsec profiles, segmentation, authentication) is deployment-dependent. Trust crossing: TB-3 — the MME issues AS key material into this relationship, so peer assurance matters. Attack surface: transport-path observer/manipulator where protection is absent; rogue or compromised eNodeB relationships (Surface R2). Defensive controls: protected transport, mutual peer authentication per domain profile, eNodeB platform/O&M hardening, MME-side anomaly monitoring.

**S1-U (eNodeB–SGW; GTP-U).** Purpose: user-plane tunnelling. No subscriber-identity content. Security relevance is traffic confidentiality/integrity on transport (deployment-dependent), not identity elicitation. Included so analysts do not misassign user-plane findings to identity surfaces.

**X2 (eNodeB–eNodeB).** Purpose: handover preparation and coordination between base stations. Trust crossing: TB-2 (flattened-RAN edge). Handover signalling between powerful edge nodes must be authenticated/protected by domain mechanisms; weakness yields handover manipulation or node-impersonation risk (infrastructure lane), distinct from false-cell camping.

**Core-internal LTE (recap).** S6a (MME–HSS, Diameter): TB-4 authentication-vector/subscriber-data flow; domain security deployment-dependent. S11/S5/S8 (GTPv2-C): session control; identity-light. SGs (MME–MSC): legacy voice-continuity interworking, a fallback-assumption carrier.

**IMSI-catcher relationship (LTE).** The false eNodeB operates only at TB-1 (Uu). Its demonstrated pre-AKA elicitation succeeds against the *specified initial-attach identity conditions executed by the MME procedure*, observed at TB-1. S1/X2 protections neither cause nor cure that step; they bound what a *legitimate or compromised* eNodeB can do at TB-3/TB-2.

### 4.5 5G interfaces: NG (N2/N3), Xn, F1, fronthaul, and SBI reference points

**N2 (gNodeB–AMF; NGAP over SCTP).** Purpose: NAS relay, initial-context and mobility signalling, security-context delivery toward the RAN. Stage-3 protocol: 3GPP TS 38.413, *NG Application Protocol (NGAP)*. Trust crossing: TB-3. Security: IP transport protection per operator domain policy (deployment-dependent); NGAP has no inherent subscriber-credential carriage — AKA authority stays with AUSF/UDM.

**N3 (gNodeB–UPF; GTP-U).** Purpose: user plane. Identity-light, as S1-U.

**Xn (gNodeB–gNodeB).** Purpose: inter-gNodeB handover/coordination. Trust crossing: TB-2. Domain protection assumptions as X2.

**F1-C/F1-U (CU–DU) and fronthaul (DU–RU).** Purpose: realisation of the split gNodeB (TS 38.401 architecture options) and, in Open RAN, disaggregated radio units. Trust crossing: TB-2, but over richer, increasingly virtualised and multi-vendor transport. Security consequence: F1/fronthaul protection, platform attestation/hardening, and management-plane control become first-order assessed properties (Module 14). UE-facing NAS/RRC security termination is unchanged by the split (RRC at CU-CP; NAS transparent to AMF).

**SBI reference points (Nudm, Nudr, Nausf, Nnrf, Namf, Nsmf, Npcf...).** Purpose: service-based interaction among 5GC control-plane functions (TS 23.501). Security model: HTTP/2 over TLS within the security domain, OAuth-based authorisation in applicable inter-PLMN/advanced cases, NRF-mediated discovery. Trust crossing: TB-4 intra-domain; TB-5 when mediated by SEPP for roaming. Attack surface: discovery/authorisation misconfiguration, certificate lifecycle failures, management-plane exposure — platform lane (Adversary E-adjacent), addressed by SBI governance (Module 14), not by anything at TB-1.

**IMSI-catcher relationship (5G).** A false gNodeB without NG anchoring cannot reach the AMF/UDM path and cannot de-conceal SUCI. In NSA, the operative interfaces are LTE's (S1 to EPC), with LTE identity conditions — the interface map, correctly drawn, prevents the NSA/SA classification error.

### 4.6 Interface-to-boundary summary

| Interface(s) | Generations | Boundary | Identity-bearing? | Primary defensive owner |
| --- | --- | --- | --- | --- |
| Um / Uu | 2G–5G | TB-1 | Yes (pre-AKA procedures) | Specification design; admission policy; device policy |
| Abis, Iub, Iur, X2, Xn, F1, fronthaul | 2G–5G | TB-2 | Relayed only | Transport protection; node/platform hardening |
| A, Iu, S1-MME, N2 | 2G–5G | TB-3 | Relayed NAS; key delivery | Domain transport security; serving-core policy |
| MAP, S6a, SBI (Nudm/Nausf...) | 2G–5G | TB-4 | Vectors/subscriber data | Domain security; data-store governance |
| MAP interconnection, roaming Diameter, SEPP/SBI | 2G–5G | TB-5 | Yes (subscriber/location data) | Interconnection governance; SEPP/filtering |
| S1-U/N3 (GTP-U), S5/S8, N4/N6 | 4G–5G | TB-3/4 user plane | No (traffic only) | Transport confidentiality; QoS/policy |

## 5. Architecture Diagram

```mermaid
flowchart LR
    UE["UE<br/>SIM/USIM"]
    subgraph RAN["RAN — TB-2 internal links"]
        direction LR
        BSTA["Base station tier<br/>BTS / NodeB / eNodeB / gNodeB-DU"]
        CTRLB["Controller / CU tier<br/>BSC / RNC / gNB-CU"]
        BSTA ---|"Abis / Iub / F1<br/>operator transport"| CTRLB
    end
    subgraph SERV["Serving core — TB-3 to RAN, TB-4 internal"]
        direction LR
        SERVN["MSC+VLR / SGSN<br/>MME (SGW/PGW)<br/>AMF (SMF/UPF)"]
        HOME["Home: HLR / HSS / AUSF+UDM<br/>vectors, subscriber data"]
        SERVN <-->|"MAP / S6a / SBI<br/>TB-4"| HOME
    end
    PEER["Visited / peer operator<br/>TB-5 interconnection"]
    UE -->|"Um / Uu — TB-1<br/>physically exposed"| BSTA
    CTRLB -->|"A / Iu / S1 / NG — TB-3"| SERVN
    BSTA -.->|"X2 / Xn — peer RAN"| BSTA
    SERVN <-->|"roaming / interconnect — TB-5"| PEER
```

*Figure 1 — Interface placement by trust boundary. TB-1 carries the false-cell surface; TB-2/TB-3 carry infrastructure-transport surfaces; TB-4/TB-5 carry signalling/data surfaces. Defences do not transfer across boundaries.*

```mermaid
flowchart TB
    subgraph LTE["LTE reference points"]
        direction LR
        UE1["UE"] -->|"Uu TB-1"| ENB["eNodeB"]
        ENB -->|"S1-MME SCTP TB-3"| MME["MME"]
        ENB -->|"S1-U GTP-U"| SGW["SGW"]
        MME -->|"S6a Diameter TB-4"| HSS["HSS"]
    end
    subgraph SA["5G SA reference points"]
        direction LR
        UE2["UE"] -->|"Uu TB-1"| GNB["gNodeB<br/>CU+DU"]
        GNB -->|"N2 NGAP/SCTP TB-3"| AMF["AMF"]
        GNB -->|"N3 GTP-U"| UPF["UPF"]
        AMF -->|"Nausf SBI TLS TB-4"| AUSF["AUSF"]
        AUSF -->|"Nudm SBI"| UDM["UDM/UDR"]
    end
    LTE ~~~ SA
```

*Figure 2 — LTE (S1/S6a) versus 5G SA (NG/SBI) realisations of the same TB-3/TB-4 roles. NSA reuses the LTE column for identity purposes.*

## 6. Cellular Technologies Involved

- **Radio interfaces:** Um (GSM TDMA), Uu (UMTS W-CDMA, LTE OFDMA, NR OFDM). Broadcast/discovery channels differ; the pre-AKA procedural pattern persists (Lessons 01/06).
- **Transport/signalling stacks:** TDM/SS7-MAP heritage (2G/3G); SCTP-based S1AP/NGAP and GTP tunnelling (4G/5G); Diameter (LTE core/roaming); HTTP/2 + TLS service-based interfaces (5GC); PFCP (N4). Each migration replaced a closed-club trust assumption with an IP-domain security problem that must be actively engineered.
- **Virtualisation overlays:** CU/DU splits, cloud-native network functions, and Open RAN disaggregation (Module 14) multiply TB-2/TB-4 interfaces (F1, fronthaul, O-E2, O1...) without changing TB-1 procedure ordering.

## 7. Protocols and Interfaces

This section is the lesson's subject; Section 4.6 is the normative summary table. Stage-3 anchors for the two transport protocols most often misdescribed in secondary sources:

- **TS 36.413, *S1 Application Protocol (S1AP)*** — eNodeB–MME procedures over S1-MME (Release 8 onward).
- **TS 38.413, *NG Application Protocol (NGAP)*** — gNodeB–AMF procedures over N2 (Release 15 onward).

Both specify *procedures and information elements*; transport peer protection is a domain-security/profile matter (TS 33.401 / TS 33.501 families), which is why deployment audit — certificates, IPsec/TLS profiles, segmentation — is the professional control (Module 12). Full protocol treatment: Module 06.

## 8. Authentication and Security Mechanisms

Interface security separates into three mechanisms that analysts must not blend:

1. **Subscriber authentication (AKA)** — UE↔home, executed via serving core, relayed at TB-1/TB-3. Proves subscription possession; from 3G, mutual. Owned by Modules 02/04.
2. **Session/AS security contexts** — derived from AKA, issued by serving core into RAN over TB-3 (S1/NG-class interfaces), applied on Uu (RRC integrity/ciphering; NAS integrity UE↔MME/AMF separately). A TB-3 peer-assurance failure thus risks session-key exposure for attached UEs — infrastructure impact, not credential forgery.
3. **Domain/peer security** — IPsec/TLS/Diameter-security/SBI-authorisation protecting TB-2/TB-3/TB-4/TB-5 links between network functions. Entirely configuration-dependent in realisation; the specification provides profiles and mandates in defined cases (notably inter-PLMN), while intra-domain rigour varies.

GSM is the historical control case: mechanism (1) one-way, mechanism (2) optional and integrity-free, mechanism (3) largely assumed. Each subsequent generation strengthened (1) and (2); (3) became an explicit engineering discipline as transport IP-ified — and remains the most commonly misconfigured layer.

## 9. Attack Surface Analysis

Per-boundary surfaces, with the IMSI-catcher lane kept exact:

- **TB-1 (Um/Uu):** Surface R1. Passive cleartext observation (GSM; LTE initial-attach conditions); false-cell attraction via broadcast/selection (all generations, Lesson 06); pre-AKA elicitation (GSM/LTE conditions; SUCI-closed in 5G SA as specified). *No TB-2+ control mitigates a TB-1 procedure flaw.*
- **TB-2 (RAN internal):** Surface R2 transport segment. Exposed Abis/Iub/F1/fronthaul or weak peer authentication enabling node impersonation/manipulation inside the operator domain. Impact: relayed-signalling manipulation for attached UEs.
- **TB-3 (RAN–core):** S1/NG-class transport exposure: NAS observation/manipulation in transit and AS key-material interception where domain protection is absent. Impact scales with attached-UE population of affected nodes.
- **TB-4 (core internal/home):** vector/subscriber-data flows (MAP/S6a/SBI) and data stores. Impact: mass identity/credential compromise (Adversaries D/E). NRF/SBI discovery-authorisation errors belong here in virtualised 5GC.
- **TB-5 (inter-operator):** roaming/interconnection signalling. Documented class: SS7/MAP query abuse; modern equivalents are Diameter/SBI governance failures. SEPP (5G roaming SBI mediation) and interconnection filtering are the architectural answers; deployment decides residue.

The recurring professional error is *boundary smearing*: reporting a TB-5 interconnection finding as IMSI-catcher evidence, or a TB-1 laboratory elicitation as core compromise. Every finding in this course names its boundary in the first sentence.

## 10. Threat Model

- **Assets by boundary:** TB-1 — permanent identity/linkability, signalling confidentiality; TB-2 — relayed signalling integrity, node trust; TB-3 — NAS confidentiality in transit, AS session keys; TB-4 — authentication vectors, subscriber-data stores, SBI discovery trust; TB-5 — cross-operator signalling/data integrity.
- **Adversary A (passive observer)** acts at TB-1 only (and, where transport is unprotected, TB-2/TB-3 wire/path positions — a deployment finding, not a radio finding).
- **Adversary B (false cell)** acts at TB-1 only; achievements decomposed in Lesson 03 (camping / elicitation / connection / AKA completion). TB-2+ protections are irrelevant to B except insofar as core policy (TB-1 request conditions) is set at TB-4-owned functions.
- **Adversary C/R2 (legitimate-node compromise)** exploits TB-2/TB-3 peer trust and platform/O&M exposure.
- **Adversaries D/E** exploit TB-4/TB-5 signalling/data access (external interconnection reachability or insider/platform access).
- **Assumptions under test:** domain-security configuration actually matches specification profiles; segmentation isolates TB-2/TB-3 transport; interconnection peers enforce filtering/governance; virtualised functions authenticate to NRF/SBI correctly.

A competent threat model states, for each asset, exactly one primary boundary and one primary adversary class. Composite claims ("the network is vulnerable to IMSI catchers because S1 is unencrypted") fail this test and must be rewritten.

## 11. Documented Vulnerabilities and Research

- **TB-1 specified weaknesses:** GSM properties and LTE initial-attach conditions — standardised; experimentally demonstrated in laboratory false-cell research (Module 15). 5G SA SUCI closure as specified; residuals implementation-dependent.
- **TB-5 signalling interconnection abuse (SS7/MAP class):** documented in academic/industry research and public incident reporting as a governance/protection failure of inter-operator trust. Grade: documented incident class; per-operator prevalence requires deployment evidence. Not an IMSI-catcher mechanism (Modules 06/08).
- **TB-3/TB-4 domain misconfiguration (Diameter/SBI/IPsec profiles):** recurring vendor/operator guidance class; findings are configuration-specific (certificates, unauthenticated associations, flat transport). Grade: implementation-dependent.
- **TB-2 disaggregation growth (F1/fronthaul/Open RAN interfaces):** active standardisation/research area; security properties depend on profile selection and deployment (Module 14). Grade: standardised options + implementation-dependent realisation.
- **No published consensus** that a correctly provisioned 5G SA deployment with controlled fallback permits cleartext SUPI elicitation at TB-1. Claims to the contrary must specify boundary, condition, and evidence grade.

## 12. Offensive Security Research Perspective

Analytical method only; no procedures are described:

1. Draw the deployment's interface map from Stage-2 specifications (TS 36.300/TS 38.300 families; TS 23.401 EPS; TS 23.501 5GS) and label every boundary crossing TB-1…TB-5 before discussing any weakness.
2. For each interface, separate specification-provided mechanisms from deployment-realised mechanisms; cite the Stage-3 protocol (for example TS 36.413 S1AP, TS 38.413 NGAP) for procedure claims and the security-architecture TS (33.401/33.501) for protection-profile claims.
3. State adversary prerequisites per boundary (radio environment control for TB-1; transport position for TB-2/TB-3; signalling reachability for TB-5; platform/insider access for TB-4 stores) at the level defenders need for control design.
4. Grade every claim (standardised / implementation-dependent / experimentally demonstrated / documented / hypothetical) and name the lane — never let a TB-4/TB-5 finding subsidise a TB-1 claim or reverse.

## 13. Defensive Security Analysis

- **TB-1:** specification fixes first (SUCI correctness, generational admission, serving identity-request restraint), then device policy, then corroborated detection. Transport encryption elsewhere does not help TB-1.
- **TB-2:** authenticated/encrypted RAN-internal transport (Abis/Iub/F1/fronthaul per profile), node platform hardening and O&M access control, segmentation between RAN tiers, especially under CU/DU and Open RAN disaggregation.
- **TB-3:** S1/NG-class domain protection correctly configured (peer authentication, integrity/confidentiality profiles, certificate lifecycle), eNodeB/gNodeB hardening, MME/AMF telemetry on ASN/NG associations and procedure anomalies.
- **TB-4:** Diameter/SBI domain security with enforced authorisation, NRF discovery governance, subscriber-data access control/auditing, SUCI key lifecycle under change control, vector minimisation.
- **TB-5:** interconnection filtering/monitoring (legacy MAP), roaming Diameter/SBI governance, SEPP deployment and correct inter-PLMN policy, contractual technical requirements verified by assessment (Module 12).
- **Cross-boundary principle:** verify each boundary independently. "The core is locked down" never evidences TB-1 safety; "SUCI is deployed" never evidences TB-4 SBI hygiene.

## 14. Detection and Mitigation

Interface-anchored detection (methodology in Modules 10–11):

- **TB-1:** broadcast/cell-parameter and procedural observation with corroboration; no single indicator suffices.
- **TB-2/TB-3:** association/authentication anomaly monitoring (unexpected peers, profile downgrades, certificate failures), RAN-node configuration-drift alerts, relayed-signalling anomaly rates at serving nodes.
- **TB-4:** SBI/Diameter operation auditing against peer profiles; subscriber-data access-log review; NRF registration/discovery anomaly alerts.
- **TB-5:** interconnection message filtering analytics (query-rate/operation anomalies by peer), roaming-interface monitoring under agreement.

Mitigation sequencing: (1) close specified TB-1 surfaces (SUCI, admission, request restraint); (2) verify TB-3/TB-4 domain profiles by audit; (3) govern TB-5 interconnection; (4) harden TB-2 platforms; (5) operate boundary-specific monitoring. Findings must be reported per boundary with per-boundary owners and retest criteria (Module 12).

## 15. Research Exercise

Using only published specifications and Section 22 references:

1. Complete a matrix: Interface | TB | Specification-provided protection | Deployment-dependent realisation | Identity-bearing? Cover Um/Uu, Abis, Iub, Iu, S1-MME, X2, NG/N2, Xn, F1, S6a, SBI, MAP interconnection.
2. For LTE and 5G SA, trace one NAS message's boundary crossings from UE to home database and back; mark where AS keys and AKA vectors cross TB-3/TB-4.
3. Rewrite three boundary-smeared claims into boundary-exact findings: (a) "unencrypted S1 proves IMSI-catcher risk"; (b) "SUCI deployed, so the core signalling is safe"; (c) "SS7 abuse shows false base stations work". For each, state the correct boundary, adversary, and owner.
4. Explain why S1-U/N3 findings must be reported as traffic-protection issues, not identity-exposure issues, and what evidence would change that classification.

## 16. Example Scenarios

Fictional operators **Operator Fictional-01** (home) and **Operator Fictional-02** (visited/peer); fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only); fictional device **D-2001**.

### Scenario A — One registration, five boundaries

D-2001 (fictional) registers in 5G SA on Operator Fictional-02 while roaming from Operator Fictional-01. SUCI crosses TB-1 (concealed), TB-3 (N2 relay), TB-4/TB-5 (AMF→AUSF/UDM path under roaming SBI/SEPP policy), de-conceals only in the home UDM, and a visited-scope 5G-GUTI returns. **Lesson:** the same identifier traverses every boundary in different protection states; the analyst reports state-per-boundary, not a single "exposed/secure" verdict.

### Scenario B — TB-3 audit finding (fictional)

An authorised review at Operator Fictional-01 finds an LTE S1-MME transport segment (fictional) without its specified domain-protection profile fully realised: certificates expired on redundant links, associations falling back acceptably in lab tests but alarm-free in production monitoring. Classification: TB-3, implementation-dependent, Adversary C-relevant (transport position), owner: transport/domain-security programme. It is *not* reported as an IMSI-catcher exposure. **Lesson:** correct lane, correct fix (lifecycle + monitoring), correct retest.

### Scenario C — Boundary smearing caught in review

A draft report states: "SS7 location-query abuse demonstrates that false base stations can track subscribers on this network." Review correction: two findings — TB-5 interconnection governance (Adversary D) and TB-1 radio-edge exposure (Adversary B, generation/condition-specific) — each requiring separate evidence and controls. **Lesson:** lane discipline is a quality gate, applied before release.

### Scenario D — NSA interface reality check

D-2001 shows NR coverage, but interface review shows EN-DC anchoring: eNodeB master node over S1 to the EPC, gNodeB secondary over X2-class interworking. Identity handling is EPS; SUCI does not apply. **Lesson:** draw the interfaces actually present; the diagram decides the claim (Lesson 02, Section 4.5).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Abis | BTS–BSC interface (GSM RAN internal, TB-2) |
| AS / NAS | Access Stratum (RAN-terminated) / Non-Access Stratum (core-terminated UE signalling) |
| Diameter | AAA protocol used on LTE core/roaming interfaces |
| F1-C / F1-U | CU–DU control/user-plane split interfaces (NG-RAN) |
| GTP-U / GTPv2-C | User-plane tunnelling / control tunnelling protocols |
| Iub / Iur / Iu | NodeB–RNC / RNC–RNC / RNC–core (UMTS) |
| MAP | Mobile Application Part (SS7 core/interconnection signalling) |
| N2 / N3 | AMF-bound NG control (NGAP) / UPF-bound NG user plane (5G SA) |
| NGAP | NG Application Protocol (TS 38.413) |
| Reference point | Logical interface between functions; may share physical transport |
| S1-MME / S1-U | eNodeB–MME control (S1AP) / eNodeB–SGW user plane (LTE) |
| S1AP | S1 Application Protocol (TS 36.413) |
| S6a | MME–HSS Diameter interface (LTE, TB-4) |
| SCTP | Stream Control Transmission Protocol (S1AP/NGAP transport) |
| SEPP | Security Edge Protection Proxy (5G inter-PLMN SBI mediation) |
| SIGTRAN | IP transport of SS7 signalling (e.g., M3UA/SCTP) |
| TB-1…TB-5 | Trust boundaries: air, RAN-internal, RAN–core, core/home, inter-operator |
| Um / Uu | GSM air interface / UMTS-LTE-NR air interface |
| X2 / Xn | LTE / NR inter-base-station interfaces |

## 18. Technical Interview Questions

1. List the interfaces by boundary TB-1…TB-5 for LTE and for 5G SA, and give one security property and one residual risk per boundary.
2. S1AP (TS 36.413) and NGAP (TS 38.413) specify procedures. Why does that not settle TB-3 security? What must an assessor verify in deployment?
3. Distinguish subscriber AKA, AS/NAS session contexts, and domain/peer security. Which adversary class targets each?
4. Why can perfect TB-3/TB-4 protection coexist with a serious TB-1 finding (LTE initial attach)? Why can perfect TB-1 SUCI coexist with a serious TB-4 finding (SBI authorisation)?
5. Place SS7/MAP interconnection abuse, false-eNodeB IMSI elicitation, and CU/DU F1 exposure on the boundary map with owners.
6. In NSA, which interface set governs identity handling, and what error follows from analysing NR interfaces instead?
7. What evidence converts "S1 unencrypted" from a slogan into a professional TB-3 finding?

## 19. Knowledge Assessment

**Short answers:**

1. Which boundary does S6a cross, and what does it carry?
2. Which protocol runs on N2, and over which transport association?
3. F1 sits on which boundary, and what changes security-wise when a gNodeB is CU/DU-split?
4. Name the user-plane interface on which NR traffic reaches the UPF.

**Applied:**

5. A report's executive summary reads: "IMSI-catcher exposure confirmed via unprotected core signalling." Rewrite it into boundary-exact findings with adversary classes and evidence grades.
6. Operator Fictional-01 deploys SUCI correctly but has flat, unmonitored SBI. Using TB-1/TB-4 separation, write the two-paragraph assessment conclusion a professional reviewer should issue.

**Answer-key outline:** (1) TB-4; auth vectors/subscriber data MME↔HSS. (2) NGAP; SCTP association to AMF. (3) TB-2; adds CU–DU transport/platform trust while UE-facing termination unchanged. (4) N3 (GTP-U). (5) Separate TB-1 (false-cell conditions per generation) from TB-3/TB-4 transport findings; grade each; assign owners. (6) TB-1 permanent-identity surface closed as specified (conditions noted); TB-4 SBI governance finding stands independently with discovery/authorisation/certificate remediation — neither offsets the other.

## 20. Summary

Every cellular interface is a trust decision. Um/Uu (TB-1) is where false cells act and where generational identity procedures decide exposure; Abis/Iub/X2/Xn/F1-class links (TB-2) and A/Iu/S1/NG links (TB-3) carry infrastructure-transport risk; MAP/S6a/SBI flows (TB-4) carry vector and subscriber-data risk; interconnection/roaming paths (TB-5) carry governance risk. Specifications provide mechanisms at each reference point, but deployment realisation — profiles, certificates, segmentation, monitoring — decides the residue, and S1AP/NGAP-style Stage-3 detail must never be confused with domain-security assurance. The professional habit this lesson instils is boundary-exact reporting: name the boundary, the adversary, the evidence grade, and the owner — and never let strength at one boundary launder weakness at another.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.413, *Evolved Universal Terrestrial Radio Access Network (E-UTRAN); S1 Application Protocol (S1AP)* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36413.htm
2. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38413.htm
3. 3GPP TS 36.300, *E-UTRA and E-UTRAN Overall description; Stage 2* — https://www.3gpp.org/ftp/Specs/html-info/36300.htm
4. 3GPP TS 36.401, *E-UTRAN Architecture description* — https://www.3gpp.org/ftp/Specs/html-info/36401.htm
5. 3GPP TS 38.300, *NR and NG-RAN Overall description; Stage-2* — https://www.3gpp.org/ftp/Specs/html-info/38300.htm
6. 3GPP TS 38.401, *NG-RAN Architecture description* — https://www.3gpp.org/ftp/Specs/html-info/38401.htm
7. 3GPP TS 23.401, *GPRS enhancements for E-UTRAN access* (EPS Stage-2) — https://www.3gpp.org/ftp/Specs/html-info/23401.htm
8. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
9. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
10. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm

**Research context**

11. SS7/MAP interconnection research, LTE false-base-station research, and 5G SBI/SEPP deployment research are reviewed with full, verified citations in Modules 06, 08, 14, and 15. No prevalence claim about any commercial network is made in this lesson.

---
