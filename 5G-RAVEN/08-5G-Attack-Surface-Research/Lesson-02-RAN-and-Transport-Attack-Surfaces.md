# Lesson 02: RAN and Transport Attack Surfaces

## 1. Learning Objectives

Map radio, RRC, NAS carriage, N2, N3, and transport-management surfaces. Separate observation from core impact.

## 2. Introduction

A fictional operator investigates cell failures. Radio observations, RRC outcomes, NAS records, and transport health point to different boundaries.

## 3. Technical Background

The RAN provides NR access through gNB functions. RRC terminates at the gNB. NAS is carried to the AMF. N2 provides control association. N3 carries user traffic. Transport networks interconnect these elements.

## 4. Architecture and Internal Working

Radio units, distributed functions, and central functions may be separated by functional split. Transport carries control, synchronization, management, and user traffic. Each component produces its own health and decision records.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> RU[Radio unit]
  RU <--> DU[Distributed unit]
  DU <--> CU[Central unit]
  CU <-->|N2| A[AMF]
  CU <-->|N3| U[UPF]
  T[Transport and timing] <--> RU
  T <--> DU
  T <--> CU
```

## 6. Protocols and Interfaces Involved

RRC, NAS, NGAP, GTP-U, synchronization, and management interfaces may be present. Exact interfaces depend on the functional split and deployment.

## 7. Security Mechanisms

Authenticated management, interface protection, timing integrity, software integrity, and monitoring protect RAN and transport. Radio observations alone do not prove core compromise.

## 8. Attack Surface Analysis

| Surface | Owner | Evidence |
| --- | --- | --- |
| Radio | RU/gNB | Radio health |
| RRC | gNB functions | Procedure outcome |
| N2 | gNB and AMF | Association record |
| N3 | gNB and UPF path | Forwarding outcome |
| Timing and transport | Operator infrastructure | Health and synchronization records |

## 9. Threat Model

Radio interference, transport failure, and management misuse are different positions. Prerequisites and impacts differ. A cell outage alone does not establish hostile activity.

## 10. Documented Vulnerabilities and Research

No product vulnerability follows from this inventory. Basin et al. analyzed 5G AKA formally; their result does not prove RAN or transport implementation behavior.

## 11. Red Team Research Perspective

Correlate authorized cell inventory, radio health, RRC outcomes, NAS outcomes, transport alarms, and maintenance records. Record unknown coverage.

## 12. Detection and Defensive Controls

Monitor unauthorized cells, radio anomalies, association failures, transport errors, timing loss, and registration divergence. Preserve minimized records.

## 13. Research Exercise

**Objective.** Classify four synthetic anomalies. Use TS 38.300 and TS 23.501.

| Observation | Supported boundary |
| --- | --- |
| Radio signal weak | Radio stage |
| N2 association down | Control transport stage |
| NAS rejected | AMF stage |
| Packet loss after session | Forwarding stage |

State which observations do not prove hostile activity.

## 14. Example Scenarios

If transport alarms precede cell failures, investigate transport health first. If radio is healthy but NAS fails, review AMF records.

## 15. Important Terminology

*Transport* means the network carrying RAN control and user traffic. *Functional split* means distribution of gNB functions across components. *Association* means the logical N2 relationship between gNB and AMF.

## 16. Research References

- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*. [Specification history](https://www.3gpp.org/dynareport/38300.htm)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. What proves N2 association health?
2. Why does radio failure not prove core compromise?
3. Which records separate transport from AMF failure?

## 18. Knowledge Check

1. Radio failure equals hostile activity? **No.**
2. N2 carries NAS? **Yes.**
3. N3 carries user traffic? **Yes.**

## 19. Summary

RAN and transport surfaces must be mapped by component and interface. Evidence at one boundary does not prove impact at another.