# Lesson 01: 4G/5G Interworking and Security Boundaries

## 1. Learning Objectives

Learners will describe at a high level how 4G and 5G systems can interwork, identify important trust and security boundaries across generations, explain why transition mechanisms do not eliminate legacy risks, and produce a paper-based boundary review using a fictional architecture.

## 2. Introduction

Mobile networks evolve over time and often support multiple generations and deployment modes. 5G systems may interact with 4G Evolved Packet Core (EPC) and E-UTRAN through standardized interworking arrangements, and deployments may use different core architectures or radio configurations. This coexistence creates dependencies across identity, signaling, mobility, user-plane paths, policy, operations, and suppliers. Security depends on the complete end-to-end design and configuration, not the label “4G” or “5G.” This lesson is conceptual and defensive; its exercise uses invented architecture notes on paper only.

## 3. Technical Explanation

The 4G EPC includes functions such as MME, SGW, PGW, HSS, and PCRF; the 5G Core includes AMF, SMF, UPF, UDM, AUSF, PCF, and NRF. 3GPP defines interworking procedures and architecture options that support mobility and service continuity, including options involving EPC and 5GC. Exact behavior depends on deployment mode, release, operator configuration, subscriber provisioning, device capabilities, and chosen procedures. A handover, registration, or session transition may involve multiple functions and interfaces; a diagram that shows connectivity does not establish which security controls are active.

Every interworking boundary should identify the communicating entities, trust assumptions, authentication and authorization, transport protection, identity mapping, policy ownership, logging, availability dependencies, and operational owners. Legacy and newer components may have different security capabilities, lifecycle timelines, visibility, and patch processes. Shared identity stores, management systems, interconnects, or user-plane resources can create cross-domain dependencies. A security assessment should map these dependencies and verify documented controls through authorized configuration and design review. Do not assume a 5G segment automatically upgrades the security properties of a 4G-connected path, or that a legacy component necessarily indicates a vulnerability.

Threat modeling should consider downgrade or fallback policy, inconsistent authentication expectations, stale or mismatched configuration, unclear ownership, telemetry gaps, and availability impacts—without presuming exploitation. Resilience and emergency-service considerations matter when evaluating changes. Claims must be scoped to the particular release, topology, configuration, and evidence reviewed. Operational validation requires separate authority, service-owner coordination, change control, and impact limits; this lesson does not perform it.

## 4. Internal Working

An architecture owner defines the scope and records which 4G and 5G domains, interworking functions, and operational teams are in view. Reviewers draw trust zones and data/control-plane paths from approved documentation, mark identity, policy, management, and telemetry dependencies, and identify assumptions requiring confirmation. They compare the design against applicable standards and approved baselines, recording evidence source, owner, uncertainty, and potential service impact. Any proposed validation is routed to authorized service owners and change control; no live topology is probed. Findings distinguish documented facts from hypotheses and avoid claims beyond the reviewed design.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE / access context] --> RAN4[4G access and EPC domain]
  UE --> RAN5[5G access and 5GC domain]
  RAN4 -->|documented interworking path| BRIDGE[Interworking boundary / mobility procedures]
  BRIDGE --> CORE5[5G Core functions]
  RAN5 --> CORE5
  ID[Identity and subscription dependencies] --> BRIDGE
  POLICY[Policy and session dependencies] --> BRIDGE
  OPS[Management, monitoring, ownership] --> RAN4
  OPS --> CORE5
  REVIEW[Approved design and configuration review] --> BRIDGE
  ASSUME[Unverified compatibility or trust assumption] -. record and review .-> REVIEW
```

## 6. Protocols Involved

Interworking involves 3GPP-defined architectures and procedures across EPC, E-UTRAN, 5GC, and NG-RAN. Relevant standards include TS 23.401 for EPC architecture, TS 23.501 for 5GS architecture, and TS 23.502 for 5GS procedures; additional specifications define interworking, security, and interface details for particular options and releases. This lesson uses no protocol messages, packet traces, interface parameters, or operational commands. Consult the current applicable specifications and approved implementation documentation for a separately authorized architecture review.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No UE, SIM, RAN, EPC, 5G Core, radio, SDR, server, or network connection is required. Do not attach a device to a public or private mobile network for this lesson.

## 8. Software and Tools

Use a document editor or spreadsheet to map fictional trust boundaries and dependencies. No simulator, protocol analyzer, scanner, network client, configuration console, or external research upload is required. Do not inspect live network configuration, generate signaling, test fallback behavior, or query subscriber records. Real architecture assessments must use approved documentation and authorized personnel under a defined scope and change process.

## 9. Real-World Applications

Interworking reviews support migration planning, service continuity, security architecture, lifecycle management, supplier coordination, and incident response. Mapping trust boundaries can reveal undocumented dependencies, differing policy ownership, or telemetry blind spots before a change. It also helps teams scope assurance claims to actual deployment options. A conceptual model is not a substitute for operator-specific design evidence, standards review, or authorized testing.

## 10. Security Risks

Risks may arise from inconsistent trust assumptions, weakly governed interconnects, identity or policy mapping errors, outdated components, ambiguous operational ownership, limited telemetry at transitions, or availability dependencies spanning domains. Fallback and mobility behavior can complicate security expectations if policies and configurations are inconsistent. Shared components may create broader impact than expected. Conversely, assuming all legacy components are insecure or all 5G components are secure can lead to incorrect priorities. Overly broad testing may interrupt service or expose sensitive subscriber data; architecture diagrams and labels can also disclose sensitive topology.

## 11. Detection and Defense

Maintain a current inventory of interworking options, functions, interfaces, owners, release assumptions, identity and policy dependencies, and management paths. Document security controls and responsibility at every trust boundary, including authentication, authorization, transport protection, logging, change management, and recovery dependencies. Review fallback and mobility policy for consistency using approved design/configuration evidence. Track component support and patch ownership across suppliers and domains. Correlate only necessary, authorized telemetry and document gaps; do not infer identity or cause from transition events alone. Use least privilege, protected management access, reviewed configuration baselines, and change control. Validate claims through authorized service-owner processes with impact limits and rollback plans. Keep topology and findings access-controlled, and stop if scope or authorization is unclear.

## 12. Practical Lab

**Objective:** Map trust boundaries and shared dependencies in a fictional 4G/5G interworking design, then identify evidence needed for a safe defensive review.

- **Required hardware:** Paper worksheet or offline computer only; no telecom or network equipment.
- **Required software:** Text editor or spreadsheet; no simulator, protocol tool, or scanner.
- **Architecture:** Use the conceptual 4G domain → interworking boundary → 5G domain flow and shared identity/policy/operations dependencies in Section 5.
- **Setup requirements:** Use only fictional case `INTERWORK-DEMO-01`. Components: `EPC-DEMO`, `EUTRAN-DEMO`, `INTERWORK-DEMO`, `5GC-DEMO`, `IDENTITY-DEMO`, `POLICY-DEMO`, and `OPS-DEMO`. Mock notes: the design diagram shows a 4G/5G transition path; the exact deployment option and release are “not specified”; identity mapping owner is “unknown”; management ownership is “shared, details not provided”; monitoring coverage at the boundary is “not documented”; emergency-service impact review is “pending.” These invented statements are prompts, not evidence of a real configuration or vulnerability.
- **Safe instructions:** Draw the fictional domains and mark each boundary, dependency, and responsible owner if known. Create a table with columns `documented statement`, `trust assumption`, `evidence needed`, `owner role`, `potential service impact`, and `safe next step`. Separate known mock facts from unknowns; do not assert that a vulnerability exists. List questions for the deployment owner about the applicable architecture option/release, identity and policy responsibility, management access, monitoring coverage, and service continuity. Propose only documentation review and authorized design assurance as next steps; note that any live validation would require separate written authorization and impact/rollback planning. Do not connect to systems, test mobility or fallback, generate traffic, inspect real subscriber data, or probe interfaces.
- **Expected output:** A boundary diagram, dependency and ownership table, and concise evidence-request plan that states limitations.
- **Analysis questions:** Why is the exact deployment option necessary to interpret the diagram? Which shared dependencies cross the 4G/5G boundary? What is a confirmed observation versus an undocumented assumption? How could a validation activity affect service continuity?
- **Troubleshooting:** If a missing detail is treated as proof of a weakness, reclassify it as an evidence gap. If a proposed step interacts with a system or subscriber data, stop and replace it with an authorized documentation request. If real topology or credentials appear, stop handling them and follow the data owner’s process.
- **Security lessons learned:** Interworking security is end-to-end and deployment-specific. Boundaries, identity, policy, management, telemetry, ownership, and continuity must be reviewed together; generation labels alone do not prove security.

## 13. Example Scenarios

A fictional migration diagram includes both EPC and 5GC but does not state the interworking option, release, or identity-mapping owner. A reviewer records these as unknowns, identifies the shared management and policy dependencies shown in the mock diagram, and requests approved design documentation from the responsible service owners. The reviewer does not infer a vulnerability, test fallback behavior, or access any network.

## 14. Important Terminology

EPC, 5GC, E-UTRAN, NG-RAN, interworking, mobility, trust boundary, identity mapping, policy dependency, fallback, service continuity, shared component, deployment option, and architecture assurance.

## 15. Research References

- 3GPP TS 23.401, *General Packet Radio Service (GPRS) enhancements for E-UTRAN access*: https://www.3gpp.org/dynareport/23401.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 33.401, *3GPP System Architecture Evolution (SAE); Security architecture*: https://www.3gpp.org/dynareport/33401.htm
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- Applicable organizational interworking, service-continuity, change-management, and data-protection policies (consult current official requirements).

## 16. Interview Questions

1. Why must a 4G/5G security review be scoped to a specific deployment option and release?
2. Which trust and ownership boundaries should be mapped across an interworking path?
3. Why is it incorrect to assume a 5G-connected path automatically resolves legacy security concerns?
4. How can reviewers assess boundary assurance while protecting service continuity and subscriber privacy?

## 17. Knowledge Check

1. Does a 5G label prove every connected path has 5G security properties? **Answer:** No; end-to-end behavior depends on architecture, configuration, and interworking procedures.
2. Does undocumented identity ownership prove an identity vulnerability? **Answer:** No; it is an evidence gap requiring authorized review.
3. Should mobility or fallback behavior be tested without separate authorization? **Answer:** No; operational validation requires explicit scope, owners, and impact controls.
4. Does this lesson access live networks or subscriber data? **Answer:** No; its exercise is fictional and offline.

## 18. Summary

4G/5G interworking creates deployment-specific paths and dependencies across functions, identity, policy, management, and operations. Security must be reviewed end-to-end and claims tied to the actual option, release, configuration, and evidence. Legacy and newer labels alone do not establish weakness or assurance. This lesson uses a fictional paper exercise only and does not interact with networks, devices, or subscriber data.