# Lesson 02: 5G Core Network Functions

## 1. Learning Objectives

Map each major 5G Core function to its decision, interfaces, and trust relationships. Identify evidence that each function can and cannot provide.

## 2. Introduction

A fictional operator investigates a failed data service. Registration succeeded, but the user could not reach the requested network. The functions involved made separate decisions. Assigning the failure to “the core” would conceal the decision that actually requires review.

## 3. Technical Background

The 5G Core separates control-plane functions from the User Plane Function (UPF). Major control functions include the Access and Mobility Management Function (AMF), Session Management Function (SMF), Authentication Server Function (AUSF), Unified Data Management (UDM), Unified Data Repository (UDR), Network Repository Function (NRF), Policy Control Function (PCF), Network Slice Selection Function (NSSF), and Network Exposure Function (NEF). TS 23.501 defines their roles.

## 4. Architecture and Internal Working

The AMF manages registration and mobility. The AUSF supports subscriber authentication with UDM. The UDM manages subscription data, commonly with UDR storage. The NRF supports registration and discovery of network functions. The PCF supplies policy rules. The NSSF supports slice selection. The SMF manages sessions and controls the UPF. The UPF forwards packets. The NEF exposes controlled capabilities to external authorized applications.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> G[gNB] <--> A[AMF]
  A <--> AU[AUSF] <--> U[UDM] <--> R[UDR]
  A <--> S[SMF] <--> P[UPF] <--> DN[Data network]
  A -.-> N[NRF]
  S -.-> PC[PCF]
  A -.-> NS[NSSF]
  EXT[Authorized application] <--> NE[NEF]
```

## 6. Protocols and Interfaces Involved

NAS terminates at the AMF. NGAP runs on N2 between gNB and AMF. Packet Forwarding Control Protocol (PFCP) controls the UPF from the SMF. Service-Based Interfaces (SBIs) connect control functions. GTP-U carries user-plane traffic on N3 and N6 paths as specified.

## 7. Security Mechanisms

Each function must authenticate peers where required and authorize operations. Discovery by the NRF does not authorize a producer operation. Subscription data in UDM/UDR requires strict access control. NEF exposure requires application authorization and data minimization.

## 8. Attack Surface Analysis

| Function | Security decision | Primary evidence |
| --- | --- | --- |
| AMF | Registration and mobility state | Procedure outcome |
| AUSF/UDM | Authentication support and subscription data | Authentication outcome, access decision |
| NRF | Profile registration and discovery | Profile and discovery records |
| PCF | Policy supply | Policy decision |
| SMF | Session and UPF control | Session decision |
| UPF | Packet forwarding | Forwarding outcome |
| NEF | External capability exposure | Application authorization decision |

## 9. Threat Model

A compromised or misconfigured function is a separate actor position for each function. Prerequisites are function-specific reachability and permissions. Impact depends on the decisions that function controls. No single core-wide impact follows from one function-level concern.

## 10. Documented Vulnerabilities and Research

Architecture defines intended decisions; it does not prove a product flaw. Basin et al. is an academic formal analysis of 5G AKA. It supplies no evidence about UPF forwarding, NEF exposure, or NRF authorization in a deployed product.

## 11. Red Team Research Perspective

Start from the user-visible symptom, then identify the last successful decision and the first failed or unknown decision. Request records from those functions. Do not infer later-stage outcomes from earlier-stage success.

## 12. Detection and Defensive Controls

Log decisions by function and operation with minimized identifiers. Monitor registration, authentication, policy, session, and forwarding outcomes separately. Alert on unexpected consumer-to-producer relationships and profile changes.

## 13. Research Exercise

**Objective.** Assign each synthetic outcome to its decision maker. Use TS 23.501 architecture clauses and TS 33.501 clause 6.

| Outcome | Function |
| --- | --- |
| Registration accepted | AMF |
| Authentication support completed | AUSF/UDM |
| Service profile discovered | NRF |
| Data network denied by policy | SMF/PCF decision path |
| Packet forwarded | UPF |

State which outcomes are established, unknown, or outside the supplied record set.

## 14. Example Scenarios

If registration and authentication succeeded but the session was denied, review subscription and policy inputs at the SMF/PCF path. If the session succeeded but forwarding failed, review UPF rule installation and forwarding records.

## 15. Important Terminology

*Network function* means a logical 5G Core entity with defined responsibilities. *Producer* means a function providing a service. *Consumer* means a function invoking that service.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which function supplies the authoritative registration outcome?
2. Why does NRF discovery not prove producer authorization?
3. Which record would establish UPF forwarding?

## 18. Knowledge Check

1. Which function forwards user packets? **UPF.**
2. Which function manages sessions? **SMF.**
3. Does registration success prove forwarding? **No.**

## 19. Summary

Name the function, decision, interface, and record. Separate registration, authentication, discovery, policy, session, and forwarding outcomes before assigning cause or impact.