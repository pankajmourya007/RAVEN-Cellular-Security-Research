# Lesson 06: Network Slicing Boundaries

## 1. Learning Objectives

Distinguish slice selection, slice instance policy, and slice isolation evidence. Identify which records prove a cross-slice conclusion.

## 2. Introduction

A fictional operator provides two slices. Traffic for one slice succeeds while the other is denied. The investigator must determine whether the failure is slice selection, subscription policy, session establishment, or shared-resource behavior.

## 3. Technical Background

A network slice is a logical network instance tailored for selected services. The Network Slice Selection Function (NSSF) supports slice selection. The AMF, SMF, PCF, and UPF apply access, policy, session, and forwarding decisions for the selected slice. TS 23.501 defines slicing architecture.

## 4. Architecture and Internal Working

The UE requests access associated with a slice. The NSSF supports selection of an appropriate slice instance. The AMF records registration context. The SMF establishes a session for the selected slice. The PCF applies policy. The UPF forwards packets for active sessions. Slice selection evidence does not prove session policy or packet forwarding.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> G[gNB] <--> A[AMF]
  A <--> NS[NSSF]
  A <--> S[SMF]
  S <--> P[PCF]
  S <--> U[UPF]
  U <--> D[Data network]
```

## 6. Protocols and Interfaces Involved

NAS conveys UE-to-AMF registration and session signaling through the access path. SBI interactions support AMF, NSSF, SMF, and PCF functions where specified. N3 carries user traffic to the UPF.

## 7. Security Mechanisms

Slice authorization depends on subscription and policy. Isolation requires separate control of identities, policy, resources, and forwarding decisions. Shared infrastructure does not by itself prove shared failure or cross-slice exposure.

## 8. Attack Surface Analysis

| Boundary | Decision maker | Evidence |
| --- | --- | --- |
| Slice selection | NSSF and AMF path | Selection outcome |
| Slice policy | PCF and subscription data | Policy decision |
| Session establishment | SMF | Session outcome |
| Forwarding | UPF | Forwarding outcome |

## 9. Threat Model

An actor position in one slice does not automatically imply reachability in another. Prerequisites include authorization to the affected slice or a shared control weakness. Impact requires slice-specific evidence.

## 10. Documented Vulnerabilities and Research

Slicing architecture does not establish an isolation defect. Basin et al. analyzed 5G AKA formally; that result does not prove slice-selection, policy, or forwarding behavior in a deployed network.

## 11. Red Team Research Perspective

State the slice instance, subscription cohort, and decision in every property. Compare successful and denied cohorts only after confirming that selection, policy, and export coverage are equivalent.

## 12. Detection and Defensive Controls

Monitor selection, registration, policy, session, and forwarding outcomes by slice. Alert on unexpected slice access, policy divergence, and shared-resource anomalies. Review change records before attributing failures to isolation weaknesses.

## 13. Research Exercise

**Objective.** Classify three synthetic records. Use TS 23.501 slicing clauses and TS 33.501 clause 6.

| Record | Supported conclusion |
| --- | --- |
| Slice A selected | Selection stage only |
| Slice B session denied by policy | Policy or subscription stage |
| Slice A packet forwarded | Slice A forwarding stage |

State which cross-slice conclusion remains unsupported.

## 14. Example Scenarios

If Slice B is denied by an approved subscription policy, the evidence supports enforcement for that cohort. It does not establish a cross-slice isolation failure. Review Slice B policy inputs separately.

## 15. Important Terminology

*Network slice* means a logical network instance. *Slice selection* means choosing an instance for access. *Isolation* means separation of policy, resources, and decisions between slices.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which function supports slice selection?
2. What evidence proves slice-specific forwarding?
3. Why does a denial in one slice not prove cross-slice exposure?

## 18. Knowledge Check

1. Does slice selection prove a session? **No.**
2. Which function manages sessions? **SMF.**
3. Does shared infrastructure prove isolation failure? **No.**

## 19. Summary

Separate slice selection, policy, session, and forwarding. Isolation claims require slice-specific evidence for the affected decision.