# Lesson 02: Signaling and Protocol Abuse

## 1. Learning Objectives

Model signaling abuse by protocol boundary, prerequisites, observable indicators, and defensive controls at a non-operational level.

## 2. Introduction

A fictional AMF reports rising registration failures while a partner link shows abnormal signaling volume. These are different boundaries. The lesson keeps NAS, NGAP, PFCP, GTP, SIP, Diameter, and legacy interconnect claims separate.

## 3. Technical Background

NAS supports UE-to-AMF procedures. NGAP operates on N2. PFCP controls the UPF on N4. GTP-U carries user traffic. SIP signals IMS sessions. Diameter supports applicable legacy authentication and policy interactions. SS7-era signaling remains relevant to legacy interconnects.

## 4. Architecture and Internal Working

Each protocol terminates at a defined peer and records its own outcome. Excess signaling can affect capacity at the receiving function. A transport acknowledgment does not prove application acceptance, and a volume spike alone does not prove hostile intent.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <-->|NAS via RAN| A[AMF]
  G[gNB] <-->|NGAP N2| A
  S[SMF] <-->|PFCP N4| U[UPF]
  UE <-->|SIP IMS| IMS[IMS]
  IMS <-->|Diameter where applicable| AAA[AAA functions]
  P[Partner network] <-->|Interconnect signaling| IMS
```

## 6. Protocols and Interfaces Involved

NAS, RRC, NGAP, PFCP, GTP-U, SIP, Diameter, and legacy interconnect protocols have distinct endpoints, trust assumptions, and decision records. Evidence must name the protocol and interface.

## 7. Security Mechanisms

Rate limiting, admission control, peer authentication, authorization, schema validation, interconnect screening, and capacity monitoring are defensive controls. Their effectiveness requires decision records, not design intent alone.

## 8. Attack Surface Analysis

| Surface | Prerequisite in non-operational terms | Potential impact | Primary indicator |
| --- | --- | --- | --- |
| NAS registration | Access-signaling reachability | AMF processing load | Outcome rate by stage |
| NGAP association | N2 reachability | Control transport disruption | Association failures |
| PFCP control | N4 reachability and permission failure | Forwarding-rule disruption | Rule rejection records |
| GTP user plane | N3 path reachability | Traffic loss or misdelivery | Forwarding anomalies |
| SIP/IMS | IMS reachability | Session-processing load | SIP response patterns |
| Diameter/interconnect | Partner trust relationship | Authentication or routing errors | Peer decision records |

## 9. Threat Model

An actor able to originate excessive or malformed signaling at a reachable boundary may degrade processing or exploit validation failures. Impact depends on admission limits, implementation quality, and recovery. This lesson provides no message construction or abuse procedure.

## 10. Documented Vulnerabilities and Research

Published telecom research includes formal protocol analysis, implementation studies, and incident reporting. Each result applies only to its protocol, release, product, and evidence. Basin et al. does not prove a generic signaling vulnerability.

## 11. Red Team Research Perspective

State the protocol endpoint, procedure, cohort, and falsifying observation. Correlate capacity, change, and maintenance records before attribution. Grade theoretical paths as theoretical.

## 12. Detection and Defensive Controls

Monitor procedure rates, error types, peer anomalies, queue depth, and recovery behavior by interface. Apply authenticated peering, least-privilege interconnects, screening, rate limits, and tested overload controls.

## 13. Research Exercise

**Objective.** Classify three synthetic anomalies. Use TS 33.501 and ATTACK-SURFACE-MAP.md.

| Observation | Supported boundary |
| --- | --- |
| NAS failures rose at AMF | NAS/AMF stage |
| N2 association unstable | NGAP transport stage |
| SIP errors rose at IMS | IMS signaling stage |

State why none proves hostile intent without additional evidence.

## 14. Example Scenarios

If AMF failures follow a configuration change, report temporal correlation and configuration evidence. If partner signaling spikes without local acceptance records, report receipt only.

## 15. Important Terminology

*Signaling abuse* means misuse of control messages to consume resources or trigger invalid state. *Admission control* limits accepted work. *Interconnect screening* validates partner signaling before acceptance.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. Why must signaling claims name the protocol endpoint?
2. What evidence distinguishes overload from hostile intent?
3. Which record proves PFCP rule failure?

## 18. Knowledge Check

1. Volume spike proves intent? **No.**
2. N2 transport equals NAS acceptance? **No.**
3. SIP success proves media delivery? **No.**

## 19. Summary

Signaling risk is boundary-specific. Prerequisites, indicators, and controls must be tied to the protocol and decision maker.