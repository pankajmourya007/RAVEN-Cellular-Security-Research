# Lesson 04: GTP and Interconnect Security

## 1. Learning Objectives

Learners will distinguish GTP control-plane and user-plane roles, map trust boundaries in mobile interconnects, identify defensive controls for tunnel and peer handling, and review synthetic flow records without generating or probing network traffic.

## 2. Introduction

GPRS Tunnelling Protocol (GTP) supports mobility and user-data transport in packet mobile networks. GTP control and user-plane traffic can cross internal and inter-operator boundaries, making segmentation, peer validation, and operational controls critical. A tunnel identifier is contextual state, not an authentication credential. This lesson focuses on defensive design and offline synthetic records only.

## 3. Technical Explanation

GTP-C manages sessions and tunnel state in applicable EPC architectures, while GTP-U carries user-plane packets through tunnels. GTP-U is also used in 5G architectures on interfaces such as N3 between the RAN and UPF; control-plane procedures differ across generations and interfaces. PFCP is used between SMF and UPF in 5G to manage user-plane rules and is distinct from GTP-U. Addressing, tunnel endpoint identifiers, sequence/state, and network context must be validated according to the applicable interface and deployment.

Threats include packets accepted from unexpected sources, stale or inconsistent tunnel state, overbroad routing, policy errors, resource exhaustion, and leakage across tenant or roaming boundaries. Interconnects introduce distinct administrative and jurisdictional trust assumptions. Controls include strict network zoning, source and destination validation, stateful filtering, peer allowlists, control/user-plane separation, resource limits, change governance, and monitoring for anomalies. Encryption and integrity protections depend on architecture and transport and should not be assumed universally.

## 4. Internal Working

Control functions establish or modify forwarding state through authorized procedures. User-plane nodes apply that state to tunnel traffic and forward only permitted flows. Gateways enforce interface-specific source, destination, and message policies; segmentation prevents unrelated networks from reaching tunnel endpoints. Monitoring correlates synthetic session events with policy and configuration changes while minimizing payload collection. Operators test policy and recovery in isolated environments and maintain controls to remove stale state safely.

## 5. Architecture Diagram

```mermaid
flowchart LR
  RAN[Access / RAN domain] -->|Authorized GTP-U path| UPF[User-plane function]
  UPF -->|Policy-constrained forwarding| DATA[Approved data network]
  SMF[Session management function] -->|Controlled PFCP N4| UPF
  EPC[Legacy EPC control functions] -->|Governed GTP-C where applicable| GW[Interconnect security boundary]
  PARTNER[Known roaming / partner domain] -->|Allowlisted interface and policy| GW
  GW --> CORE[Operator core zone]
  FW[Segmentation and stateful filtering] -. protects .-> UPF
  UPF --> LOG[Minimized tunnel and policy telemetry]
  LOG --> SOC[Authorized monitoring]
```

## 6. Protocols Involved

3GPP TS 29.274 specifies GTPv2-C for applicable control interfaces; TS 29.281 specifies GTP-U; TS 29.244 specifies PFCP. 5G system architecture and procedures are covered by TS 23.501 and TS 23.502, with security architecture in TS 33.501. Applicable versions and interface behavior differ by deployment. This course does not provide packet crafting, tunnel manipulation, or live interconnect testing procedures.

## 7. Hardware Involved

Deployments may include RAN equipment, gateways, serving/core functions, UPFs, firewalls, routers, switches, and telemetry collectors. Physical and virtual segmentation should align with interface trust boundaries. A training lab can use static diagrams, prerecorded synthetic event tables, or isolated simulators; no live operator equipment is required.

## 8. Software and Tools

Use approved configuration-management systems, firewall policy review, flow telemetry, synthetic trace viewers, and isolated simulator environments. Avoid generating malformed GTP traffic or sending packets to public, roaming, or production endpoints. Protect tunnel metadata and topology records. Any packet capture used operationally must be authorized, access-controlled, minimized, and retained only as policy permits.

## 9. Real-World Applications

GTP enables mobility, session continuity, and user-data transport in mobile packet cores. Defensive interconnect controls help protect roaming and partner links, isolate tenants and services, prevent unintended forwarding, and support incident investigation. GTP-U monitoring can help identify configuration drift or anomalous flow patterns, while careful minimization protects subscriber privacy.

## 10. Security Risks

Risks include tunnel endpoint spoofing or misassociation, unauthorized traffic injection, stale session state, cross-tenant leakage, exposed control endpoints, excessive state allocation, routing loops, and poor visibility across partner boundaries. Misconfigured MTU or encapsulation policy can cause service faults. Unbounded logging can reveal subscriber activity. Incorrect filtering may disrupt legitimate mobility or roaming.

## 11. Detection and Defense

Separate control and user-plane zones; allow only documented peers and interface-specific traffic; validate source addresses, tunnel state, and forwarding policy; constrain routes and resources; and apply anti-spoofing and stateful filters at appropriate boundaries. Protect management interfaces and apply change review to tunnel and firewall rules. Monitor unexpected peer/endpoint changes, state churn, drops, and volume anomalies with privacy-aware aggregation. Maintain rollback plans and validate changes in isolated, authorized environments.

## 12. Practical Lab

**Objective:** Review a fabricated GTP interconnect inventory and identify defensive control gaps without creating packets or tunnels.

- **Required hardware:** Computer or paper worksheet; no network equipment required.
- **Required software:** Spreadsheet or diagram tool.
- **Architecture:** Use the zones and boundary controls in Section 5.
- **Setup requirements:** Use fictional peers `ran-lab.invalid`, `upf-lab.invalid`, and private documentation-only ranges; do not configure interfaces or send traffic.
- **Safe instructions:** Review this synthetic inventory: (A) approved RAN endpoint with documented interface and owner; (B) unknown endpoint appearing in a fictional flow log; (C) UPF rule permitting a broader destination range than the approved design; (D) stale tunnel state after a simulated maintenance event. For each, identify validation evidence, responsible owner, possible impact, and safe corrective-control category. Do not scan, spoof, inject, replay, or modify live tunnels.
- **Expected output:** Annotated trust-boundary diagram, gap register, and prioritized prevention/detection/response control map.
- **Analysis questions:** Why is a tunnel identifier not an authentication credential? What differs between GTP-C, GTP-U, and PFCP roles? How can broad routes create cross-tenant risk? Which metrics can be aggregated to limit privacy exposure?
- **Troubleshooting:** If a scenario requires real addressing, subscriber data, or live captures, replace it with fictional values and stop any external connectivity.
- **Security lessons learned:** Tunnel security depends on peer identity, state validation, segmentation, and narrowly scoped forwarding—not on identifier secrecy alone.

## 13. Example Scenarios

A fictional UPF change review finds a proposed route broader than the documented service range. The reviewer rejects the change pending owner approval, records expected forwarding scope, and adds a synthetic regression case to an isolated validation plan. No live traffic is generated.

## 14. Important Terminology

GTP-C, GTP-U, tunnel endpoint identifier, user-plane function, PFCP, N3, N4, interconnect, peer allowlist, stateful filtering, anti-spoofing, tunnel state, and route scope.

## 15. Research References

- 3GPP TS 29.274, *3GPP Evolved Packet System (EPS); Evolved GPRS Tunnelling Protocol for Control plane (GTPv2-C)*: https://www.3gpp.org/dynareport/29274.htm
- 3GPP TS 29.281, *GPRS Tunnelling Protocol User Plane (GTPv1-U)*: https://www.3gpp.org/dynareport/29281.htm
- 3GPP TS 29.244, *Interface between the Control Plane and the User Plane nodes*: https://www.3gpp.org/dynareport/29244.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- GSMA, *GTP-U Security* guidance (consult current GSMA security publications and authorized access).

## 16. Interview Questions

1. How do GTP-C, GTP-U, and PFCP differ in role?
2. Why should control and user-plane interfaces be segmented?
3. What makes a tunnel identifier insufficient as an authentication control?
4. How can operators monitor tunnel anomalies while protecting subscriber privacy?

## 17. Knowledge Check

1. Is GTP-U the same protocol function as PFCP? **Answer:** No; GTP-U carries user-plane traffic, while PFCP controls forwarding behavior between control and user-plane functions in 5G.
2. Should unknown tunnel endpoints be trusted because they use a valid identifier? **Answer:** No; peer identity, state, policy, and interface context must be validated.
3. Can overly broad filtering or route changes disrupt roaming and mobility? **Answer:** Yes; changes require scoped review and safe validation.

## 18. Summary

GTP supports important mobile-core control and user-plane functions, while interconnect boundaries carry significant trust and availability risks. Strong segmentation, peer and state validation, narrowly scoped forwarding, governance, and privacy-aware monitoring are essential. Training should use synthetic data and offline analysis, never unsolicited live tunnel testing.