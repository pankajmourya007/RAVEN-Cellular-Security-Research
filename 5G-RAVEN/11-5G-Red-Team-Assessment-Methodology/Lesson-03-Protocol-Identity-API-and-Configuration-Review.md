# Lesson 03: Protocol, Identity, API, and Configuration Review

## 1. Learning Objectives

Review four evidence families without conflating their decisions. Produce scoped observations with limitations.

## 2. Introduction

A fictional assessment includes protocol logs, identity outcomes, API decisions, and configuration exports. Each family answers a different question.

## 3. Technical Background

Protocol review evaluates specified behavior and recorded outcomes. Identity review evaluates SUPI, SUCI, temporary identity, authentication, and equipment identity. API review evaluates discovery, peer authentication, and producer authorization. Configuration review compares intended and effective state.

## 4. Architecture and Internal Working

The assessor states a property for each family, inventories evidence, checks provenance and coverage, then grades the interpretation. Synthetic or offline records are preferred where authorization is limited.

## 5. Architecture Diagram

```mermaid
flowchart LR
  P[Protocol records] --> A[Boundary analysis]
  I[Identity outcomes] --> A
  API[API decisions] --> A
  CFG[Configuration exports] --> A
  A --> G[Graded scoped findings]
```

## 6. Protocols and Interfaces Involved

NAS, RRC, NGAP, PFCP, GTP-U, SBI/HTTP2, TLS, SIP/IMS, Diameter, roaming, and management interfaces may appear. Each record names its endpoint and decision.

## 7. Security Mechanisms

Authentication, authorization, integrity protection, least privilege, certificate lifecycle, and audit logging are assessed per interface. Design documents alone do not prove runtime effectiveness.

## 8. Attack Surface Analysis

| Family | Property example | Primary evidence |
| --- | --- | --- |
| Protocol | Every accepted registration has completed context stage | AMF outcome records |
| Identity | SUCI used where policy requires it | Synthetic procedure records |
| API | Producer denies unauthorized operation | Producer decision |
| Configuration | Effective config matches approved version | Versioned export |

## 9. Threat Model

Cross-family contamination is the main analytical risk: using API discovery for identity, protocol transport for authorization, or a ticket for effective configuration.

## 10. Documented Vulnerabilities and Research

Basin et al. is formal academic evidence for its AKA model. It does not validate API or configuration behavior. Product findings require identified versions and authoritative records.

## 11. Red Team Research Perspective

Keep four evidence tables separate. Record cohort, exclusions, correlation keys, gaps, and grade for each family.

## 12. Detection and Defensive Controls

Operators monitor each family with its own metrics and alert on divergence from approved policy or specification.

## 13. Research Exercise

**Objective.** Classify four synthetic outcomes. Use TS 33.501 and `RESEARCH-METHODOLOGY.md`.

| Outcome | Family |
| --- | --- |
| NAS registration accepted | Protocol |
| SUCI presented | Identity |
| Producer denied export | API |
| Effective config matches ticket | Configuration |

State one limitation for each family.

## 14. Example Scenarios

If protocol and identity stages succeed but API authorization denies export, report each stage separately. Do not describe the result as end-to-end success or failure.

## 15. Important Terminology

*Protocol review* evaluates messages and outcomes. *Identity review* evaluates identifiers and authentication. *API review* evaluates producer decisions. *Configuration review* compares intended and effective state.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. Why separate the four review families?
2. What evidence proves API authorization?
3. What proves effective configuration?

## 18. Knowledge Check

1. SUCI proves API permission? **No.**
2. Config ticket proves API behavior? **No.**
3. Protocol transport proves producer decision? **No.**

## 19. Summary

Protocol, identity, API, and configuration evidence answer different questions. Grade each family independently.