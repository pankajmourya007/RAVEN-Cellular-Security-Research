# Lesson 03: Network Slicing, Edge, and Cloud-Native Core Security

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define a network slice (S-NSSAI-class identity, isolated logical network with its own NF set/policy) and distinguish slice awareness at the UE, RAN, and core.
2. Enumerate slice-security properties: slice isolation (control/user/data separation), per-slice authorisation, slice-aware identity handling (which identity rows a slice sees), and cross-slice boundary risks at property level.
3. Describe edge deployment (UPF placement, edge data networks) and its security rows: custody at the edge, local data exposure, and the identity-light nature of user-plane functions.
4. Analyse cloud-native core properties: NF virtualisation, SBI service mesh trust, orchestrator/management plane, container supply chain - all in the C/D/E lanes.
5. Keep the central rows intact: slicing/edge/cloud do not change AKA/SUCI presentation, broadcast trust, or temporary lifecycle; they change platform surfaces and custody.
6. Grade infrastructure claims about slices/edge/cloud correctly (isolation asserted vs. evidenced; "slice = subscriber privacy" refuted; "edge = interception" lane-corrected).

## 2. Introduction

5G's core is software running on commodity platforms, delivered as service-based functions that can be grouped into slices and pushed to the edge. For the security researcher this is the largest shift in the *infrastructure* lanes since IP-ification (Module 01 Lesson 02 Vector 2/3): more platform trust, more management-plane exposure, more custody points - while the radio-edge rows (presentation, broadcast, lifecycle) stay exactly where Modules 02-09 put them. This lesson trains that separation.

## 3. Technical Background

### 3.1 Slices (property level)

A slice identifies a logical network (S-NSSAI-class value) with a set of NFs/policies. Security questions:

- **Authorisation:** is a UE/subscription allowed to use a slice (subscription data, AMF/SMF policy)?
- **Isolation:** do slice resources/policies/data separate sufficiently that one slice's compromise/load does not cross into another?
- **Visibility:** which slice NFs see which identity rows (SUCI resolution remains home UDM; NAS at AMF; temporary at AMF/UPF contexts)?
- **Cross-slice risks:** shared infrastructure (platform, orchestrator, NRF) creates shared failure domains even when logical slices are isolated.

No claim here that slicing hides or reveals subscriber identity beyond the rows: it is a service/authorisation construct with infrastructure implications.

### 3.2 Edge

UPF placement near the data network; edge applications. Security rows: physical/logical custody of edge sites (who can access), data localisation/retention implications, management-plane trust, and user-plane exposure classes. Identity handling is unchanged: the edge UPF is identity-light (traffic plane), and edge custody is a D/E-lane subject.

### 3.2b Cloud-native core

NFS as containers/VMs on shared platforms; service mesh/SBI with TLS and authorisation; orchestrators (MANO-class) with powerful management APIs; supply chain (images, registries, updates). These are the Module 05 Lesson 05 RA surfaces at hyperscale: certificate lifecycle, authorisation breadth, NRF discovery, image provenance, orchestrator access, multi-tenant isolation.

### 3.3 The row-preservation rule

Slicing/edge/cloud change: platform custody (C), service/interconnection reach (D), data stores (E). They do not change: TB-1 presentation conditions, AKA walls, broadcast trust, or temporary-lifecycle privacy determinants. Any claim "cloud-native makes identity safer/less safe" must name the row it moves - most claims move none and are returned.

## 4. Architecture and Internal Working

### 4.1 Reference blocks

UE → RAN (slice-aware) → AMF (common control) → slice-specific SMF/UPF sets → SBI mesh (NRF, UDM/AUSF shared or sliced per deployment) → orchestrator/management over everything → edge UPF/app nodes where placed.

### 4.2 Custody distinctions

- **Control-plane custody:** AMF NAS, UDM resolution (home) - unchanged rows.
- **Slice custody:** per-slice policy/config stores - access-controlled, audited.
- **Platform custody:** hypervisor/container runtime, mesh certificates, orchestrator - the C-lane core of this lesson.
- **Edge custody:** physical/logical site control for distributed user-plane/data - D/E-lane.

### 4.3 Isolation claims and evidence

An isolation claim is evidenced by: authorisation model, resource separation documentation, monitoring for cross-slice anomalies, and test evidence summaries (fictional in course examples). Assertions without artefacts stay I-grade. This is the same I→verified rule as Module 12 Lesson 04.

### 4.4 Threat-model slots

B-lane: unchanged (camping/presentation rows). C-lane: platform/orchestrator/mesh/node compromise. D-lane: SBI/authorisation/discovery/service reach. E-lane: data stores, backups, edge data. Class-c: shared infrastructure operators. The slicing/edge/cloud lesson populates C/D/E slots only.

## 5. Architecture Diagram

```mermaid
flowchart TB
    subgraph UE_RAN["UE / RAN"]
        U["UE"] --> R["RAN (slice-aware)"]
    end
    subgraph CP["Control plane (common + sliced)"]
        AMF["AMF (NAS, common)"]
        SMF["SMF per slice set"]
        NRF["NRF / SBI mesh (TLS)"]
        UDM["UDM/AUSF (home)"]
        AMF --- SMF
        SMF --- NRF
        AMF --- UDM
    end
    subgraph UP["User plane"]
        UPF_C["Central UPF"]
        UPF_E["Edge UPF"]
    end
    subgraph MGMT["Management/orchestration"]
        ORCH["Orchestrator / MANO"]
        REG["Image registry / supply chain"]
    end
    R --> AMF
    SMF --> UPF_C
    SMF --> UPF_E
    ORCH -.-> CP
    ORCH -.-> UP
    REG -.-> ORCH
```

*Figure 1 - Slicing/edge/cloud blocks. The dotted management paths are the primary C/D-lane subjects; the solid UE-facing ones keep their Module 02-06 rows.*

```mermaid
flowchart LR
    subgraph ROWS["Rows infrastructure cannot move"]
        direction TB
        R1["TB-1 presentation"]
        R2["AKA walls"]
        R3["Broadcast trust"]
        R4["Temporary lifecycle"]
    end
    subgraph MOVED["Rows it can move (per deployment evidence)"]
        direction TB
        M1["Platform custody (C)"]
        M2["SBI/interconnection reach (D)"]
        M3["Data stores (E)"]
    end
    ROWS ~~~ MOVED
```

*Figure 2 - Row-preservation rule (§3.3).*

## 6. Cellular Technologies Involved

5G SA core NFs (AMF/SMF/UPF/UDM/AUSF/NRF/PCF), slice management, edge compute, virtualisation/orchestration, SBI/mesh, container supply chain. LTE counterparts exist (EPC virtualisation) and the same lane logic applies.

## 7. Protocols and Interfaces

Verified anchors: TS 23.501 (slicing/edge/cloud architecture concepts), TS 33.501 (security for SBA and network functions), TS 29.500 (SBI realisation), TS 33.310 (PKI), TS 38.401 (NG-RAN architecture, split context). No configuration procedures are given; management APIs are named by role only.

## 8. Authentication and Security Mechanisms

Subscriber AKA/SUCI (unchanged), NF mutual TLS and authorisation (SBI), orchestrator/service-mesh identities (platform), and physical/logical isolation controls. Distinguish subscriber authentication (UE↔network, Modules 04) from NF authentication (service mesh, this lesson's C/D lane). Merging them is the advanced-report error this module most often corrects.

## 9. Attack Surface Analysis

- CL-1 platform/hypervisor/container isolation surface.
- CL-2 orchestrator/management API surface.
- CL-3 SBI authorisation/discovery surface.
- CL-4 certificate/PKI lifecycle surface.
- CL-5 image/supply-chain provenance surface.
- CL-6 cross-slice shared-failure surface.
- CL-7 edge custody surface.
- CL-8 backup/archive data surface.
Controls in §13.

## 10. Threat Model

- **C (infrastructure intruder):** platform/orchestrator/mesh/node (CL-1, CL-2, CL-6).
- **D (service reach):** SBI authorisation/discovery, interconnection (CL-3, CL-4).
- **E (data insider):** stores, backups, edge data (CL-7, CL-8).
- **Class-c:** shared-infrastructure operators and multi-tenant neighbours.
- **Supply-chain (G-adjacent):** image/registry provenance (CL-5).
- **B-lane:** not an actor in this lesson; the false-cell model is unchanged and is *not* improved or worsened by slicing/cloud choices.
- **Assumptions under test:** isolation evidenced; authorisation scoped; certificate lifecycle current; image provenance verified; edge custody governed; backup retention bounded.

## 11. Documented Vulnerabilities and Research

- Standardised: SBA/NRF/authorisation architecture and slicing/edge concepts (TS 23.501/33.501/29.500).
- Demonstrated/analysed: SBI misconfiguration, certificate lifecycle, multi-tenancy isolation, supply-chain classes in cloud-native security research (general literature; telecom-specific analyses in Module 15 record).
- Documented class: data-custody incidents at stores/backups; management-plane exposures in operator guidance.
- Implementation-dependent: every isolation and authorisation claim per deployment.
- Negative: no consensus that slicing/edge/cloud changes TB-1 presentation or AKA rows; claims otherwise are returned.

## 12. Offensive Security Research Perspective

For any infrastructure claim: name the row it moves (platform/service/data), the lane (C/D/E/G-adjacent), the evidence artefact, and the affected population. Claims that cite "cloud-native" as a security property without an artefact are returned (ID-6). The research skill is mapping a technology shift onto the custody register correctly - neither ignoring it (naive) nor inflating it into radio-edge claims (sensational).

## 13. Defensive Security Analysis

- CL-1/6: isolation evidence, tenant separation, anomaly monitoring.
- CL-2: least privilege, break-glass controls, audit.
- CL-3: authorisation scopes, discovery policy.
- CL-4: PKI lifecycle, inventory.
- CL-5: signed images, provenance, registry controls.
- CL-7: edge site controls, data-localisation/retention per law (counsel).
- CL-8: backup retention/access.
- Slice layer: per-slice authorisation/policy review; cross-slice monitoring.

## 14. Detection and Mitigation

Signals: authorisation denials, certificate anomalies, orchestrator access anomalies, image-integrity alerts, cross-slice traffic anomalies, backup access anomalies. Limits: faults/maintenance confound; these are audit-driven lanes. Mitigation order: isolation/authorisation evidence → certificate/supply chain → monitoring.

## 15. Research Exercise

1. For fictional Operator Fictional-01's cloud-native core, list ten surfaces CL-1…CL-8 with owner and evidence artefact.
2. Grade five claims: (a) "slice isolation is achieved" (I until evidenced); (b) "edge deployment exposes user data locally" (lane-correct D/E question); (c) "cloud-native core makes SUCI stronger" (returned - no row); (d) "SBI authorisation scoped per NF pair" (verifiable); (e) "orchestrator access equals subscriber compromise" (row-correcting).
3. Draft the eight-question isolation audit (slice/tenant/platform/mesh) with artefacts.
4. Write the one-paragraph statement separating NF authentication from subscriber authentication for an executive audience.

## 16. Example Scenarios

### Scenario A - Isolation claim without evidence

"Slices are isolated." Returned I-grade; requested: authorisation model, resource separation doc, cross-slice monitoring summary. **Lesson:** assertion vs. artefact.

### Scenario B - Edge custody finding

Edge site access list outdated (fictional): E-lane finding, remediation access review. **Lesson:** edge is custody.

### Scenario C - SBI scope too broad

Authorisation over-broad: D-lane finding with policy fix. **Lesson:** platform row.

### Scenario D - Row-preservation correction

"Cloud-native enables SUCI bypass at edge" corrected: no row moved; SUCI rows are home/presentation, not edge platform; returned. **Lesson:** ID-6.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Cross-slice shared-failure domain | Common platform/orchestrator dependencies spanning slices |
| Edge custody | Physical/logical control of distributed nodes |
| Isolation evidence | Artefacts demonstrating slice/tenant separation |
| NF authentication | Service-level mutual authentication (distinct from subscriber AKA) |
| Orchestrator/MANO | Management layer with powerful APIs (C-lane focus) |
| Row-preservation rule | Infrastructure changes must name the row they move |
| S-NSSAI-class | Slice identifier value |

## 18. Technical Interview Questions

1. Define a slice and the four slice-security questions.
2. Which identity rows does a slice see, and which remain home-only?
3. Distinguish subscriber authentication from NF authentication with peers.
4. What custody does an edge UPF create, and in which lanes?
5. Which evidence moves an isolation claim from I to verified?
6. Why is orchestrator access a top C-lane concern?
7. Which claims about slicing/cloud are returned, and why?

## 19. Knowledge Assessment

**Short answers:**

1. Which identifier class names a slice?
2. Which lane owns image provenance?
3. Where is SUCI resolved regardless of edge/cloud?
4. Which function remains identity-light in the edge?

**Applied:**

5. Classify: (a) tenant isolation test summary; (b) certificate expiry in mesh; (c) backup retained 5 years; (d) slice authorisation policy; (e) claim "edge intercepts AKA".
6. Write the isolation audit question for platform/hypervisor with expected artefact.

**Answer-key outline:** (1) S-NSSAI. (2) C (supply chain, G-adjacent). (3) Home UDM. (4) Edge UPF (traffic plane). (5) (a) CL-1 evidence; (b) CL-4; (c) CL-8; (d) slice authorisation; (e) returned - no such row (AKA is UE↔AMF/UDM). (6) "How is hypervisor/container isolation enforced and evidenced?" expected: isolation model doc + test summary + monitoring.

## 20. Summary

Slicing, edge, and cloud-native core are infrastructure-lane subjects: they multiply platform, management, service, data, and supply-chain custody points (C/D/E lanes) while leaving the radio-edge rows untouched. Isolation and authorisation are claims requiring artefacts; NF authentication is not subscriber authentication; edge is custody. Row-preservation grading keeps the Advanced module honest.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23501.htm
2. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
3. 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/29500.htm
4. 3GPP TS 33.310, *Network Domain Security (NDS); Authentication Framework (AF)* - https://www.3gpp.org/ftp/Specs/html-info/33310.htm
5. 3GPP TS 38.401, *NG-RAN; Architecture description* - https://www.3gpp.org/ftp/Specs/html-info/38401.htm

**Research context**

6. Cloud-native telecom security research, SBI deployment analyses, and multi-tenancy/supply-chain literature are reviewed with full, verified citations in Module 15. No estate-specific finding is asserted here.

---
