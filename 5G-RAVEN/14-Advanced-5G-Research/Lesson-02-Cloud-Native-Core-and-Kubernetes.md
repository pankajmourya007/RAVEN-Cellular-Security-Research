# Lesson 02: Cloud-Native Core and Kubernetes

## 1. Learning Objectives

Separate Kubernetes platform decisions from 5G network-function decisions. Record workload identity, configuration, and NF outcomes independently.

## 2. Introduction

A fictional operator runs core workloads on Kubernetes. A workload restart and an authorization denial occur in the same window. Platform health does not explain the producer decision without NF evidence.

## 3. Technical Background

Kubernetes documentation describes containers as lightweight, decoupled from underlying infrastructure, and portable across environments. In a cloud-native 5G Core, network functions may run as containerized workloads. TS 23.501 still defines NF responsibilities.

## 4. Architecture and Internal Working

An orchestrator schedules workloads and applies configuration. Identity systems authenticate administrators and workloads. Network policies control reachability. Each NF still makes its specified service and authorization decisions.

## 5. Architecture Diagram

```mermaid
flowchart LR
  ADM[Authorized administrators] --> K8S[Kubernetes control plane]
  K8S --> WL1[NF workload]
  K8S --> WL2[Peer NF workload]
  WL1 <-->|SBI where specified| WL2
  MON[Monitoring and audit] <--> K8S
  MON <--> WL1
  MON <--> WL2
```

## 6. Protocols and Interfaces Involved

The Kubernetes API, container runtime interfaces, identity providers, service networking, and 3GPP SBIs may all be present. Exact products and versions are deployment evidence.

## 7. Security Mechanisms

Least-privilege service accounts, image integrity, Pod security controls, network policies, secret protection, audit logging, and patch management are platform controls. They do not replace producer authorization.

## 8. Attack Surface Analysis

| Surface | Question | Evidence |
| --- | --- | --- |
| Workload identity | Which workload is calling? | Identity decision |
| Image provenance | What version is running? | Image record |
| Configuration | What policy is effective? | Versioned export |
| Network policy | Who can reach whom? | Policy record |
| NF service | Was the operation allowed? | Producer decision |

## 9. Threat Model

Excessive workload privilege or misconfigured network policy is a potential weakness. Prerequisites include platform reachability and policy failure. Impact depends on NF authorization and segmentation.

## 10. Documented Vulnerabilities and Research

Containerization alone does not establish a vulnerability. Basin et al. analyzed 5G AKA formally and did not evaluate Kubernetes implementations.

## 11. Red Team Research Perspective

Inventory workload identity, image version, configuration version, namespace or tenancy boundary, network policy, and NF decision separately. Use synthetic exports.

## 12. Detection and Defensive Controls

Monitor privileged workloads, drift, unexpected network flows, image changes, and authorization denials. Alert on divergence between declared and effective state.

## 13. Research Exercise

**Objective.** Classify four synthetic records. Use the Kubernetes overview and TS 23.501.

| Record | Supported conclusion |
| --- | --- |
| Workload scheduled | Platform placement only |
| Network policy allows peer | Reachability intent |
| Image version changed | Configuration provenance |
| Producer denied operation | Authorization decision |

State why scheduling does not prove permission.

## 14. Example Scenarios

If a workload is scheduled and reachable but the producer denies export, the controlling evidence is the producer decision. Platform data explains placement, not authorization.

## 15. Important Terminology

*Container* means a lightweight application package sharing the host operating system. *Workload identity* means the authenticated identity of a running service. *Orchestration* means automated placement and configuration management.

## 16. Research References

- Kubernetes Documentation, *Overview*. [Kubernetes overview](https://kubernetes.io/docs/concepts/overview/)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. What does workload scheduling prove?
2. Which record proves producer authorization?
3. Why separate platform identity from NF identity?

## 18. Knowledge Check

1. Scheduled workload equals authorized operation? **No.**
2. Kubernetes replaces producer authorization? **No.**
3. Image version must be recorded? **Yes.**

## 19. Summary

Kubernetes hosts and manages workloads. Network-function decisions remain separate and require NF-level evidence.