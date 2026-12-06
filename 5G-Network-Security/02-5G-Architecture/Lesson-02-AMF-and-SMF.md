# Lesson 02: AMF and SMF Responsibilities

## 1. Learning Objectives

Learners will differentiate AMF and SMF responsibilities, trace their coordination during registration and PDU-session procedures, understand the AMF-to-SMF relationship and N4 control, and identify security and monitoring controls relevant to both functions.

## 2. Introduction

The Access and Mobility Management Function (AMF) and Session Management Function (SMF) are distinct 5GC control-plane functions. The AMF is primarily concerned with access and mobility management and UE signaling; the SMF manages PDU sessions and programs user-plane behavior through the UPF. Neither function forwards ordinary application packets as its principal role.

## 3. Technical Explanation

The AMF terminates relevant NAS signaling toward the UE, handles registration and connection/mobility management procedures, and coordinates with other network functions as required. Its responsibilities include access control and mobility-related signaling, but exact behavior depends on the specified procedure and deployment.

The SMF selects and manages PDU-session context, allocates or coordinates session parameters, selects and controls UPF resources, and interacts with policy functions. The SMF communicates with UPF over N4 using PFCP to establish, modify, and remove forwarding state. A UE may have session context managed by an SMF while access and mobility context is handled by an AMF. The AMF and SMF coordinate over 5GC service-based interactions; they are not interchangeable.

One AMF may support multiple UEs and interact with multiple SMFs; one SMF can coordinate with one or more UPFs according to session and deployment requirements. These are architectural possibilities, not fixed cardinalities in every deployment.

## 4. Internal Working

For a simplified registration, UE signaling passes through NG-RAN to the AMF. The AMF coordinates required authentication and subscription checks with other functions. Registration is distinct from establishing a data session. When the UE requests a PDU session, the request is conveyed to the relevant session-management procedure; the SMF handles session control, obtains policy input where required, and configures UPF rules over N4. The user-plane path then carries traffic through the RAN and UPF. This is a conceptual sequence and omits optional messages and deployment-specific choices.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE as UE
  participant RAN as NG-RAN
  participant AMF as AMF
  participant SMF as SMF
  participant PCF as PCF (if applicable)
  participant UPF as UPF
  participant DN as Data Network
  UE->>RAN: Registration signaling (NAS)
  RAN->>AMF: N2 / UE signaling transfer
  AMF->>AMF: Access and mobility procedure handling
  Note over UE,AMF: Registration and authentication are not a PDU session
  UE->>RAN: PDU Session Establishment request
  RAN->>AMF: NAS signaling transfer
  AMF->>SMF: Session-management service interaction
  SMF->>PCF: Policy interaction (deployment/procedure dependent)
  SMF->>UPF: N4 PFCP session control
  UPF-->>SMF: N4 response
  SMF-->>AMF: Session procedure result
  AMF-->>UE: NAS response via NG-RAN
  UE->>RAN: User packets
  RAN->>UPF: N3 user plane
  UPF->>DN: Forwarded traffic
```

## 6. Protocols Involved

NAS carries UE control signaling. N2 carries NG-RAN-to-AMF signaling. AMF and SMF interact through specified 5GC service-based operations. N4 uses PFCP between SMF and UPF; N3 commonly carries user-plane GTP-U. TS 23.502 defines the procedures, TS 23.501 describes architecture, TS 29.244 specifies PFCP-based N4 behavior, and TS 33.501 covers security architecture and procedures.

## 7. Hardware Involved

AMF and SMF are software network functions deployed on operator-controlled compute, which may be virtualized or containerized. Supporting infrastructure includes secured servers, network interfaces, storage, and management systems. A laboratory may emulate functions on one computer with private virtual networking; radio hardware is not needed for this conceptual exercise.

## 8. Software and Tools

Open5GS and free5GC expose selected 5GC function behavior in software; implementations and supported procedures vary. Wireshark can examine authorized lab captures and PFCP/NAS dissectors where supported. Prometheus and Grafana may be used for synthetic or lab metrics. Do not inspect live subscriber traffic or connect an experimental core to a public mobile network.

## 9. Real-World Applications

AMF and SMF coordinate mobility and session continuity as users move or sessions change. The SMF can select user-plane resources appropriate to a data network or deployment policy, while AMF continues access and mobility management. In roaming, serving and home network responsibilities are distributed according to the roaming architecture and agreements; exact paths must be verified against applicable procedures.

## 10. Security Risks

AMF risks include unauthorized NAS-related state changes, resource exhaustion, weak access controls, or insufficient protection of UE context. SMF risks include improper session authorization, insecure SBI access, excessive privilege, incorrect UPF programming, or exposure of session metadata. N4 compromise or misconfiguration can affect packet forwarding. Shared infrastructure risks include container escape, secrets exposure, API abuse, and inadequate tenant segmentation. These are threat categories, not claims that a given implementation is vulnerable.

## 11. Detection and Defense

For AMF, monitor abnormal registration/de-registration rates, authentication failures, mobility update patterns, resource utilization, and unexpected configuration changes. For SMF, monitor PDU-session establishment failures, unusual session churn, policy mismatches, N4/PFCP errors, and unexpected UPF rule changes. Correlate logs with synchronized timestamps and synthetic or pseudonymized identifiers under appropriate access controls. Enforce least privilege, service authentication, network segmentation, secure secrets, rate controls, patching, and approved configuration baselines.

## 12. Practical Lab

**Objective:** Distinguish access/mobility control from session control using a synthetic event timeline.

- **Required hardware:** Computer only.
- **Required software:** Text editor or spreadsheet; optional offline Wireshark and a synthetic training capture.
- **Architecture:** Use the sequence diagram in Section 5.
- **Setup requirements:** Work offline with invented UE/session labels and no real identities or operator captures.
- **Safe instructions:** Create a table with events: registration request, AMF handling, authentication interaction (abstract only), PDU-session request, SMF handling, N4 configuration event, and user-plane packet forwarding. Assign an owner function to each. Do not generate or transmit live NAS signaling or PFCP messages.
- **Expected output:** A synthetic timeline and a two-column AMF-versus-SMF responsibility matrix.
- **Analysis questions:** Why is successful registration not proof that a PDU session exists? Which function changes UPF forwarding state? What counters could distinguish registration failures from session failures?
- **Troubleshooting:** Keep procedures separate and do not infer missing messages; use TS 23.502 to verify any detailed procedure claims.
- **Security lessons learned:** Function-specific telemetry improves triage and avoids confusing mobility failures with session or user-plane failures.

## 13. Example Scenarios

In a private simulator, synthetic UE `UE-A` registers, then requests a data session named `SESSION-A`. The AMF handles access-related signaling; the SMF creates session context and requests corresponding UPF state. Packets to a private test DN traverse the user plane. This scenario contains no real subscriber identifiers or public network interactions.

## 14. Important Terminology

AMF, SMF, UPF, NAS, N2, N3, N4, PFCP, SBI, PDU session, registration, access management, mobility management, and session management. See the glossary and 3GPP TS 23.501/23.502 for standardized context.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 29.244, *Interface between the Control Plane and the User Plane nodes*: https://www.3gpp.org/dynareport/29244.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm

## 16. Interview Questions

1. Which AMF responsibilities are associated with access and mobility?
2. How does SMF affect the user plane without forwarding application packets itself?
3. Why should registration and PDU-session establishment be treated as separate procedure outcomes?
4. What telemetry helps distinguish AMF incidents from SMF/UPF incidents?

## 17. Knowledge Check

1. Which function manages PDU-session context? **Answer:** SMF.
2. Which function is primarily responsible for access and mobility management? **Answer:** AMF.
3. Which interface/protocol family supports SMF-to-UPF control? **Answer:** N4 using PFCP.

## 18. Summary

AMF and SMF have complementary but distinct control-plane responsibilities. AMF handles access and mobility management; SMF manages PDU sessions and configures user-plane resources, including UPFs through N4/PFCP. Understanding this division enables accurate architecture analysis, security monitoring, and incident triage.