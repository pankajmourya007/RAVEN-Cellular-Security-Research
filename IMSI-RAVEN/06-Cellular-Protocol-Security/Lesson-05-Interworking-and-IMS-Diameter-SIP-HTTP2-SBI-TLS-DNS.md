# Lesson 05: Interworking and IMS — Diameter, SIP, HTTP/2 SBI, TLS, DNS

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe the roles of Diameter (EPS/roaming AAA signalling), SIP (IMS session control), HTTP/2-based SBI (5GC service interfaces), TLS (SBI and other IP protection), and DNS (node/peer discovery) at block level.
2. State for each protocol what protection exists in the specification, what protection is deployment-dependent, and which trust boundary it crosses.
3. Explain why these protocols are where inter-operator and inter-function trust becomes concrete (TB-4/TB-5), and how SEPP mediation changes the 5G SBI case.
4. Analyse documented weakness classes (message-origin trust in legacy Diameter/MAP interconnection, DNS-based discovery integrity, SIP identity/registration trust, TLS deployment errors) with evidence grading.
5. Keep lanes: none of these protocols is a TB-1 false-cell mechanism, but each can carry or expose identity-adjacent data (location, registration, service context).
6. Write the per-protocol assurance questions an assessor would ask of a fictional operator, with artefacts.

## 2. Introduction

The radio lessons (01–04) ended at the core's doorstep. This lesson enters the signalling fabric where subscribers' data, locations, and service sessions are actually managed: Diameter between core nodes and across roaming partners (TS 29.272 family), SIP session control for IMS voice and services (TS 24.229 family), HTTP/2 service-based interfaces among 5G network functions (TS 29.500 family), TLS as the protection layer (with the NDS authentication framework in TS 33.310), and DNS as the discovery glue (TS 29.303).

The security thesis is the same as Lesson 04's, one layer up: these protocols carry little or no end-subscriber cryptography of their own; assurance comes from network-domain protection, peer authentication, and governance of where messages may come from. Failures here are infrastructure/data findings (Adversaries C/D/E), historically significant (MAP/Diameter interconnection abuse) yet categorically different from TB-1 identity elicitation.

## 3. Technical Background

### 3.1 Protocol roles (verified anchors)

- **Diameter** (TS 29.272, *EPS; MME and SGSN related interfaces based on Diameter protocol*; plus S6a/HSS and roaming S8-class interfaces treated in Module 01/04): AAA-style signalling carrying authentication vectors, subscription data, location/registration updates, and roaming policy. Own crypto: TLS/IPsec optional per deployment; message-level security largely absent in practice; trust historically peer-based.
- **SIP / SDP** (TS 24.229, *IP multimedia call control protocol based on SIP and SDP; Stage 3*): session signalling for IMS services (VoLTE/VoNR), registration binding identities to contacts, media negotiation. Security relevant: identity headers (asserted/network-provided), registration state, and the fact that SIP traverses multiple operator/application peers (P-CSCF/S-CSCF-class roles named only).
- **HTTP/2 SBI** (TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*): REST-style service operations among NFs (Nudm, Nausf, Namf...). Security via TLS and OAuth-style authorisation in defined cases; discovery via NRF.
- **TLS** (with NDS/AF in TS 33.310, *NDS; Authentication Framework*): transport-layer confidentiality/integrity and certificate-based peer authentication for SBI and other IP interfaces.
- **DNS** (TS 29.303, *Domain Name System Procedures; Stage 3*): resolves service/NF/realm names to addresses in core and interworking contexts; DNSSEC availability is deployment-dependent.

### 3.2 Trust model summary

| Protocol | End-subscriber crypto? | Typical protection | Peer trust source | Boundary |
| --- | --- | --- | --- | --- |
| Diameter | No | TLS/IPsec per profile; topology filtering | Roaming agreements + domain security | TB-4/TB-5 |
| SIP | Partial (AKA via IMS registration mechanisms at property level; identity headers) | TLS on hops; trust domains | Operator/application trust | TB-4/TB-5 |
| HTTP/2 SBI | No | TLS (+ authorisation in defined cases) | Certificates + NRF discovery + SEPP inter-PLMN | TB-4/TB-5 |
| TLS | n/a | Itself | Certificate/PKI (NDS/AF) | Transport |
| DNS | n/a | DNSSEC where deployed | Zone authority | Discovery |

### 3.3 Why scope matters

A Diameter or SIP finding concerns operator signalling and service context; an SBI finding concerns service interaction and data; a DNS finding concerns discovery integrity. None is about a UE camped on a false cell. Reports that merge them with TB-1 claims double-count risk and misdirect remediation (Module 05 Lesson 06 row-citation discipline applies).

## 4. Architecture and Internal Working

### 4.1 Diameter in EPS and roaming

Peers: MME↔HSS (S6a), MME/SGSN↔HSS heritage, visited↔home for roaming policy (S6d/S8-adjacent). Messages: authentication information, update location, subscriber data, and cancellation classes (named at role level only). Security properties: peer-to-peer authentication of Diameter nodes by configuration, optional TLS/IPsec, and filtering of which operations may come from which realms. Documented weakness class: unconstrained peer trust at interconnection (the SS7/MAP lineage extended to Diameter; Module 03 history lesson's governance record applies). Findings are TB-5 governance, D-lane.

### 4.2 SIP and IMS

Roles (names only): P-CSCF (UE-facing proxy), I-CSCF (entry), S-CSCF (serving registration/session control), application servers, plus HSS interactions. Registration binds a public identity (e.g., MSISDN-linked IMPI/IMPU roles) to contact addresses; IMS AKA mechanisms run at property level in registration (IPsec/TLS hop protection commonly deployed). Security-relevant properties: asserted-identity headers must be trusted only within the operator's trust domain; inter-operator SIP interconnection crosses TB-5 with contractual + filtering trust; application servers (voice mail, VCC heritage) extend the trust graph. Weakness classes documented in research: identity-header spoofing across permissive peering, registration-state abuse, and DoS (flooding) classes. Grading is deployment-dependent.

### 4.3 HTTP/2 SBI

Peers: any two NFs via service operations (e.g., AMF↔AUSF/UDM, SMF↔PCF). Protection: TLS with certificate-based mutual authentication (NDS/AF-managed PKI, TS 33.310) within the PLMN; OAuth-style authorisation in defined inter-PLMN/advanced cases; discovery via NRF (authorisation-aware in later releases); SEPP for inter-PLMN. Weakness classes: certificate lifecycle failures, over-broad authorisation, NRF discovery exposure, topology disclosure via API error/headers in misconfigured deployments (implementation-dependent; Module 14 covers deployment).

### 4.4 TLS and DNS as shared substrates

TLS findings are shared across all SBI/SIP/Diameter deployments: certificate validity/chain/identity checks, version/config hygiene, and PKI trust-store governance (NDS/AF). DNS findings affect discovery: cache poisoning/DNSSEC absence where not deployed, zone-authority compromise, and resolver trust in core networks. Both are platform/assurance lanes; neither is subscriber-identity presentation.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph HOMEOP["Home PLMN"]
        direction TB
        HSS["HSS / UDM"]
        SBIH["NFs via SBI (TLS)"]
        IMSH["IMS core (SIP roles)"]
        PKI["NDS/AF PKI (TS 33.310)"]
        DNSH["DNS (TS 29.303)"]
        SBIH --> HSS
        IMSH --> HSS
        PKI -.-> SBIH
        DNSH -.-> SBIH
    end
    subgraph VISOP["Visited / peer PLMN"]
        direction TB
        MMEV["MME / AMF serving"]
        SBI2["SBI / Diameter edge"]
        IMS2["IMS / SIP peers"]
        MMEV --- SBI2
    end
    HSS <-->|"Diameter roaming (TB-5)"| SBI2
    IMSH <-->|"SIP interconnection (TB-5)"| IMS2
    SBIH <-->|"SEPP-mediated SBI (TB-5, later releases)"| SBI2
```

*Figure 1 — Inter-operator signalling fabric: Diameter, SIP, and SBI paths across TB-5, each with its own protection model.*

```mermaid
flowchart TB
    subgraph STACK["Protection stack for any of these protocols"]
        direction TB
        APP["Application protocol semantics<br/>(Diameter/SIP/SBI)"]
        SEC["Security layer: TLS/IPsec + peer auth<br/>+ authorisation/filtering policy"]
        GOV["Governance: peer inventory, agreements,<br/>certificates lifecycle, discovery control"]
    end
    NOTE["Assessor artefact chain: inventory → profile state → peer policy → monitoring"]
    STACK ~~~ NOTE
```

*Figure 2 — Assurance stack: governance and peer policy decide what the security layer achieves.*

## 6. Cellular Technologies Involved

EPS/EPC (Diameter), IMS voice over LTE/5G (SIP), 5GC service architecture (HTTP/2 SBI), roaming (TB-5 variants: legacy MAP, Diameter, SEPP-mediated SBI), PKI ecosystems, and DNS infrastructure. Interworking heritage (VCC, SRVCC-class continuity) extends the SIP trust graph but changes no identity-regime ceiling.

## 7. Protocols and Interfaces

Verified anchors: TS 29.272 (Diameter MME/SGSN interfaces), TS 24.229 (SIP/SDP IMS call control), TS 29.500 (SBI Stage 3), TS 33.310 (NDS/AF), TS 29.303 (DNS procedures). Additional context: TS 23.501/23.228 (IMS architecture) and TS 33.401/33.501 (security architecture). Module 01 Lesson 05 maps boundaries; this lesson assigns assurance questions.

## 8. Authentication and Security Mechanisms

- **Diameter:** node-level peer trust, optional transport protection, operation filtering; no end-subscriber cryptography.
- **SIP/IMS:** IMS registration security (AKA mechanisms, hop protection), identity-header trust within domains, interconnection policy.
- **SBI:** mutual TLS, authorisation in defined cases, SEPP inter-PLMN mediation.
- **TLS substrate:** X.509 certificate validation and trust anchors (NDS/AF).
- **DNS:** DNSSEC where deployed.

The common structural fact: *subscriber authentication happened at the access layer (Modules 04); these protocols protect or expose service/data context, not the subscriber's AKA secret.*

## 9. Attack Surface Analysis

1. **IS-1 Diameter peer/operation exposure (TB-5).** Unauthorised operation classes from peers (location/registration/subscriber-data context). D-lane, governance-owned.
2. **IS-2 SIP peering trust.** Asserted-identity spoofing, registration abuse, flooding (per deployment).
3. **IS-3 SBI authorisation/certificate failures.** Over-broad tokens, expired/unauthorised certs, NRF discovery exposure (platform lane).
4. **IS-4 TLS/PKI substrate.** Trust-anchor governance, mis-issuance-class risks (governance).
5. **IS-5 DNS discovery integrity.** Zone/resolver trust.
6. **IS-6 Topology disclosure.** Error surfaces/headers/peer lists revealing internal structure (minimisation item).
7. **IS-7 IMS application trust graph.** Third-party/application-server peering permissiveness.

## 10. Threat Model

- **D (signalling/data intruder):** IS-1, IS-5, IS-6 via interconnection or discovery reach.
- **E (insider/platform):** IS-3, IS-4, IS-7 via service credentials/application access.
- **A (passive):** metadata observation on exposed signalling paths (user/data context, location-class updates) — measured per deployment.
- **B (false cell):** not a party to these protocols' trust; included only to forbid cross-lane merging.
- **F/T-7:** SIP client implementation on UE (IMS stack) as device class.
- **Assumptions under test:** peer inventory complete; filtering policy enforced; certificate lifecycle current; authorisation scopes minimal; DNSSEC/zone control per design; topology minimisation configured.

## 11. Documented Vulnerabilities and Research

- **Standardised structure:** Diameter/SIP/SBI/DNS/TLS roles per TS families cited.
- **Documented class (D-lane):** interconnection signalling abuse extended from SS7/MAP to Diameter in telecom-security research and industry advisories; grading per estate evidence (Modules 08/15).
- **Demonstrated:** SIP identity-header spoofing across permissive peering; TLS misconfiguration classes in operator assessments; DNS resolver/zone exposure classes in infrastructure research.
- **Implementation-dependent:** certificate lifecycle, authorisation breadth, topology disclosure, IMS application graph.
- **Negative:** no documented consensus that these protocols yield TB-1 permanent-identity elicitation; their data classes are location/registration/service context under separate legal governance.

## 12. Offensive Security Research Perspective

Analytical questions: which protocol, which peer, which operation class, which governance artefact, which lane? Which data class (location, registration, session, identity-adjacent) is implicated, and under which lawful framework is it handled (Module 11 boundaries)?

## 13. Defensive Security Analysis

- Peer/operation filtering and least-privilege at interconnection (Diameter/SIP).
- Mutual TLS with lifecycle-managed certificates; NRF authorisation; SEPP policy (SBI).
- PKI governance and trust-anchor review (NDS/AF).
- DNSSEC and zone control; resolver segregation.
- Topology minimisation at error/header surfaces.
- IMS application/server peering review.
- Monitoring per IS surface.

## 14. Detection and Mitigation

- Signals: operation-rate/peer anomalies, certificate failures, authorisation denials, DNS response anomalies, SIP registration/identity inconsistencies.
- Limits: interconnection baselines require agreement with partners; faults confound; no UE-visible signals.
- Order: inventory/peer policy → certificate/authorisation hygiene → DNS/PKI governance → monitoring → incident playbooks.

## 15. Research Exercise

1. Complete the §3.2 protocol table with citation families and one assurance artefact per row.
2. Map IS-1…IS-7 to lane, owner, and detection artefact.
3. Rewrite three claims: "Diameter roaming is secure because TLS exists"; "VoLTE SIP proves caller identity"; "HTTP/2 SBI exposure reveals SUPIs directly".
4. Draft the five inter-operator assurance questions for fictional Operator Fictional-01 (peer inventory, filtering, certificates, authorisation, monitoring).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic identifiers only).

### Scenario A

Diameter peer permitted an operation class outside agreement (fictional): TB-5 governance finding; remedy = filter + agreement review. No TB-1 claim.

### Scenario B

SIP peering inherits asserted-identity headers from an unauthorised peer (fictional): IMS trust finding; remedy = peering policy.

### Scenario C

SBI certificate expired on a redundant NF path (fictional): platform finding; remedy = lifecycle automation.

### Scenario D

DNS cache poisoning attempt on a core resolver without DNSSEC (fictional): discovery-integrity finding; remedy = DNSSEC/zone control.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| AAA class | Authentication/authorisation/accounting signalling family (Diameter heritage) |
| Asserted identity | SIP header claiming user identity, trusted only within defined domains |
| IMPI / IMPU | IMS private/public identity roles |
| NDS/AF | Network-domain security authentication framework (PKI for TLS) |
| SBI | Service-based interfaces (HTTP/2 over TLS) |
| SEPP | Inter-PLMN SBI security proxy |
| Topology hiding | Minimising internal structure disclosure in signalling |

## 18. Technical Interview Questions

1. For each protocol, state one protection that exists and one that is deployment-dependent.
2. Why are these protocols TB-4/TB-5 rather than TB-1 subjects?
3. What does SEPP mediate that plain SBI over TLS does not, at the inter-PLMN crossing?
4. How does SIP asserted-identity trust work in-domain vs. across interconnection?
5. Which PKI underpins SBI TLS, and what lifecycle artefacts does an assessor request?
6. Which data classes are implicated, and how do Module 11 governance boundaries apply?
7. Grade: "Diameter interconnection is the modern SS7." Where is that precise, where overstated?

## 19. Knowledge Assessment

**Short answers:**

1. Which TS specifies SIP/SDP-based IMS call control?
2. Which TS specifies SBI realisation?
3. Which TS specifies DNS procedures for EPS/5GS?
4. Which TS specifies the NDS authentication framework?

**Applied:**

5. Classify: (a) Diameter operation from unapproved peer; (b) SIP identity spoofing across peering; (c) SBI token scope too broad; (d) DNSSEC absent on a core zone.
6. Write the 100-word statement for "protect the service layer" naming per-protocol artefacts.

**Answer-key outline:** (1) TS 24.229. (2) TS 29.500. (3) TS 29.303. (4) TS 33.310. (5) (a) TB-5 governance; (b) IMS trust policy; (c) TB-4 platform; (d) discovery integrity. (6) Peer inventory + filter policy + certificate lifecycle + authorisation minima + DNS control + monitoring, per protocol.

## 20. Summary

The interworking/IMS/service layer (Diameter, SIP, HTTP/2 SBI, TLS, DNS) is where multi-domain trust becomes concrete. Specification gives structural roles and protection options; governance gives assurance. Findings here are infrastructure/data lanes with established historical caution (interconnection abuse) and modern structural answers (SEPP, authorisation, mutual TLS, DNSSEC) whose realisation is deployment-dependent. Lesson 06 now closes Module 06 with the methodology for evaluating such protocol-security claims from specifications and offline material.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/29500.htm
2. 3GPP TS 33.310, *Network Domain Security (NDS); Authentication Framework (AF)* (Release 6 onward) — https://www.3gpp.org/ftp/Specs/html-info/33310.htm
3. 3GPP TS 29.272, *Evolved Packet System (EPS); Mobility Management Entity (MME) and Serving GPRS Support Node (SGSN) related interfaces based on Diameter protocol* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/29272.htm
4. 3GPP TS 24.229, *IP multimedia call control protocol based on Session Initiation Protocol (SIP) and Session Description Protocol (SDP); Stage 3* (Release 5 onward) — https://www.3gpp.org/ftp/Specs/html-info/24229.htm
5. 3GPP TS 29.303, *Domain Name System Procedures; Stage 3* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/29303.htm
6. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (SEPP/SBI security context) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm

**Research context**

7. Interconnection signalling-abuse research, IMS/SIP security literature, and SBI/SEPP deployment analyses are reviewed with full, verified citations in Modules 08, 14, and 15. No estate-specific finding is asserted here.

---
