# Lesson 02: Registration, IMS, and Network Function Logs

## 1. Learning Objectives

Interpret AMF registration logs, IMS/SIP logs, and NF decision logs by source and outcome. Avoid subscriber identification beyond the record.

## 2. Introduction

A fictional case contains an AMF registration outcome, an IMS registration result, and an SBI producer denial. Each log proves a different decision at a different layer.

## 3. Technical Background

The AMF records registration and mobility outcomes. IMS functions record SIP registration and session signaling. Producers record operation allow or deny decisions. Network-function logs are function-specific and require provenance.

## 4. Architecture and Internal Working

Each function writes its own outcome with timestamp, procedure or operation reference, and result. Investigators correlate records only with stated keys and intervals. A SIP result does not prove NAS registration, and an AMF outcome does not prove IMS authorization.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> RAN[RAN] <--> AMF[AMF registration log]
  UE <--> IMS[IMS SIP log]
  C[Consumer NF] <--> P[Producer decision log]
  AMF --> CORR[Scoped correlation]
  IMS --> CORR
  P --> CORR
```

## 6. Protocols and Interfaces Involved

NAS, SIP, HTTP/2 SBI, TLS, Diameter, and related interfaces generate logs. Each log names its function, interface, operation, and outcome.

## 7. Security Mechanisms

Access control, log integrity, time synchronization, minimization, redaction, and retention protect evidence. Secrets, tokens, and unnecessary subscriber identifiers are excluded.

## 8. Attack Surface Analysis

| Log source | Decision proved | Limit |
| --- | --- | --- |
| AMF | Registration outcome | Does not prove IMS service |
| IMS | SIP registration/session stage | Does not prove NAS outcome |
| Producer | Operation allow or deny | Does not prove subscriber identity beyond authorized reference |
| AUSF/UDM | Authentication support outcome | Does not prove session success |

## 9. Threat Model

Unauthorized log access can expose subscriber metadata. Prerequisites include log-system access. Impact depends on retained fields and access controls.

## 10. Documented Vulnerabilities and Research

Log schemas and retention vary by vendor and deployment. Basin et al. does not validate log completeness or interpretation.

## 11. Red Team Research Perspective

Record function, schema version, export interval, timestamp basis, correlation keys, and missing fields. Use synthetic identities only.

## 12. Detection and Defensive Controls

Operators protect log pipelines, synchronize clocks, audit access, and alert on bulk export or tampering indicators.

## 13. Research Exercise

**Objective.** Classify three synthetic log outcomes. Use TS 33.501 and RESEARCH-METHODOLOGY.md.

| Log outcome | Supported conclusion |
| --- | --- |
| AMF registration accepted | NAS registration stage |
| SIP registration accepted | IMS stage |
| Producer denied export | SBI authorization stage |

State which end-to-end conclusion remains unsupported.

## 14. Example Scenarios

If AMF and IMS records correlate by an approved case reference, report both stages. Do not infer call content, exact location, or person identity.

## 15. Important Terminology

*Registration log* means a record of access or service registration outcome. *IMS log* means an IP Multimedia Subsystem record. *Provenance* means origin, completeness, and version of a log export.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*. [Publication record](https://csrc.nist.gov/pubs/sp/800/86/final)

## 17. Technical Interview Questions

1. What does an AMF log prove?
2. Why cannot SIP evidence prove NAS registration?
3. What provenance fields are required?

## 18. Knowledge Check

1. AMF success proves IMS success? **No.**
2. Producer denial proves identity theft? **No.**
3. Logs require integrity controls? **Yes.**

## 19. Summary

Function logs prove their own recorded decisions. Correlation requires keys, intervals, provenance, and explicit limits.