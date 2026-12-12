# Lesson 06: Protocol Research and Offline Evidence

## 1. Learning Objectives

Design an offline protocol study with a stated property, cohort, and evidence limits. Distinguish observation, inference, and unverified claim.

## 2. Introduction

A fictional research team receives an offline packet capture and three network-function logs. The capture shows transport activity but not application decisions. The team must state what the combined evidence can prove and what remains unknown.

## 3. Technical Background

Offline evidence includes packet captures, exported logs, configuration snapshots, and published research. A capture proves packets observed at a collection point and time. A log proves what a function recorded. Neither proves intent. Correlation requires stated keys, provenance, and completeness.

## 4. Architecture and Internal Working

The researcher states the security property first, defines the cohort, inventories evidence, checks coverage, then interprets each record against its interface and decision maker. Missing intervals are recorded as unknown. The final claim is graded using RESEARCH-METHODOLOGY.md.

## 5. Architecture Diagram

```mermaid
flowchart LR
  P[Checkable property] --> C[Cohort and exclusions]
  C --> E[Offline evidence inventory]
  E --> Q[Coverage and provenance check]
  Q --> A[Interpretation by decision]
  A --> G[Evidence grade and limits]
```

## 6. Protocols and Interfaces Involved

Evidence may include NAS, NGAP, PFCP, GTP-U, HTTP/2, TLS, SIP, Diameter, and RTP records. The researcher names the protocol and interface for every observation. A packet capture at one point does not prove processing inside every function.

## 7. Security Mechanisms

Evidence integrity depends on collection authority, minimization, timestamps, hashes where applicable, access control, and retention. Hashing proves that a file matches a recorded digest; it does not prove the file's content is truthful.

## 8. Attack Surface Analysis

| Evidence source | Can prove | Cannot prove alone |
| --- | --- | --- |
| Packet capture | Packets at collection point | Producer authorization decision |
| Function log | Recorded function outcome | Intent or every peer action |
| Configuration snapshot | Stated configuration at export time | Runtime behavior |

## 9. Threat Model

The research risk is overclaiming: treating transport success as authorization, absence of packets as proof of a specific failure, or a simulator result as deployed behavior. Mitigation is explicit coverage and grading.

## 10. Documented Vulnerabilities and Research

Basin et al. provide an academically demonstrated formal analysis of 5G AKA under stated assumptions. Their result is not packet evidence and does not prove a deployed product outcome. CVE and vendor records require identified products and versions.

## 11. Red Team Research Perspective

Write the property, cohort, evidence inventory, correlation keys, gaps, and grade before drafting conclusions. Preserve unknowns in tables and summaries.

## 12. Detection and Defensive Controls

Operators should synchronize time sources, protect logs, record export completeness, and retain decision records by interface and operation. Research exports should minimize subscriber and credential data.

## 13. Research Exercise

**Objective.** Analyze a synthetic evidence table. Use RESEARCH-METHODOLOGY.md sections 2–5.

| Evidence | Coverage note |
| --- | --- |
| Offline capture, 10:00–10:10 | Collection point stated |
| AMF log, 10:00–10:10 | Registration outcomes present |
| UPF log | Export interval unavailable |

State which outcomes are established, unknown, or unsupported. Do not infer forwarding from capture transport alone.

## 14. Example Scenarios

If registration is accepted and UPF coverage is unknown, the report states “registration established; session forwarding unknown.” It does not state that packets were dropped by the UPF.

## 15. Important Terminology

*Provenance* means the recorded origin and completeness of evidence. *Coverage* means the systems, intervals, and record types available. *Correlation* means linking records under stated assumptions.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What can an offline capture prove?
2. Why does a hash not prove content truth?
3. How should missing export intervals be reported?

## 18. Knowledge Check

1. Does a capture prove authorization? **No.**
2. Does missing evidence prove a specific failure? **No.**
3. What must accompany a correlated claim? **Keys, provenance, and gaps.**

## 19. Summary

Offline protocol research is defensible when property, cohort, coverage, provenance, and grade are explicit. Unknowns remain unknowns.