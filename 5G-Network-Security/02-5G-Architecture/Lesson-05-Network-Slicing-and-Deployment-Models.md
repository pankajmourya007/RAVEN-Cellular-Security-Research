# Lesson 05: Network Slicing and Deployment Models

## 1. Learning Objectives

Learners will explain the purpose of 5G network slicing, distinguish slice identification and selection from resource isolation, compare common 5G deployment dimensions, and identify slice-specific security, monitoring, and governance requirements.

## 2. Introduction

Network slicing allows a 5G system to support logically differentiated services over shared infrastructure. A slice can be designed to meet particular service, policy, or operational requirements. Slicing is not necessarily a separate physical network, and a slice identifier alone does not prove that compute, transport, data, or operations are isolated. Security depends on the end-to-end implementation and administrative controls.

## 3. Technical Explanation

The 3GPP 5G System represents a network slice using a Single Network Slice Selection Assistance Information (S-NSSAI), which includes a Slice/Service Type (SST) and may include a Slice Differentiator (SD). The UE may provide requested slice information subject to subscription, configuration, and network policy. The serving network determines which slices are allowed and available; an identifier is not a credential and does not grant authorization by itself.

Network Slice Selection Assistance Information (NSSAI) is used in slice selection procedures. Network Slice Selection Function (NSSF) supports slice selection-related functions. Slice-specific functions or shared functions may serve one or multiple slices, depending on operator architecture. Resources can be dedicated, shared, or a combination across radio, transport, core, compute, and management domains. The isolation objective must therefore be defined for each layer and validated operationally.

Deployment models are separate dimensions. Standalone (SA) versus non-standalone (NSA) describes radio/core anchoring arrangements; public versus private describes service and ownership context; centralized versus distributed describes function placement; and dedicated versus shared describes resource allocation. These categories can combine in different ways and are not synonyms for security assurance.

## 4. Internal Working

During registration and session procedures, the UE and network exchange or process slice-related information according to applicable 3GPP procedures. The network checks subscription and policy constraints, selects allowed slice context, and establishes connectivity using suitable network functions and resources. The SMF and UPF support session/user-plane behavior under the selected service context. Network management and orchestration systems allocate and monitor resources. Exact selection rules and signaling vary by release and deployment; consult TS 23.501 and TS 23.502 for details.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE: requested/allowed slice context] --> RAN[NG-RAN: radio resources]
  RAN --> AMF[AMF]
  AMF --> NSSF[NSSF: slice selection support]
  AMF --> SMF_A[SMF / functions for Slice A]
  SMF_A --> UPF_A[UPF / user plane A]
  UPF_A --> DN_A[Service Data Network A]
  AMF --> SMF_B[SMF / functions for Slice B]
  SMF_B --> UPF_B[UPF / user plane B]
  UPF_B --> DN_B[Service Data Network B]
  ORCH[Management and orchestration] -. resource policy and assurance .-> RAN
  ORCH -.-> SMF_A
  ORCH -.-> SMF_B
  NOTE[Logical slices may share physical infrastructure] -.-> RAN
```

## 6. Protocols Involved

Slice selection and related procedures use 5GS NAS and core-network procedures defined in 3GPP TS 23.501 and TS 23.502. S-NSSAI and NSSAI formats and handling are specified in applicable 3GPP documents, including TS 23.003. Control-plane SBI, N2, N3, and N4 may be involved depending on procedure and deployment. The presence of slice context does not replace authentication, authorization, traffic policy, or transport protection.

## 7. Hardware Involved

Slice support may involve shared or dedicated radio equipment, transport links, servers, accelerators, storage, and network interface cards. Physical separation may be used for selected components, but logical isolation can also be implemented through virtualization, access policy, routing, and orchestration. Hardware partitions alone do not ensure end-to-end slice isolation; management and supply-chain controls remain relevant.

## 8. Software and Tools

5GC implementations, orchestration platforms, and network management systems may model slice-related configuration with differing feature coverage. Use official Open5GS, free5GC, or simulator documentation to verify implemented behavior; do not assume production-grade slicing from a lab feature. Use synthetic slice labels in diagrams, configuration review exercises, and offline telemetry analysis. Prometheus/Grafana can visualize generated lab metrics without connecting to operator systems.

## 9. Real-World Applications

Potential uses include differentiating enterprise services, public safety communications, industrial systems, and consumer broadband where a deployment is engineered and contracted to meet the relevant service objectives. A private 5G network may use 5GC capabilities without necessarily implementing multiple slices. A slice may cross multiple administrative and technical domains, making service-level agreements and responsibility boundaries important.

## 10. Security Risks

Risks include weak tenant isolation, misapplied policy, unauthorized slice selection or access, leakage through shared functions, resource exhaustion, cross-slice management access, orchestration errors, and insufficient observability. Shared infrastructure can create common-mode failure. A network slice does not inherently isolate lawful-intercept systems, subscriber data, control-plane APIs, or operational staff; these must be assessed explicitly. Denial-of-service against shared resources can affect multiple services.

## 11. Detection and Defense

Define isolation objectives across radio, transport, core, data, management, and operational layers. Enforce subscription- and policy-based slice authorization; restrict administrative access; validate orchestration templates and configuration changes; monitor per-slice admission, utilization, failures, and cross-boundary flows; and test failure containment in an authorized environment. Protect shared services and set resource quotas and alert thresholds. Maintain clear responsibility assignments among operator, enterprise, cloud provider, and vendors.

## 12. Practical Lab

**Objective:** Assess a hypothetical slice design for isolation gaps without configuring a live network.

- **Required hardware:** Computer only.
- **Required software:** Diagram editor or spreadsheet; optional synthetic metrics dataset.
- **Architecture:** Use the diagram in Section 5.
- **Setup requirements:** Paper exercise or isolated offline lab; invented slice labels and metrics only; no real operator topology or subscriber identifiers.
- **Safe instructions:** Define two fictional services and their confidentiality, availability, and performance needs. Mark which components are shared and dedicated in the diagram. Create an access matrix for UE authorization, NF APIs, management access, and data networks. Add a synthetic alert for unusual cross-slice flow or resource saturation. Do not generate traffic against real networks or attempt to bypass slice controls.
- **Expected output:** A slice threat-model worksheet, annotated architecture, and small synthetic monitoring table.
- **Analysis questions:** Which boundaries are logical versus physical? What happens when shared infrastructure is exhausted? What evidence demonstrates isolation rather than merely a slice identifier?
- **Troubleshooting:** If a feature is not implemented in the chosen simulator, document it as an assumption and keep the exercise at architecture level. Do not infer product capabilities from the standard alone.
- **Security lessons learned:** Slicing is an end-to-end service and governance design; isolation must be specified, tested, monitored, and maintained across shared dependencies.

## 13. Example Scenarios

An operator offers two synthetic service profiles: `SLICE-A` for an enterprise application and `SLICE-B` for general data. A UE is authorized for only one profile by a fictional subscription and policy model. Both profiles use some shared physical infrastructure, so the operator defines separate administrative roles, traffic policies, and resource quotas and monitors for cross-profile anomalies. These labels are illustrative, not real subscriber or network data.

## 14. Important Terminology

Network slice, S-NSSAI, SST, SD, NSSAI, NSSF, slice selection, isolation, shared infrastructure, dedicated resources, SA, NSA, private network, orchestration, and tenant. See the glossary and relevant 3GPP specifications for normative definitions.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 23.003, *Numbering, addressing and identification*: https://www.3gpp.org/dynareport/23003.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 28.530, *Management and orchestration; concepts, use cases and requirements*: https://www.3gpp.org/dynareport/28530.htm

## 16. Interview Questions

1. What information does S-NSSAI represent, and why is it not an authorization credential?
2. Which infrastructure layers must be included in an end-to-end slice isolation assessment?
3. Distinguish SA/NSA, public/private, and centralized/distributed deployment dimensions.
4. How can shared-resource exhaustion create cross-slice impact?

## 17. Knowledge Check

1. Does a unique S-NSSAI prove physical isolation? **Answer:** No.
2. Is every private 5G network necessarily multi-slice? **Answer:** No.
3. What determines whether a UE is allowed to use a slice? **Answer:** Applicable subscription, network policy, and standardized procedures—not the identifier alone.

## 18. Summary

Network slicing provides logically differentiated services using shared or dedicated resources. S-NSSAI identifies slice context, while policy and procedures determine authorization and selection. SA/NSA and public/private deployment are distinct architectural dimensions. Effective security requires explicit end-to-end isolation objectives, access controls, resource protections, monitoring, and operational accountability.