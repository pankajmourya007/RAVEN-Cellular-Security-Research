# Lesson 03: Packet Captures and Timestamp Correlation

## 1. Learning Objectives

Interpret offline packet captures by collection point and timestamp basis. Correlate captures with logs without overstating causality.

## 2. Introduction

A fictional offline capture shows packets at one point, while a function log records a denial seconds later. Correlation may support a timeline, but it does not prove that the packets caused the denial.

## 3. Technical Background

A packet capture records packets observed at a collection point. Timestamps depend on the capture clock. Logs depend on their own clocks. Clock skew, missing packets, encryption, and sampling can limit interpretation.

## 4. Architecture and Internal Working

The analyst records collection point, interface, capture interval, clock source, filters, completeness, hashes, and correlation keys. Payload interpretation is limited to authorized synthetic or approved offline material.

## 5. Architecture Diagram

```mermaid
flowchart LR
  CAP[Offline packet capture] --> NORM[Normalize timestamps]
  LOG[Function logs] --> NORM
  NORM --> KEYS[Procedure and session references]
  KEYS --> TL[Scoped timeline]
  TL --> LIM[Limits and unknowns]
```

## 6. Protocols and Interfaces Involved

Captures may contain NAS-carried data, NGAP, PFCP, GTP-U, HTTP/2, TLS, SIP, Diameter, or RTP as represented at the collection point. Encrypted or encapsulated content may not be directly interpretable.

## 7. Security Mechanisms

Authorized collection, minimization, hashing, protected storage, access control, and retention protect captures. A hash proves file identity against a recorded digest, not truth of content.

## 8. Attack Surface Analysis

| Evidence limit | Analytical risk | Mitigation |
| --- | --- | --- |
| Collection point | Missing unseen segments | State capture location |
| Clock skew | Incorrect ordering | Record clock source and offset |
| Encryption | Payload not interpretable | Use outcome records |
| Sampling or loss | Incomplete sequence | Record completeness |

## 9. Threat Model

Unauthorized capture can expose communications metadata or content. Prerequisites include collection access. Course work uses synthetic, offline, or explicitly authorized captures only.

## 10. Documented Vulnerabilities and Research

Capture analysis does not establish a vulnerability by itself. Basin et al. is formal analysis, not packet evidence.

## 11. Red Team Research Perspective

State collection point, interval, clock basis, filters, completeness, hash, correlation keys, and unknowns before drawing conclusions.

## 12. Detection and Defensive Controls

Operators synchronize clocks, protect capture systems, audit access, and retain only authorized minimized artifacts.

## 13. Research Exercise

**Objective.** Build a synthetic timeline. Use RESEARCH-METHODOLOGY.md section 5.

| Time basis | Observation |
| --- | --- |
| Capture clock T0 | Packet observed at stated point |
| AMF log T0+2s | Registration outcome recorded |
| UPF export missing | Forwarding unknown |

Write which sequence is established and which causal claim remains unsupported.

## 14. Example Scenarios

If clocks are synchronized and both records share a procedure reference, report a correlated timeline. Do not claim packet causation without decision evidence.

## 15. Important Terminology

*Collection point* means where packets were observed. *Clock skew* means offset between time sources. *Correlation key* means a shared reference linking records.

## 16. Research References

- National Institute of Standards and Technology (NIST), SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*. [Publication record](https://csrc.nist.gov/pubs/sp/800/86/final)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. What does a capture timestamp prove?
2. Why is clock source important?
3. What does a hash prove?

## 18. Knowledge Check

1. Capture proves function decision? **No.**
2. Hash proves content truth? **No.**
3. Missing packets may affect sequence? **Yes.**

## 19. Summary

Packet captures prove observed packets at a stated point and time. Timelines require clock discipline, correlation keys, provenance, and explicit gaps.