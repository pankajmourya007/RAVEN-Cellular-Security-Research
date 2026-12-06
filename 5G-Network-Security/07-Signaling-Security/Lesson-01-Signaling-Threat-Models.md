# Lesson 01: Signaling Threat Models

## 1. Learning Objectives

Learners will describe the role of signaling in mobile networks, identify trust boundaries and assets, build a defensive threat model across access, core, and interconnect domains, and prioritize mitigations using synthetic scenarios and authorized evidence.

## 2. Introduction

Telecom signaling coordinates registration, authentication, mobility, session establishment, policy, and interconnection. Because it controls service state and carries identity-related metadata, a signaling weakness can affect availability, privacy, and integrity. Effective defense starts with assets, actors, trust relationships, and business impact—not with unsolicited testing of operator networks. All exercises in this lesson use diagrams and synthetic event data.

## 3. Technical Explanation

Signaling spans multiple layers and generations: radio control procedures; core control-plane protocols; voice and IMS signaling; and inter-operator interfaces. A message accepted at one trust boundary may trigger state changes or downstream requests elsewhere. The security posture therefore depends on authentication, authorization, message validation, routing, cryptographic protection, rate controls, and monitoring at each boundary.

Threat modeling considers assets such as subscriber privacy, authentication state, service availability, routing integrity, and operator configuration. Actors may include misconfigured internal components, compromised endpoints, abusive but authenticated peers, compromised credentials, or external adversaries. Trust assumptions include partner identity, network-function identity, subscriber authentication, and integrity of management systems. Model threats as misuse of an interface or control weakness, then identify prevention, detection, response, and recovery measures.

Use a structured method such as STRIDE or an organization-approved telecom threat-model framework. Record scope, assumptions, data flows, trust boundaries, threats, controls, evidence, residual risk, and owners. Severity should reflect likelihood and impact, including affected subscribers and shared infrastructure. Avoid treating protocol familiarity as authorization to probe a live network.

## 4. Internal Working

The team defines a system boundary and maps components and flows, including control-plane interfaces, partner links, administrative access, and telemetry. Each crossing is labeled with identity, authentication, transport protection, authorization, and validation controls. Threats are mapped to concrete failure conditions—for example, an untrusted peer reaching a privileged interface or missing resource controls enabling service degradation. Existing controls are verified from configuration baselines, synthetic test results, logs, and governance evidence. Findings are assigned owners and tracked through remediation and retest.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE and access domain] -->|Protected control signaling| RAN[Access network]
  RAN -->|N2 / control plane| CORE[5G Core functions]
  CORE -->|Authenticated service interfaces| SBA[Service-based interfaces]
  IMS[IMS / voice services] -->|Controlled interworking| CORE
  CORE -->|Policy-controlled interconnect| PEER[Trusted partner domain]
  ADMIN[Privileged operations] -->|MFA / least privilege| MGMT[Management plane]
  CORE --> TELE[Security telemetry]
  SBA --> TELE
  PEER -. trust boundary and policy enforcement .-> CORE
  TELE --> SOC[Authorized monitoring and response]
```

## 6. Protocols Involved

Relevant signaling includes NAS and NGAP for access/core procedures, HTTP/2-based service-based interfaces in 5G Core, SIP and IMS procedures for multimedia services, and legacy SS7, Diameter, or GTP interfaces in interworking and roaming contexts. Standards and security mechanisms vary by release and deployment. This lesson models these at a conceptual level; protocol labels do not imply permission to interact with production endpoints.

## 7. Hardware Involved

Signaling is processed by UE and RAN equipment, core network functions, IMS platforms, security gateways, firewalls, load balancers, time sources, and telemetry systems. Labs should use simulators or isolated development systems, not carrier infrastructure. Hardware security, secure boot, interface separation, and physical access controls protect the systems that enforce signaling policy.

## 8. Software and Tools

Threat-model diagrams, risk registers, configuration baselines, and synthetic event records are sufficient for this lesson. Approved internal observability and policy-validation tools may be used under scope. Do not scan or send crafted messages to public or partner networks. Protect topology documents and traces, minimize real subscriber data, and track access to security evidence.

## 9. Real-World Applications

Threat models guide network design reviews, partner onboarding, security architecture, incident preparation, change management, and risk prioritization. They help operators identify common dependencies and shared failure modes, such as a single identity service or management plane affecting multiple network functions. Updated models support assessment when introducing new services, releases, or interconnects.

## 10. Security Risks

Risks include unauthorized state changes, identity and metadata exposure, signaling floods, replay or downgrade conditions, trust misconfiguration, weak peer validation, excessive privileges, and inadequate audit trails. Cross-domain interworking can preserve legacy assumptions in newer architectures. Monitoring systems can themselves expose sensitive metadata. Overly broad mitigations may disrupt availability, so controls must be tested and governed.

## 11. Detection and Defense

Apply strong network-function and peer authentication, least-privilege authorization, protected transport, schema and state validation, segmentation, rate/resource limits, and resilient failover. Maintain allowlisted interconnects and explicit service exposure. Correlate events across functions using synchronized, access-controlled telemetry; minimize subscriber identifiers and retention. Review configuration drift, partner trust, certificates, and management access. Exercise incident response with synthetic records and approved tabletop scenarios.

## 12. Practical Lab

**Objective:** Create a defensive signaling threat model for a fictional mobile operator using a diagram and fabricated events.

- **Required hardware:** Computer or paper worksheet; no telecom equipment is required.
- **Required software:** Diagram editor or spreadsheet; optional text editor for synthetic records.
- **Architecture:** Use the domains and trust boundaries in Section 5.
- **Setup requirements:** Use fictional network names and identities only. No live interfaces, captures, external targets, or real subscriber data.
- **Safe instructions:** Draw three trust boundaries (access/core, core/partner, and operations/data). For each, list assets, assumed identities, authentication, authorization, transport protection, validation, monitoring, and owner. Add three fictional risk events, e.g. excessive request rate, expired peer certificate, and a privileged management change without an approval record. Map each to preventive and detective controls. Do not generate traffic or test a live network.
- **Expected output:** A one-page data-flow diagram, risk register, and prioritized mitigation list with evidence sources.
- **Analysis questions:** Which trust boundary has the largest blast radius? Which controls prevent versus detect misuse? What privacy risks arise from excessive telemetry? How should residual risk be accepted and reviewed?
- **Troubleshooting:** If a flow lacks a named owner or peer identity, mark it unknown and request architecture evidence rather than assuming it is trusted.
- **Security lessons learned:** Model identities and trust boundaries explicitly; validate controls through authorized evidence; use synthetic data and controlled scope.

## 13. Example Scenarios

A fictional partner interface accepts requests from a broad address range and has no documented owner for peer certificate renewal. The model identifies excessive trust and operational fragility. Remediation narrows the allowed peer set, assigns certificate lifecycle ownership, and adds expiry monitoring; a tabletop validates escalation without contacting the partner network.

## 14. Important Terminology

Signaling, control plane, trust boundary, interconnect, network function, threat actor, asset, attack surface, STRIDE, blast radius, residual risk, segmentation, and telemetry minimization.

## 15. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- NIST SP 800-154, *Guide to Data-Centric System Threat Modeling*: https://csrc.nist.gov/pubs/sp/800/154/ipd
- ENISA, *Telecom Security*: https://www.enisa.europa.eu/topics/telecom-security

## 16. Interview Questions

1. How do you identify and document trust boundaries in a multi-domain telecom system?
2. Why should a threat model include management and telemetry paths?
3. How would you prioritize a signaling threat affecting a shared network function?
4. What evidence can validate a control without probing a production network?

## 17. Knowledge Check

1. Does a protocol being publicly standardized authorize interaction with a live endpoint? **Answer:** No.
2. Should threat models include partner and administrative interfaces? **Answer:** Yes; both cross important trust boundaries.
3. Is logging every subscriber identifier always a good security practice? **Answer:** No; minimize and protect sensitive telemetry.

## 18. Summary

Signaling security is a system-wide concern spanning access, core, IMS, partners, management, and monitoring. Structured threat modeling makes trust assumptions and control ownership visible. Use scoped evidence, synthetic scenarios, and layered preventive and detective controls rather than unauthorized testing.