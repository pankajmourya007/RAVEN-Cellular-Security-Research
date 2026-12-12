# Lesson 04: Control Plane and User Plane

## 1. Learning Objectives

Distinguish control-plane decisions from user-plane forwarding. Match each symptom to the plane and function that can prove it.

## 2. Introduction

A fictional subscriber registers successfully but cannot reach an application. Another subscriber reaches the application but experiences repeated registration failures afterward. The two symptoms involve different planes and require different evidence.

## 3. Technical Background

The control plane coordinates registration, mobility, authentication support, policy, and session management. The user plane forwards subscriber packets between the RAN and data networks. TS 23.501 defines the separation. Control-plane success does not certify forwarding, and forwarding activity does not certify control-plane correctness.

## 4. Architecture and Internal Working

The AMF handles registration and mobility control. The SMF manages sessions and policy interactions. The SMF programs forwarding behavior in the UPF through N4. The UPF forwards packets on N3 and N6. Control functions decide whether service should exist; the UPF executes packet forwarding for established paths.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> G[gNB]
  G <-->|N2 control| A[AMF]
  A <--> S[SMF]
  S <-->|N4 control| U[UPF]
  G <-->|N3 user traffic| U
  U <-->|N6| D[Data network]
```

## 6. Protocols and Interfaces Involved

NAS and NGAP support control procedures. PFCP supports SMF-to-UPF control on N4. GTP-U commonly carries user traffic on N3. HTTP/2-based SBI supports interactions among control functions where specified.

## 7. Security Mechanisms

Control-plane security protects signaling integrity, peer authentication, and authorization. User-plane security depends on access-stratum protections, transport safeguards, session authorization, and UPF rule enforcement. Monitoring must cover both planes without conflating their records.

## 8. Attack Surface Analysis

| Plane | Primary functions | Typical evidence |
| --- | --- | --- |
| Control | AMF, SMF, PCF, AUSF, UDM | Procedure and policy decisions |
| User | gNB, UPF | Session path and forwarding outcome |
| Boundary | SMF-to-UPF control | Rule installation outcome |

## 9. Threat Model

Control-plane abuse can affect signaling capacity or session state. User-plane abuse can affect forwarding resources or traffic integrity. Prerequisites and affected assets differ by plane. A user-plane symptom alone does not establish a control-plane defect.

## 10. Documented Vulnerabilities and Research

Plane separation is an architectural property, not proof of product security. Basin et al. studied 5G AKA assumptions. Their academic result does not establish UPF forwarding behavior or a deployed control-plane flaw.

## 11. Red Team Research Perspective

State the plane in every property. Example: “Every accepted registration in the cohort has a completed security-context outcome.” Write a separate property for session rule installation and forwarding.

## 12. Detection and Defensive Controls

Dashboard registration, authentication, session, rule-installation, and forwarding outcomes separately. Alert on divergence between planes, such as accepted sessions without forwarding records, after checking export completeness.

## 13. Research Exercise

**Objective.** Classify four synthetic outcomes by plane. Use TS 23.501 and TS 33.501.

| Outcome | Plane |
| --- | --- |
| Registration accepted | Control |
| UPF rule installed | Control-to-user boundary |
| Application packet forwarded | User |
| Subscription policy denied session | Control |

Identify which outcomes remain unknown if only AMF records are supplied.

## 14. Example Scenarios

If registration succeeds and policy denies the session, the user plane may never be engaged. If the session and rules succeed but traffic stops, investigate forwarding and data-network reachability paths with UPF evidence.

## 15. Important Terminology

*Control plane* coordinates service state. *User plane* forwards subscriber traffic. *N4* is the SMF-to-UPF control interface.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which plane proves a registration outcome?
2. Which interface controls UPF forwarding rules?
3. What evidence distinguishes a policy denial from a forwarding failure?

## 18. Knowledge Check

1. Does registration prove forwarding? **No.**
2. Which function manages sessions? **SMF.**
3. Which function forwards packets? **UPF.**

## 19. Summary

Keep plane, function, and evidence aligned. Control decisions authorize and configure service; user-plane records prove forwarding.