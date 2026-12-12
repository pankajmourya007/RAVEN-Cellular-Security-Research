# Lesson 04: Core Transport — NGAP, GTP-U, PFCP, SCTP

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe the roles of NGAP (N2), GTP-U (N3 and EPS S1-U/S5/S8 user plane), PFCP (N4), and SCTP (transport beneath NGAP) in the 5G/EPS core at block level.
2. State each protocol's own security features (if any), the transport protection expected around it, and its trust boundary (TB-2/TB-3/TB-4).
3. Explain why these protocols carry *no subscriber-identity material* in normal operation (identity-light), and what they do carry that matters (session context, keys indirectly, topology/configuration truth).
4. Analyse documented weakness classes at research level (unguarded exposure, topology disclosure, configuration errors, implementation defects) with implementation-dependent grading.
5. Distinguish transport-layer findings from TB-1 presentation findings in reporting lanes.
6. Evaluate claims that "5G core protocols are encrypted" against specification reality (per-interface, per-deployment protection).

## 2. Introduction

Beneath the NAS/RRC messages of Lessons 02–03 lies an IP transport fabric: NGAP over SCTP between RAN and AMF, GTP-U tunnels between RAN and UPF (and, in EPS, among SGW/PGW peers), PFCP between SMF and UPF. These protocols are the plumbing through which contexts, sessions, and traffic are set up. They rarely carry identities; they carry the power to *affect* sessions and to reveal topology. Their security is therefore a domain-security and configuration discipline (TB-3/TB-4) whose findings must never be filed as IMSI-catcher results.

## 3. Technical Background

### 3.1 Protocol roles (verified specification anchors)

- **NGAP** (TS 38.413, *NG-RAN; NG Application Protocol*) over **SCTP**: N2 signalling between gNodeB and AMF (UE context, NAS relay, paging, handover, security context messages).
- **GTP-U** (TS 29.281, *GPRS Tunnelling Protocol User Plane (GTPv1-U)*): user-plane tunnelling on N3 (gNodeB↔UPF) and EPS equivalents (S1-U/S5/S8).
- **PFCP** (TS 29.244, *Interface between the Control Plane and the User Plane nodes*): N4 between SMF and UPF (session establishment, forwarding rules, usage reporting).
- **SCTP** (IETF standard, referenced by 3GPP): message-oriented, multi-stream reliable transport beneath NGAP (and S1AP).

### 3.2 Security features at property level

- **NGAP:** application protocol without end-to-end subscriber cryptography; its security derives from the transport (IPsec profiles/segmentation per operator domain-security policy) and from peer trust in the core. It relays NAS (already protected or unprotected per phase) and delivers AS key material (custody arrow).
- **GTP-U:** encapsulation only; no inherent confidentiality/integrity. Protection (if any) is deployment-level (IPsec/DTLS profiles) or application-level above it. Traffic-plane exposure is a confidentiality finding, not an identity finding.
- **PFCP:** control of user-plane rules; protection likewise deployment-level; an exposed N4 is a high-impact infrastructure finding (session manipulation, usage-record integrity).
- **SCTP:** transport with its own association-hold and multihoming properties, no cryptographic protection by itself; IPsec is the usual companion.

### 3.3 What these protocols carry that matters

Topology (node addressing, association relationships), session context (tunnel endpoints, QoS parameters), usage records (billing-relevant), and key-delivery relationships (NGAP/S1AP messages carrying AS material). Identity-light does not mean security-irrelevant: it means the adversary models are C/D/E (infrastructure/data), not B (false cell).

### 3.4 Configuration truth and documentation asymmetry

Specifications mandate or profile protection for defined inter-domain cases while intra-domain protection is operator-policy (Module 01 Lesson 05). Reports must therefore state the *realised* profile per interface (verified by artefact), never "the protocol is secure" or "the core is encrypted" as such.

## 4. Architecture and Internal Working

### 4.1 Layering and peer relationships

NGAP/SCTP/IP: gNodeB (N2 peer) ↔ AMF (N2 peer). GTP-U/UDP/IP: gNodeB ↔ UPF (N3), and EPS counterparts (eNodeB ↔ SGW ↔ PGW over S1-U/S5/S8). PFCP/UDP/IP: SMF ↔ UPF (N4). In EPS: S1AP/SCTP (eNodeB ↔ MME), GTPv2-C for control (S11/S5/S8), GTP-U for user plane (TS 29.281 applies to GTPv1-U; GTPv2-U heritage per EPS specs).

### 4.2 Key and context movement

AS key material moves AMF→gNodeB over N2 (NGAP initial-context/security-mode messages; Module 04 Lesson 04 custody arrows). PFCP configures where user traffic is forwarded and what is measured. GTP-U carries the traffic those rules direct. None of these protocols contain the subscriber's long-term key or AKA material.

### 4.3 Segmentation and domain security in practice

Typical operator patterns: core signalling networks separated from user-plane networks; IPsec/IKE-profile protection on inter-site links; NDS/IP heritage for EPS; TLS/SBI for service-based interfaces (Lesson 05). The assessor's artefact set: interface inventory, profile/certificate state, segmentation diagrams, association peer lists, firewall/filter rules summaries.

### 4.4 Interworking views

N26 (AMF↔MME) context transfer, EPS↔5GS session mapping, and roaming variants (S8 GTP, SEPP-mediated SBI) place these protocols on TB-4/TB-5 paths whose protection is deployment-dependent. Identity handling over them is translation custody (Module 01 Lesson 07), separately governed.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph RAN5["NG-RAN"]
        GNB["gNodeB"]
    end
    subgraph C5["5GC"]
        AMF["AMF"]
        SMF["SMF"]
        UPF["UPF"]
    end
    DN["Data network"]
    GNB -->|"N2: NGAP over SCTP (TB-3)"| AMF
    GNB -->|"N3: GTP-U (user plane)"| UPF
    SMF -->|"N4: PFCP (control)"| UPF
    UPF -->|"N6"| DN
    AMF <-->|"NAS relay (protected segments)"| GNB
```

*Figure 1 — N2/N3/N4 protocol placement (blocks only).*

```mermaid
flowchart TB
    subgraph LAYERS["Protection layers (property view)"]
        direction TB
        P1["Transport/domain security (IPsec, TLS, segmentation)<br/>deployment-dependent"]
        P2["Protocol features (none cryptographic in NGAP/GTP-U/PFCP/SCTP themselves)"]
        P3["Application/NAS security above (selective, UE-facing)"]
    end
    NOTE["Assessment artefact = realised profile per interface,<br/>never a generation label"]
    LAYERS ~~~ NOTE
```

*Figure 2 — Where core-transport security actually lives.*

## 6. Cellular Technologies Involved

5G SA (NG/N3/N4), EPS (S1/S11/S5/S8), interworking (N26/S8 roaming), transport ecosystems (IP/IPsec/TLS/SCTP), and virtualised core environments (platform security, Module 14).

## 7. Protocols and Interfaces

Verified anchors: TS 38.413 (NGAP), TS 29.281 (GTPv1-U), TS 29.244 (PFCP), TS 36.413 (S1AP) and TS 33.401/33.501 (security architecture around these interfaces). SCTP is referenced as IETF transport; 3GPP security treatment is via NDS/IP profiles in the 33.2xx series heritage (domain-security family, referenced at role level).

## 8. Authentication and Security Mechanisms

| Protocol | Own crypto | Expected outer protection | Peer authentication | Boundary |
| --- | --- | --- | --- | --- |
| NGAP/SCTP | None | IPsec/segmentation per policy | Transport-level | TB-3 |
| GTP-U | None | IPsec/DTLS per policy or app-layer | Transport-level | TB-3 (user plane) |
| PFCP | None | IPsec/TLS per policy | Transport-level | TB-4 |
| SCTP | None | IPsec companion | Transport-level | TB-3 |

## 9. Attack Surface Analysis

1. **CT-1 Unprotected transport exposure:** plaintext signalling/traffic on operator paths (C-lane).
2. **CT-2 Topology disclosure:** addressing/association data inferable from exposed paths.
3. **CT-3 Key-delivery path custody:** NGAP/S1AP carrying AS material.
4. **CT-4 User-plane interception:** GTP-U exposure (confidentiality finding; not identity).
5. **CT-5 PFCP rule manipulation:** session steering/usage-record integrity (high impact infrastructure).
6. **CT-6 Association/peer misconfiguration:** rogue peers inside the domain (C-lane).
7. **CT-7 Implementation defect classes:** parser/state handling (per vendor, reported in research).

## 10. Threat Model

- **C (infrastructure intruder):** transport position or peer misconfiguration → CT-1…CT-6.
- **D/E (signalling/data):** SBI-adjacent stores, usage records, topology knowledge.
- **B (false cell):** not a core-transport adversary; its absence of NGAP/SCTP association is the forensic discriminator (Module 03 Lesson 05).
- **F/T-7:** device-side only.
- **Assumptions under test:** realised profiles, segmentation, peer authentication, certificate lifecycle, and rule/filter governance.

## 11. Documented Vulnerabilities and Research

- **Standardised:** protection is profile/policy-based; protocols themselves carry no subscriber crypto (TS 33.401/33.501 domain-security context; TS 38.413/29.281/29.244 protocol scope).
- **Documented class:** exposed operator interfaces and misconfigured transport have been reported in telecom-security research and operator guidance as infrastructure findings; per-estate evidence required.
- **Implementation-dependent:** parser/state defects, association handling.
- **Negative:** no documented consensus that these protocols provide TB-1 identity protection or that their hardening affects false-cell ceilings.

## 12. Offensive Security Research Perspective

Analytical questions: which interface, which realised profile, which peer list, which segmentation, which custody arrow? Findings are C/D/E-lane unless they literally involve UE presentation (they do not).

## 13. Defensive Security Analysis

- Transport/domain protection verification by audit (profiles, certs, expiry, peers).
- Segmentation between control/user planes and between domains.
- Key-delivery path hardening and access control.
- PFCP/GTP-U rule and filter governance; usage-record integrity.
- Peer authentication policy and association monitoring.

## 14. Detection and Mitigation

- Signals: association/peer anomalies, certificate failures, rule-change anomalies, unexpected tunnel endpoints, profile drift.
- Limits: faults and maintenance confound; no UE-visible signal exists for these lanes.
- Order: verify protection → segment → monitor associations/rules → incident playbooks.

## 15. Research Exercise

1. Complete the protocol table (role, own crypto, outer protection, peer auth, boundary, TB).
2. Map CT-1…CT-7 to owners and artefacts.
3. Rewrite: "5G core traffic is encrypted"; "GTP-U is a subscriber-identity protocol"; "NGAP exposure is an IMSI-catcher risk".
4. Draft the five-question domain-security audit for fictional Operator Fictional-01 (N2, N3, N4, S6a/Nudm, roaming S8/SEPP).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**.

### Scenario A

N2 at one site lacks the specified IPsec profile (fictional): TB-3 finding, C-lane, transport owner; no TB-1 implication.

### Scenario B

GTP-U exposure on a backhaul segment: confidentiality finding for user traffic; report does not call it identity exposure.

### Scenario C

PFCP firewall rule allows a lab host: high-impact TB-4 rule-governance finding.

### Scenario D

Association peer list contains an unplanned node: C-lane investigation (possible compromise), not a false-cell claim.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| GTP-U | User-plane tunnelling protocol |
| N2/N3/N4 | RAN↔AMF control / RAN↔UPF user / SMF↔UPF control reference points |
| NGAP | NG application protocol |
| PFCP | Packet Forwarding Control Protocol |
| SCTP | Stream Control Transmission Protocol |
| Domain security | Operator-internal protection policy (profiles, segmentation) |

## 18. Technical Interview Questions

1. Place NGAP, GTP-U, PFCP, SCTP on the 5G reference-point map.
2. Which of them carries AS key material, and which custody arrow does that involve?
3. Why are these protocols identity-light, and which lanes own their findings?
4. What artefact proves a protection is realised (vs. intended)?
5. How does a false cell's protocol absence help attribution?
6. Which implementation defect classes are plausibly vendor-scoped here?
7. Evaluate "the 5G core is encrypted" against Figure 2.

## 19. Knowledge Assessment

**Short answers:**

1. Which TS specifies NGAP?
2. Which TS specifies PFCP?
3. Which protocol carries user-plane tunnels on N3?
4. Which transport does NGAP use?

**Applied:**

5. Classify: (a) unauthenticated SCTP association to AMF; (b) GTP-U plaintext; (c) PFCP rule overwrite; (d) NGAP initial context with AS keys.
6. Write the 80-word correct statement for "protect the core transport", naming per-interface artefacts.

**Answer-key outline:** (1) TS 38.413. (2) TS 29.244. (3) GTP-U (TS 29.281). (4) SCTP. (5) (a) C-lane peer auth; (b) user-plane confidentiality; (c) TB-4 rule integrity; (d) key-delivery custody. (6) Per-interface realised profiles, segmentation, peer auth, monitoring; no generation verdict.

## 20. Summary

Core transport protocols (NGAP/SCTP, GTP-U, PFCP) provide plumbing without subscriber cryptography: identity-light but security-relevant through key-delivery custody, topology, user-plane confidentiality, and rule integrity. Their findings belong to infrastructure/data lanes; their protection is verified per interface by artefacts. Together with Lessons 01–03 they complete the protocol-structure foundation for Lesson 05's interworking/IMS/service-based-interface security.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38413.htm
2. 3GPP TS 29.281, *General Packet Radio System (GPRS) Tunnelling Protocol User Plane (GTPv1-U)* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/29281.htm
3. 3GPP TS 29.244, *Interface between the Control Plane and the User Plane nodes* (PFCP; Release 14 onward) — https://www.3gpp.org/ftp/Specs/html-info/29244.htm
4. 3GPP TS 36.413, *E-UTRAN; S1 Application Protocol (S1AP)* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36413.htm
5. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
6. 3GPP TS 33.401, *SAE Security architecture* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/33401.htm

**Research context**

7. Core-interface exposure research and operator security guidance are reviewed with full, verified citations in Modules 08, 14, and 15. No estate-specific finding is asserted here.

---
