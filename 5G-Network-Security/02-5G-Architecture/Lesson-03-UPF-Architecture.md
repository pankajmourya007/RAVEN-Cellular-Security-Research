# Lesson 03: User Plane Function Architecture

## 1. Learning Objectives

Learners will describe the UPF's role in 5G packet forwarding, distinguish the N3 and N4 paths, explain PFCP-controlled forwarding state and common UPF placement choices, and identify defensive monitoring and isolation requirements.

## 2. Introduction

The User Plane Function (UPF) is the 5G Core function that handles user-plane traffic. The Session Management Function (SMF) controls session behavior and programs UPF state; it does not normally forward each application packet. This separation allows user-plane resources to be deployed and scaled independently, including at distributed or edge locations.

## 3. Technical Explanation

The UPF may perform packet routing and forwarding, packet inspection/classification as configured, traffic measurement, and other user-plane functions defined by 3GPP. Its behavior depends on session rules supplied by the SMF and on implementation and deployment. The N3 interface connects NG-RAN and UPF for user-plane transport, commonly using GTP-U tunnels. N4 connects SMF and UPF for control; PFCP conveys session and forwarding rules.

UPFs may be centralized, distributed, or chained according to operator architecture, service location, and policy. A local UPF can reduce the path to an enterprise or edge DN, while centralized placement may simplify some operational functions. Selection and topology are governed by policy and procedures; proximity alone does not guarantee latency or service quality.

## 4. Internal Working

When a PDU session is established or modified, the SMF determines the required user-plane treatment and sends relevant PFCP session messages to the selected UPF over N4. The UPF installs or updates forwarding state. User traffic can then traverse a tunnel between gNB and UPF on N3 and be forwarded to the applicable DN. For downlink traffic, the UPF applies configured state to route traffic toward the relevant access tunnel. Exact rule structures and procedures are defined in PFCP and 3GPP specifications; this lesson avoids generating live control messages.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <-->|NR user traffic| GNB[gNB]
  GNB -->|N3: GTP-U user plane| UPF[UPF]
  SMF[SMF] -->|N4: PFCP control and rules| UPF
  AMF[AMF] -. session signaling coordination .-> SMF
  UPF -->|forwarding per installed state| DN[Data Network]
  UPF -. optional user-plane chain/branch .-> UPF2[Additional UPF, deployment dependent]
  DN --> APP[Enterprise, edge, or internet service]
```

## 6. Protocols Involved

N3 commonly carries user traffic using GTP-U. N4 uses PFCP between SMF and UPF. N2 and NAS support control-plane procedures that establish or modify sessions, but do not constitute the user-packet path. The relevant specifications include TS 29.244 (PFCP/N4), TS 23.501 (architecture), and TS 23.502 (procedures). Implementations may expose additional telemetry or management protocols that require separate security controls.

## 7. Hardware Involved

UPFs may run on general-purpose servers, virtual machines, or specialized packet-processing platforms with network interface cards (NICs) optimized for throughput and latency. Distributed deployments may use edge compute and redundant transport. Research can use a software implementation in a private VM or container network, without radio hardware or public-network connectivity.

## 8. Software and Tools

Open5GS and free5GC include UPF implementations with version-dependent capabilities. Wireshark can decode authorized offline PFCP or GTP captures when supported; tcpdump can capture packets on a lab-only interface. Linux network namespaces, virtual Ethernet links, and traffic generators can support isolated packet-path study. Keep captures synthetic or explicitly authorized and avoid capturing subscriber traffic.

## 9. Real-World Applications

UPFs support traffic breakout to data networks, enterprise/private services, edge computing, policy enforcement, and user-plane measurement. Operators may select different UPFs based on session context and deployment policies. Roaming and interworking can affect user-plane anchoring; topology depends on the roaming model and operator configuration.

## 10. Security Risks

Risks include unauthorized N4 access, unsafe PFCP exposure, permissive or incorrect forwarding rules, GTP tunnel abuse, inadequate isolation between tenants, management-plane exposure, and resource exhaustion. A compromised UPF can affect packet confidentiality, integrity, availability, or routing depending on its privileges and position. Telemetry and packet captures may contain sensitive metadata and require strict access control and retention policy.

## 11. Detection and Defense

Restrict N4 reachability to authorized SMF-UPF peers; apply transport and infrastructure protections as specified for the deployment; validate PFCP associations and session changes; use least privilege; and isolate user-plane, control-plane, and management networks. Monitor unexpected tunnel/session creation, changes in forwarding rules, abnormal packet rates, malformed or rejected control traffic, resource saturation, and traffic to unexpected destinations. Correlate alarms with SMF configuration and change records.

## 12. Practical Lab

**Objective:** Model an isolated user-plane path and distinguish it from the SMF control path.

- **Required hardware:** Computer only.
- **Required software:** Diagram editor; optionally a local simulator and Wireshark for a provided synthetic capture.
- **Architecture:** Use the diagram in Section 5.
- **Setup requirements:** Offline or host-only lab; synthetic UE/session labels; no public network, live subscriber capture, or RF transmission.
- **Safe instructions:** Draw two separate paths: (1) SMF-to-UPF control over N4 and (2) UE-to-gNB-to-UPF user traffic over N3. Label where rules are installed and where packets are forwarded. If using a training capture, inspect it offline and annotate only protocol fields; do not generate or replay PFCP against external systems.
- **Expected output:** An annotated path diagram and a short note explaining the effect of an incorrect forwarding rule.
- **Analysis questions:** Why is N4 not the application-data path? Which monitoring source can reveal rule changes? What risks follow from overly broad tunnel or route configuration?
- **Troubleshooting:** Verify interface direction and distinguish outer tunnel headers from inner user packets in synthetic examples. Confirm protocol decoding against the relevant specification and capture version.
- **Security lessons learned:** UPF security requires both control-plane authorization and validation of resulting data-plane behavior.

## 13. Example Scenarios

A synthetic lab SMF creates session state for `SESSION-A` and configures a UPF to forward test traffic to a private documentation server. An analyst compares a fabricated N4 control event with an offline N3 packet sample. No real subscriber or live operator data is used.

## 14. Important Terminology

UPF, SMF, N3, N4, PFCP, GTP-U, PDU session, forwarding rule, tunnel endpoint, DN, user plane, edge deployment, and traffic steering. See [GLOSSARY.md](../GLOSSARY.md) and 3GPP TS 29.244 for normative detail.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 29.244, *Interface between the Control Plane and the User Plane nodes*: https://www.3gpp.org/dynareport/29244.htm
- 3GPP TS 29.281, *GPRS Tunnelling Protocol User Plane (GTPv1-U)*: https://www.3gpp.org/dynareport/29281.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm

## 16. Interview Questions

1. What is the functional distinction between UPF and SMF?
2. Which interface carries user-plane tunnels between NG-RAN and UPF?
3. What role does PFCP play on N4?
4. How would a defender detect an unauthorized change to UPF forwarding state?

## 17. Knowledge Check

1. Does N4 usually carry application packets? **Answer:** No; it carries SMF-UPF control signaling.
2. What is commonly used for user-plane tunneling on N3? **Answer:** GTP-U.
3. Does a local UPF automatically guarantee lower latency? **Answer:** No; end-to-end routing, load, and radio/transport conditions also matter.

## 18. Summary

The UPF forwards user traffic under SMF control. N3 commonly carries GTP-U user traffic; N4 carries PFCP control. UPF placement and chaining support varied service topologies, while increasing the importance of strict interface protection, forwarding-rule validation, isolation, and monitoring.