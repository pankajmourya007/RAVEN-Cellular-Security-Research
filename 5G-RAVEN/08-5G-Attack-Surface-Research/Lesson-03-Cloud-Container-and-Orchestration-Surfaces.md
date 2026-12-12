# Lesson 03: Cloud, Container, and Orchestration Surfaces

## 1. Learning Objectives

Map virtualized core surfaces by workload, identity, network, and management authority. Separate platform evidence from NF decisions.

## 2. Introduction

A fictional operator runs network functions as containerized workloads. A service failure could originate in the NF, its identity policy, its network placement, or the orchestration platform.

## 3. Technical Background

Cloud-native deployments may use virtual machines, containers, Kubernetes, service meshes, and software-defined networking. These platforms host network functions but do not replace 3GPP authentication and authorization requirements.

## 4. Architecture and Internal Working

Orchestrators schedule workloads and apply configuration. Identity systems authenticate workloads and administrators. Network policies control reachability. Each NF still makes its specified service decisions and records outcomes.

## 5. Architecture Diagram

```mermaid
flowchart LR
  ADM[Authorized administrators] --> ORC[Orchestration]
  ORC --> WL[NF workloads]
  WL <--> WL2[Peer NF workloads]
  ID[Identity and policy] --> WL
  MON[Monitoring and audit] <--> ORC
  MON <--> WL
```

## 6. Protocols and Interfaces Involved

Platform APIs, container runtimes, identity providers, service-mesh components, and 3GPP SBIs may all be present. Exact products and interfaces are deployment-specific.

## 7. Security Mechanisms

Workload identity, least-privilege service accounts, image integrity, network segmentation, secret protection, audit logging, and patch management are platform controls. A platform health record does not prove an NF authorization outcome.

## 8. Attack Surface Analysis

| Surface | Question | Evidence |
| --- | --- | --- |
| Workload identity | Which workload is calling? | Identity decision |
| Image and configuration | What version is running? | Provenance record |
| Network policy | Who can reach whom? | Policy export |
| Orchestration | Who changed placement or config? | Audit record |
| NF service | Was the operation allowed? | Producer decision |

## 9. Threat Model

Excessive workload permission or misconfigured network policy is a potential weakness. Prerequisites include platform reachability and policy failure. Impact depends on NF authorization and segmentation.

## 10. Documented Vulnerabilities and Research

Cloud-native architecture alone does not establish a vulnerability. Basin et al. analyzed 5G AKA formally; their result does not prove container or Kubernetes implementation behavior.

## 11. Red Team Research Perspective

Inventory workload identity, image version, configuration version, network policy, and NF decision separately. Use synthetic exports and do not handle production secrets.

## 12. Detection and Defensive Controls

Monitor privileged workloads, policy drift, unexpected network flows, image changes, and authorization denials. Alert on divergence between declared and effective configuration.

## 13. Research Exercise

**Objective.** Classify four synthetic records. Use TS 23.501 and RESEARCH-METHODOLOGY.md.

| Record | Supported conclusion |
| --- | --- |
| Workload scheduled | Platform placement only |
| Network policy allows peer | Reachability intent |
| Producer denied operation | Authorization decision |
| Image version changed | Configuration provenance |

State why scheduling does not prove service authorization.

## 14. Example Scenarios

If a workload is scheduled and reachable but the producer denies export, the controlling evidence is the producer decision. Platform data explains placement, not permission.

## 15. Important Terminology

*Workload identity* means the authenticated identity of a running service. *Orchestration* means automated placement and configuration management. *Network policy* means rules controlling workload reachability.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What does workload scheduling prove?
2. Which record proves producer authorization?
3. Why separate platform identity from NF identity?

## 18. Knowledge Check

1. Scheduled workload equals authorized operation? **No.**
2. Platform policy replaces producer authorization? **No.**
3. Should secrets be collected for inventory? **No.**

## 19. Summary

Cloud platforms host network functions; they do not replace NF decisions. Map identity, configuration, reachability, and service outcomes separately.