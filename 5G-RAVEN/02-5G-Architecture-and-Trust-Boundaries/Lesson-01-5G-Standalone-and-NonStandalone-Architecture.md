# Lesson 01: 5G Standalone and Non-Standalone Architecture

## 1. Learning Objectives

Distinguish SA from NSA deployment. Identify which network anchors control and user plane. State which security conclusions do not transfer between deployments.

## 2. Introduction

Two fictional operators use NR radio equipment. One uses a 5G Core (5GC); the other dual-connects NR to an Evolved Packet Core (EPC). A report that treats them as the same architecture will assign evidence to the wrong decision makers.

## 3. Technical Background

In Standalone (SA), NR connects to the 5GC. In Non-Standalone (NSA), NR provides additional user-plane capacity while an LTE anchor provides control-plane anchoring to the EPC. TS 23.501 clauses 4.2 and 5.6 describe the SA system and procedures. Deployment labels on a device do not by themselves prove the active anchor, voice path, or core.

## 4. Architecture and Internal Working

SA registration terminates at the Access and Mobility Management Function (AMF). NSA mobility control remains anchored through LTE/EPC procedures, with NR secondary-node involvement for user-plane radio resources. Session and forwarding decisions therefore involve different core functions. Evidence must name the deployment, release, and procedure before a security property is evaluated.

## 5. Architecture Diagram

```mermaid
flowchart LR
  subgraph SA[Standalone]
    UE1[UE] <--> NR1[NR gNB] <--> C1[5GC: AMF SMF UPF]
  end
  subgraph NSA[Non-Standalone]
    UE2[UE] <--> LTE[LTE eNB anchor] <--> E[EPC]
    UE2 <--> NR2[NR en-gNB] <--> E
  end
```

## 6. Protocols and Interfaces Involved

SA uses NR access with NAS to the AMF, N2 to the AMF, N3 to the UPF, and SBA interfaces in the 5GC. NSA uses LTE/EPC control and dual-connectivity radio procedures. Interface names alone do not prove identical security semantics.

## 7. Security Mechanisms

SA security is described by TS 33.501. NSA inherits relevant EPC and LTE security procedures for anchored control. A finding about SA SBI authorization does not transfer to NSA. A finding about LTE anchor behavior does not establish an SA defect.

## 8. Attack Surface Analysis

| Deployment | Registration decision maker | Forwarding decision maker | Transfer limit |
| --- | --- | --- | --- |
| SA | AMF | SMF and UPF | SBI results are SA-specific |
| NSA | LTE/EPC anchor | EPC user plane | Anchor results do not prove SA behavior |

## 9. Threat Model

An actor with access signaling reachability is modeled separately for each deployment. Prerequisites, decision makers, and observable records differ. Impact remains deployment-specific.

## 10. Documented Vulnerabilities and Research

No deployment-level vulnerability is established by architecture alone. Basin et al. analyzed 5G AKA for SA security procedures. That academic result does not establish NSA LTE-anchor behavior or any product defect in either deployment.

## 11. Red Team Research Perspective

Record deployment options in the property: release, SA or NSA, anchor, core type, and voice fallback configuration. If evidence does not identify the deployment, grade the deployment claim unknown.

## 12. Detection and Defensive Controls

Operators should inventory cells and records by deployment type. Separate SA registration metrics from NSA anchor metrics. Avoid pooling failure rates across architectures when diagnosing security controls.

## 13. Research Exercise

**Objective.** Classify three synthetic observations. Use TS 23.501 clauses 4.2 and 5.6.

| Observation | Deployment established? | Permitted conclusion |
| --- | --- | --- |
| AMF registration accepted | Yes, SA | SA registration stage only |
| NR icon shown on UE | No | No anchor conclusion |
| EPC session denied | Yes, NSA anchor | NSA session stage only |

State which function decided each outcome and which conclusions remain unknown.

## 14. Example Scenarios

A pooled dashboard reports rising failures after an NSA migration. Splitting records by anchor shows the SA cohort unchanged. The correct action is deployment-specific diagnosis, not a network-wide security conclusion.

## 15. Important Terminology

*Standalone* means NR connects to the 5GC. *Non-Standalone* means NR is dual-connected with an LTE/EPC anchor. *Anchor* means the node providing control-plane anchoring in NSA.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0, clauses 4.2 and 5.6. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which evidence establishes SA rather than NSA?
2. Why cannot SA SBI evidence be pooled with NSA anchor evidence?
3. What remains unknown from a device display alone?

## 18. Knowledge Check

1. Does NR radio equipment prove a 5GC connection? **No.**
2. Which deployment uses an LTE/EPC control anchor? **NSA.**
3. Does an SA result transfer automatically to NSA? **No.**

## 19. Summary

Deployment determines decision makers, interfaces, and evidence. Name SA or NSA, the anchor, and the release before drawing a security conclusion.