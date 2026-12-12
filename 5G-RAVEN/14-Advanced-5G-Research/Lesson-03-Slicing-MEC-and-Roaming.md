# Lesson 03: Slicing, MEC, and Roaming

## 1. Learning Objectives

Separate slice policy, edge-application placement, visited access, home subscription authority, and local acceptance evidence.

## 2. Introduction

A fictional roaming subscriber uses one slice while another slice is denied. An edge application is reachable, but a service operation is rejected. Slice selection, edge placement, visited policy, and home authority are separate decisions.

## 3. Technical Background

A network slice is a logical network instance. TS 23.501 defines slicing architecture. TS 23558 is titled *Architecture for enabling Edge Applications*. In roaming, the visited network provides access and the home network retains subscription authority.

## 4. Architecture and Internal Working

The NSSF supports slice selection. AMF and SMF apply access and session decisions. The PCF supplies policy. Edge applications execute in a deployment-specific placement. During roaming, visited and home functions record their own outcomes and partner assertions require local acceptance.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> VA[Visited AMF]
  VA <--> NS[NSSF]
  VA <--> SMF[Visited SMF]
  SMF <--> UPF[Visited UPF]
  UPF <--> EDGE[Edge application]
  VA <--> HOME[Home AUSF and UDM]
  EDGE -.->|Separate application outcome| APP[Application decision]
```

## 6. Protocols and Interfaces Involved

NAS, SBI, N3, N4, roaming interfaces, and edge-application interfaces may apply. Exact interfaces and versions are deployment evidence.

## 7. Security Mechanisms

Slice authorization, edge-application authorization, visited-network policy, home authentication support, local acceptance of partner assertions, and audit logging are separate controls.

## 8. Attack Surface Analysis

| Surface | Decision | Evidence |
| --- | --- | --- |
| Slice selection | NSSF-supported selection | Selection outcome |
| Slice policy | PCF and subscription decision | Policy record |
| Session | SMF decision | Session outcome |
| Edge application | Application authorization | Application decision |
| Roaming | Home support and visited acceptance | Correlated home and visited records |

## 9. Threat Model

Cross-slice access, unauthorized edge exposure, or misuse of a partner assertion requires separate prerequisites and evidence. Impact depends on the affected service and local acceptance logic.

## 10. Documented Vulnerabilities and Research

Architecture does not establish isolation or roaming defects. Basin et al. analyzed 5G AKA formally and did not evaluate slice, MEC, or roaming implementations.

## 11. Red Team Research Perspective

State slice instance, visited and home operators, edge placement, operation, and decision maker. Do not infer one outcome from another.

## 12. Detection and Defensive Controls

Monitor slice-selection anomalies, cross-slice denials, edge onboarding, partner assertions, authentication outcomes, and local acceptance decisions.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 23.501 and TS 23.558.

| Outcome | Supported conclusion |
| --- | --- |
| Slice selected | Selection stage only |
| Edge application reachable | Placement or reachability stage |
| Home authentication support completed | Home stage |

State which local acceptance evidence is still needed for a roaming-service conclusion.

## 14. Example Scenarios

If selection and home support succeed but the visited session is denied, review visited policy. If the edge application is reachable but denies the operation, report the application decision separately.

## 15. Important Terminology

*Network slice* means a logical network instance. *MEC* means Multi-access Edge Computing. *Visited network* provides roaming access. *Home network* owns subscription authority.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 23.558, *Architecture for enabling Edge Applications*. [Specification history](https://www.3gpp.org/dynareport/23558.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. Which function supports slice selection?
2. What does edge reachability prove?
3. What distinguishes partner receipt from local acceptance?

## 18. Knowledge Check

1. Slice selection proves session success? **No.**
2. Edge reachability proves application authorization? **No.**
3. Partner assertion arrival proves acceptance? **No.**

## 19. Summary

Slice, edge, visited, and home decisions are separate. Each claim requires its own decision record and correlation basis.