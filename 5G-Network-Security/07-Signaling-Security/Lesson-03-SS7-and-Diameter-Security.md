# Lesson 03: SS7 and Diameter Security

## 1. Learning Objectives

Learners will explain the continued role of SS7 and Diameter in mobile signaling, identify interconnect trust assumptions and risks, describe layered defensive controls, and evaluate synthetic events without sending signaling traffic or contacting carrier networks.

## 2. Introduction

Mobile networks include legacy signaling for compatibility, roaming, and interworking even as deployments evolve toward 4G and 5G. SS7 and Diameter ecosystems connect operators and service providers, so security depends on peer identity, routing policy, message context, and governance. Standards describe protocol behavior but do not grant permission to access a signaling network. This lesson is strictly defensive and uses synthetic records.

## 3. Technical Explanation

SS7 is a family of signaling protocols used in circuit-switched and legacy mobile networks. Signaling connection control part (SCCP) and transaction capabilities application part (TCAP) carry application transactions; MAP supports mobility and subscriber-related procedures. Diameter is an AAA and policy protocol used in LTE/EPC and IMS contexts, with applications such as S6a and Cx. Both ecosystems rely on trusted peers and carefully controlled routing; a valid transport association alone does not ensure every operation is appropriate.

Risks arise from broad peer trust, weak validation of origin and destination, excessive privileges, legacy assumptions, and insufficient monitoring. Information may expose subscriber or routing metadata. Interworking gateways translate between protocol domains and can become high-impact trust boundaries. Controls should combine authenticated and protected transport where supported, peer allowlists, application-level authorization, message screening, rate/resource limits, and auditable change governance.

Network function and peer inventories should identify owners, supported applications, expected message classes, permitted destinations, and business purpose. Changes to routing or filtering rules require review and rollback plans. Alerts should be contextual and privacy-aware; anomalies must be triaged using authorized records rather than active probing.

## 4. Internal Working

An operator establishes controlled signaling links with known peers and routes only approved application traffic. Gateways validate peer identity and message context against policy, while firewalls and signaling security functions restrict destinations and operations. Monitoring correlates peer, application, outcome, and rate metadata with change records. Security teams review unexpected peer changes, unusual request classes, failures, and volume shifts. Response may isolate a peer or tighten policy under an approved process while protecting service continuity and preserving evidence.

## 5. Architecture Diagram

```mermaid
flowchart LR
  LEGACY[Legacy network domain] -->|SS7 over governed interconnect| SIG[Signaling security gateway]
  LTE[LTE / IMS domain] -->|Diameter over authenticated protected link| DRA[Diameter routing / policy function]
  SIG --> POLICY[Peer identity, message policy, rate controls]
  DRA --> POLICY
  POLICY --> CORE[Authorized core services]
  PEER[Known partner operator] -->|Contracted and allowlisted peer| POLICY
  POLICY --> AUDIT[Minimized audit events]
  AUDIT --> SOC[Security operations]
  UNKNOWN[Unknown or unapproved peer] -. blocked and reviewed .-> POLICY
```

## 6. Protocols Involved

SS7-related references include ITU-T Q.700-series specifications and 3GPP MAP specifications such as TS 29.002. Diameter base behavior is specified by IETF RFC 6733; 3GPP applications include TS 29.272 for S6a/S6d and TS 29.229 for Cx/Dx. Security architecture, transport protection, and deployment controls vary by interface, version, and operator profile. Consult current standards and national/operator requirements.

## 7. Hardware Involved

Operational environments may use signaling transfer points, firewalls, signaling security gateways, Diameter routing agents, secure key infrastructure, and monitoring systems. Redundant systems and controlled management access are important for availability. Training should use protocol simulators or synthetic records; no production signaling equipment is needed.

## 8. Software and Tools

Use configuration review tools, approved signaling firewalls, inventory systems, log analysis, and isolated protocol simulators. Analyze only authorized and sanitized traces. Avoid tools or procedures that generate SS7/Diameter requests against live networks, enumerate subscribers, or alter location, routing, or service state. Protect topology, peer lists, and traces as sensitive operational data.

## 9. Real-World Applications

SS7 and Diameter support roaming, mobility management, subscriber authentication context, policy, charging, and IMS services. Defensive controls preserve interoperability while limiting unnecessary trust. Security gateways help enforce interconnect policies, and operational analytics can identify misconfiguration or anomalous peer behavior without exposing subscriber details unnecessarily.

## 10. Security Risks

Risks include unauthorized or misrouted operations, subscriber metadata exposure, broad peer trust, spoofed or misattributed signaling, downgrade/interworking gaps, resource exhaustion, gateway compromise, weak change controls, and leakage from detailed logs. Legacy systems may lack modern end-to-end protections. Overblocking can also disrupt roaming or emergency-related service, so policy changes require impact assessment and controlled rollout.

## 11. Detection and Defense

Maintain a current peer and application inventory, mutual authentication and protected transport where supported, strict peer and message authorization, destination allowlists, protocol-aware screening, segmentation, and rate controls. Review gateway rules and routing changes with dual approval. Monitor unexpected peers, application identifiers, result codes, volume shifts, and configuration drift while minimizing subscriber data. Exercise incident procedures with synthetic events and validate rollback and partner escalation paths.

## 12. Practical Lab

**Objective:** Analyze a synthetic SS7/Diameter interconnect risk register and propose defensive policy controls without constructing or sending protocol messages.

- **Required hardware:** Computer or paper worksheet; no signaling equipment required.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Use the trust boundaries in Section 5.
- **Setup requirements:** Use fictional peers `operator-a.invalid` and `operator-b.invalid`; all records are synthetic, with no real identifiers or addresses.
- **Safe instructions:** Review fictional events: (1) a newly observed peer not in inventory, (2) a sudden increase in denied requests from an approved peer, and (3) a routing-rule change without a recorded approver. For each, identify evidence to review, containment decision owner, privacy impact, and rollback/escalation path. Do not query signaling networks, generate protocol traffic, or attempt subscriber lookups.
- **Expected output:** A prioritized risk register, peer-inventory fields, and a response checklist with authorization and service-impact gates.
- **Analysis questions:** Why is peer authentication not equivalent to application authorization? Which legacy assumptions increase risk? What data should be minimized in alerts? How should a policy change avoid harming legitimate roaming?
- **Troubleshooting:** If evidence includes real subscriber or partner identifiers, stop and replace it with fictional values; if policy ownership is unclear, record the gap rather than making an operational change.
- **Security lessons learned:** Interconnect trust must be explicit, least-privileged, monitored, and governed; use synthetic offline evidence for training.

## 13. Example Scenarios

A fictional monitoring system flags a rise in denied Diameter requests after a planned peer maintenance window. The operations team confirms a change record, checks only authorized metadata, and identifies a mismatched policy version in a lab replay. The team coordinates a controlled correction without probing the partner network or disclosing subscriber identities.

## 14. Important Terminology

SS7, SCCP, TCAP, MAP, Diameter, peer, realm, application identifier, signaling gateway, Diameter routing agent, interconnect, allowlist, and message screening.

## 15. Research References

- IETF RFC 6733, *Diameter Base Protocol*: https://www.rfc-editor.org/rfc/rfc6733
- 3GPP TS 29.002, *Mobile Application Part (MAP) specification*: https://www.3gpp.org/dynareport/29002.htm
- 3GPP TS 29.272, *Evolved Packet System; Mobility Management Entity and Serving GPRS Support Node related interfaces based on Diameter*: https://www.3gpp.org/dynareport/29272.htm
- 3GPP TS 29.229, *Cx and Dx interfaces based on the Diameter protocol*: https://www.3gpp.org/dynareport/29229.htm
- GSMA FS.11, *SS7 Interconnect Security Monitoring and Firewall Guidelines* (consult current GSMA publication and authorized access).
- ITU-T Q.700-series, *Introduction to CCITT Signalling System No. 7*: https://www.itu.int/rec/T-REC-Q.700

## 16. Interview Questions

1. Why do legacy signaling protocols remain relevant in modern mobile networks?
2. How do peer authentication and application-level authorization differ?
3. What controls should exist at a signaling interconnect gateway?
4. How can monitoring detect anomalies while minimizing subscriber data?

## 17. Knowledge Check

1. Does a trusted interconnect peer mean every request from it should be accepted? **Answer:** No; application and operation authorization still apply.
2. Should an analyst test a suspected signaling issue against a live carrier network? **Answer:** No; use authorized evidence and approved test environments.
3. Can aggressive filtering affect legitimate roaming or service availability? **Answer:** Yes; changes require impact analysis, staged rollout, and rollback planning.

## 18. Summary

SS7 and Diameter remain important in interworking and mobile services. Their security depends on explicit peer governance, constrained routing, protocol-aware authorization, protected transport where supported, and privacy-conscious monitoring. Defensive assessment should use authorized configuration and synthetic evidence, never unsolicited live-network signaling.