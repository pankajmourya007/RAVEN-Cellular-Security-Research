# Lesson 04: Synthetic Incident Timelines

## 1. Learning Objectives

Build a timeline from synthetic records with stated correlation keys, clock basis, gaps, and alternative explanations.

## 2. Introduction

A fictional incident timeline links a radio event, an AMF outcome, a session denial, and a configuration change. The timeline supports sequencing; it does not by itself prove causation or intent.

## 3. Technical Background

Incident timelines order observations from multiple functions. Each entry requires source, timestamp basis, procedure reference, and completeness. Correlation across operators or functions requires explicit keys and export intervals.

## 4. Architecture and Internal Working

The analyst inventories records, normalizes timestamps, links shared references, marks missing intervals unknown, compares maintenance and change records, then writes scoped conclusions.

## 5. Architecture Diagram

```mermaid
flowchart LR
  RAN[RAN record] --> TL[Synthetic timeline]
  AMF[AMF record] --> TL
  SMF[SMF record] --> TL
  CFG[Change record] --> TL
  TL --> ALT[Alternative explanations]
  TL --> LIM[Scoped conclusions]
```

## 6. Protocols and Interfaces Involved

NAS, RRC, NGAP, PFCP, GTP-U, SBI, SIP/IMS, roaming, and management records may contribute. Each entry names its source function and interface.

## 7. Security Mechanisms

Clock synchronization, log integrity, access control, minimization, and protected storage support timeline reliability.

## 8. Attack Surface Analysis

| Timeline element | Required field | Limit |
| --- | --- | --- |
| Event | Source and outcome | Function-specific |
| Timestamp | Clock source and basis | Skew possible |
| Correlation | Shared reference | Identifier reuse possible |
| Gap | Missing record marked unknown | No causal inference |

## 9. Threat Model

An incorrect timeline can misattribute cause. Mitigation is provenance, complete coverage statements, and alternative explanations such as maintenance or configuration change.

## 10. Documented Vulnerabilities and Research

A timeline is investigative evidence, not a vulnerability record. Basin et al. does not validate incident timelines or attribution.

## 11. Red Team Research Perspective

Separate observation, correlation, interpretation, and conclusion. Record every gap and competing explanation.

## 12. Detection and Defensive Controls

Operators preserve synchronized logs, change records, and export metadata to support later reconstruction.

## 13. Research Exercise

**Objective.** Build a synthetic timeline from four records. Use RESEARCH-METHODOLOGY.md section 5.

| Sequence | Record |
| --- | --- |
| T1 | Radio access established |
| T2 | AMF registration accepted |
| T3 | SMF session denied by policy |
| T4 | Approved policy change recorded |

State which conclusions are established, correlated, or unknown.

## 14. Example Scenarios

If the policy change precedes denials and rollback restores service, report temporal correlation with change evidence. Do not claim hostile causation.

## 15. Important Terminology

*Timeline* means an ordered set of sourced observations. *Correlation key* means a shared reference linking records. *Alternative explanation* means a competing cause considered during analysis.

## 16. Research References

- National Institute of Standards and Technology (NIST), SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*. [Publication record](https://csrc.nist.gov/pubs/sp/800/86/final)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. What makes a timeline reliable?
2. How are gaps reported?
3. Why is sequence not causation?

## 18. Knowledge Check

1. Timeline proves intent? **No.**
2. Missing record may be filled by assumption? **No.**
3. Clock basis matters? **Yes.**

## 19. Summary

Synthetic timelines combine sourced observations with explicit gaps and alternatives. Sequence supports investigation; it does not prove cause.