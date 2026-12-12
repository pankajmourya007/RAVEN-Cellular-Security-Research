# Lesson 04: Open RAN / O-RAN and Virtualised RAN Security

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe Open RAN/O-RAN architecture at property level: disaggregation into O-RU, O-DU, O-CU (CP/UP), RIC (near-RT and non-RT), with open interfaces (fronthaul, F1, E2, A1, O1, O2-class) named by role.
2. Identify the security-relevant properties of multi-vendor disaggregation: interface multiplication, trust boundary shifts, management/orchestration exposure, and supply-chain diversity.
3. Compare O-RAN security posture with traditional single-vendor RAN: what improves (visibility, interoperability, vendor diversity), what worsens or complicates (more interfaces, more trust anchors, integration complexity), and what stays invariant (TB-1 presentation rows, AKA walls).
4. Analyse the RIC's security position (xApps/rApps policy applications) as management-plane authority at property level.
5. Map O-RAN surfaces to the course's C/D/E lanes with owner-attributed findings.
6. Grade Open RAN security claims correctly ("Open RAN is more secure", "Open RAN is insecure", "Open RAN changes IMSI-catcher risk") per rows and artefacts.

## 2. Introduction

Open RAN is an architectural and market shift: RAN functions split into interoperable components from multiple vendors, connected by standardised open interfaces, with policy applications in RIC layers. Security analysis must avoid two symmetric errors - treating disaggregation as inherently safer (interoperability does not imply assurance) or inherently unsafe (complexity does not imply compromise). As throughout the Advanced module, the method is: name the interface, the trust boundary, the custody point, and the row.

O-RAN architecture details are cited at property level from the O-RAN Alliance's published architecture descriptions; this course does not reproduce their technical contents beyond role names.

## 3. Technical Background

### 3.1 Blocks and interfaces (role names only)

- **O-RU (radio unit), O-DU (distributed unit), O-CU-CP/O-CU-UP (centralised unit control/user planes).**
- **RIC:** non-RT (policy, A1 interface) and near-RT (E2 interface, xApps) - control-loop authority over RAN behaviour.
- **Management:** SMO (service management and orchestration) with O1 (management), O2 (cloud resources), and the O-Cloud platform.
- **Fronthaul:** O-RU↔O-DU split interface (lower-layer family at role level).

### 3.2 Security-relevant deltas vs. traditional RAN

| Property | Traditional (single-vendor) RAN | O-RAN disaggregated |
| --- | --- | --- |
| Interfaces | Vendor-internal, fewer exposed | Standardised, more inter-component interfaces |
| Trust anchors | Fewer vendors, integrated assurance | Multiple vendors, integration trust, SMO/RIC authority |
| Supply chain | Concentrated | Diversified but complex |
| Visibility/interoperability | Opaque | Higher (open specs) |
| Assurance burden | Vendor-integrated | Integrator + operator split |
| TB-1 presentation rows | unchanged | unchanged |
| AKA walls | unchanged | unchanged |

The last two rows are the course's non-negotiable: Open RAN changes infrastructure assurance, not identity presentation.

### 3.3 Interface security questions (property level)

For each named interface: peer authentication? transport protection? management authority? data classes? evidence artefact? This mirrors the Module 12 Lesson 02 boundary annotation applied to a disaggregated RAN.

### 3.4 RIC as management authority

Near-RT xApps influence handover, resource allocation, and policy. Security reading: policy-application authority is management-plane (C-lane) authority; its governance (who deploys xApps, with what review) is the artefact question. This is stated at property level only.

## 4. Architecture and Internal Working

### 4.1 Reference architecture (blocks)

O-RU ↔ O-DU (fronthaul) ↔ O-CU-CP/O-CU-UP (F1) ↔ 5GC (N2/N3). RIC near-RT attaches via E2 to DU/CU; non-RT attaches to SMO via A1; SMO manages via O1 and O-Cloud via O2.

### 4.2 Trust boundary annotation (course method)

- TB-1: UE↔O-RU air interface (unchanged rows: broadcast premise, P3 branch, AKA wall).
- TB-2 (RAN internal, now expanded): fronthaul, F1, E2, O1/O2, SMO, RIC deployments - multi-vendor interfaces with platform trust questions.
- TB-3: CU↔5GC (N2/N3) unchanged custody arrows.
- TB-4/TB-5: core/home and roaming - outside RAN disaggregation.

### 4.3 Multi-vendor custody

Each component vendor is a supply-chain trust anchor; the integrator composes; the operator owns configuration/policy. Findings name the custody holder per arrow (Module 11 Lesson 01 register logic) rather than "the RAN".

### 4.4 Claims grading

- "Open RAN is more secure" → returned: security is per-interface evidence; interoperability is not assurance.
- "Open RAN is insecure" → returned: complexity is not compromise; per-finding evidence required.
- "Open RAN changes IMSI-catcher risk" → refuted for TB-1 rows (unchanged); possible movement only in C/D-lane rows via management/supply-chain surfaces, graded separately.

## 5. Architecture Diagram

```mermaid
flowchart LR
    UE["UE"] --> RU["O-RU"]
    RU -->|"fronthaul (TB-2)"| DU["O-DU"]
    DU -->|"F1 (TB-2)"| CUCP["O-CU-CP"]
    DU --> CUUP["O-CU-UP"]
    CUCP -->|"N2 (TB-3)"| AMF["AMF"]
    CUUP -->|"N3 (TB-3)"| UPF["UPF"]
    RIC["Near-RT RIC (xApps)"] -->|"E2 (TB-2)"| DU
    RIC --> CUCP
    NRIC["Non-RT RIC (rApps)"] -->|"A1"| RIC
    SMO["SMO"] -->|"O1/O2"| RIC
    SMO --> DU
    SMO --> CUCP
```

*Figure 1 - O-RAN blocks with boundary labels. The expanded TB-2 zone is where this lesson's findings live.*

```mermaid
flowchart TB
    subgraph INV["Invariant rows"]
        direction TB
        I1["TB-1 presentation (all regimes rules)"]
        I2["AKA walls"]
        I3["Broadcast premise"]
    end
    subgraph VAR["Disaggregation-affected rows"]
        direction TB
        V1["Platform and interface assurance"]
        V2["Management/orchestration authority"]
        V3["Supply-chain trust"]
    end
    INV ~~~ VAR
```

*Figure 2 - Invariant vs. affected rows.*

## 6. Cellular Technologies Involved

NR RAN split (TS 38.401 lineage context for CU/DU), O-RAN interfaces at role level, 5GC SBA connectivity, O-Cloud/virtualisation, and the UE-facing procedures of Modules 02-06 (unchanged).

## 7. Protocols and Interfaces

NGAP (TS 38.413) remains the N2 anchor; O-RAN interfaces are named by role only (no stage-3 content reproduced). SBI/PKI context for management links parallels Lesson 03 (TS 29.500/33.310 families referenced at role level). No configuration procedures are given.

## 8. Authentication and Security Mechanisms

Peer authentication per interface (role-level), transport protection, component identity in supply chain, and management authorisation for SMO/RIC actions. Subscriber AKA remains separate (UE↔AMF/UDM). The distinction is the same as Lesson 03's, applied to RAN.

## 9. Attack Surface Analysis

- OR-1 fronthaul interface surface.
- OR-2 F1/E2 control surfaces.
- OR-3 SMO/O1/O2 management surface.
- OR-4 RIC policy-application surface.
- OR-5 O-Cloud platform surface.
- OR-6 Supply-chain/integration surface.
- OR-7 Claim surface (Open-RAN-as-security-property).
Controls in §13.

## 10. Threat Model

- **C-lane:** multi-vendor components, SMO/RIC authority, O-Cloud platform (OR-1…OR-5).
- **D-lane:** service/interconnection reach via management interfaces.
- **E-lane:** data stores/logs at SMO/platform.
- **Supply-chain (G-adjacent):** component provenance/integration (OR-6).
- **B-lane:** unchanged; false-cell model unaffected by RAN disaggregation (TB-1 rows invariant).
- **Assumptions under test:** per-interface peer protection; component provenance; xApp governance; management least privilege; platform isolation.

## 11. Documented Vulnerabilities and Research

- O-RAN Alliance publishes security-related specifications and architecture descriptions (public industry standard body; property-level use only here).
- Demonstrated/analysed: management-interface exposure, multi-vendor integration trust, xApp policy risk, platform isolation classes in telecom-cloud and general cloud-native research.
- Documented class: operator guidance on O-RAN security controls.
- Implementation-dependent: every per-deployment assurance claim.
- Negative: no consensus that Open RAN changes TB-1 identity presentation or AKA walls; claims otherwise are returned.

## 12. Offensive Security Research Perspective

Ask per interface: peer? protection? authority? data? artefact? Then ask the meta-question: does the claim concern infrastructure assurance (C/D/E) or identity presentation (TB-1)? Misplacement across that line is the module's recurring error class.

## 13. Defensive Security Analysis

- Per-interface protection verification (profile/certificate/segmentation).
- Component provenance and signed software.
- xApp lifecycle governance (review, least privilege, monitoring).
- SMO/O1/O2 least privilege and audit.
- O-Cloud isolation evidence.
- Integration test summaries for the composed stack.

## 14. Detection and Mitigation

Signals: certificate/profile drift across new interfaces; unexpected xApp policy changes; orchestrator access anomalies; component integrity alerts. Limits: multi-vendor baselines are new and complex; audit-driven detection dominates. Mitigation order: interface inventory/assurance → provenance → policy governance → monitoring.

## 15. Research Exercise

1. Annotate the O-RAN block diagram with TB-1…TB-5 and one security question per interface.
2. Build a ten-line surface register OR-1…OR-7 (some repeated) with owners and artefacts.
3. Grade five claims: (a) "Open RAN eliminates vendor lock-in risk"; (b) "Fronthaul protection is an operator-policy row"; (c) "xApps are management-plane software and need governance"; (d) "Open RAN makes IMSI catchers easier"; (e) "RIC can alter handover policy".
4. Write the cross-vendor integration assurance question set (five questions, artefacts).

## 16. Example Scenarios

### Scenario A - Interface without peer protection

Fronthaul transport lacks the profile claimed in design (fictional): C-lane finding, owner RAN/transport. **Lesson:** per-interface evidence.

### Scenario B - xApp policy drift

An xApp changes handover weights without change record (fictional): OR-4 governance finding. **Lesson:** RIC is authority.

### Scenario C - Claim correction

"Open RAN improves IMSI-catcher resistance (vendor diversity)" corrected: TB-1 rows unchanged; C-lane surface changes graded separately. **Lesson:** row preservation.

### Scenario D - Provenance gap

Unsigned image in DU supply chain (fictional): OR-6, provenance remediation.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| xApp / rApp | Near-RT / non-RT policy application (management authority) |
| E2 / A1 / O1 / O2 | RIC and management interfaces (role names) |
| Fronthaul | RU↔DU split interface |
| O-Cloud | Hosting platform for virtualised RAN functions |
| SMO | Service management and orchestration |
| Integration trust | Assurance burden of composing multi-vendor components |

## 18. Technical Interview Questions

1. Name the O-RAN blocks and interfaces by role.
2. Which interfaces expand TB-2, and what question does each raise?
3. Why is "more vendors" neither more nor less secure by itself?
4. What authority does the RIC hold, and in which lane does it live?
5. Which rows are provably unchanged by disaggregation?
6. What evidence package would support a per-interface assurance claim?
7. How do supply-chain and platform surfaces interact for an O-Cloud deployment?

## 19. Knowledge Assessment

**Short answers:**

1. Which interface connects RIC to DU/CU?
2. Which interface carries SMO management?
3. Which row set is invariant?
4. Which surface covers xApp governance?

**Applied:**

5. Classify: (a) unsigned DU image; (b) E2 authorisation over-broad; (c) claim "Open RAN removes the need for plan corroboration"; (d) fronthaul TLS profile gap; (e) rApp policy change with review record.
6. Write the five integration-assurance questions with artefacts.

**Answer-key outline:** (1) E2. (2) O1. (3) TB-1 presentation/AKA walls/broadcast premise. (4) OR-4. (5) (a) OR-6 C; (b) OR-2 D/C; (c) returned - no row moved; (d) OR-1 C; (e) correct governance (positive example). (6) Provenance? Interface protection? Policy governance? Isolation? Integration test summary?

## 20. Summary

Open RAN and virtualised RAN expand the TB-2 trust zone with standardised interfaces, multi-vendor supply chains, and management-plane authorities (SMO/RIC/O-Cloud) - all C/D/E-lane subjects requiring per-interface artefacts, not generation slogans. TB-1 presentation rows and AKA walls are invariant. The Advanced module's two infrastructure lessons have now applied the same row-preservation method to core and RAN; Lesson 05 concludes with 5G-Advanced and 6G directions.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 38.401, *NG-RAN; Architecture description* (CU/DU split context) - https://www.3gpp.org/ftp/Specs/html-info/38401.htm
2. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* - https://www.3gpp.org/ftp/Specs/html-info/38413.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23501.htm
5. 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3* (SBI context) - https://www.3gpp.org/ftp/Specs/html-info/29500.htm
6. 3GPP TS 33.310, *Network Domain Security (NDS); Authentication Framework (AF)* (PKI context) - https://www.3gpp.org/ftp/Specs/html-info/33310.htm

**Research context**

7. O-RAN security specifications and analyses, multi-vendor assurance literature, and telecom cloud security research are reviewed with full, verified citations in Module 15. No deployment-specific finding is asserted here.

---
