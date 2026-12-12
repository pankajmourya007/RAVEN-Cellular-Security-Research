# Lesson 06: Defensive Indicator Mapping

## 1. Learning Objectives

Map each threat surface to observable indicators, evidence quality, and a defensive response. Avoid treating indicators as proof.

## 2. Introduction

A security operations team receives alerts from radio, core, API, roaming, and account systems. Mapping each alert to its boundary and evidence class prevents false attribution.

## 3. Technical Background

An indicator is an observable pattern that may support investigation. It is not a confirmed attack. Useful indicators name the interface, decision maker, time window, cohort, and baseline. Correlated records increase confidence but still require interpretation.

## 4. Architecture and Internal Working

Telemetry flows from network functions, RAN components, partner interfaces, management systems, and subscription processes into monitoring. Analysts normalize records, check provenance, compare baselines, and escalate scoped cases.

## 5. Architecture Diagram

```mermaid
flowchart LR
  SRC[RAN core API partner and account telemetry] --> NORM[Normalize and minimize]
  NORM --> BASE[Compare baseline and changes]
  BASE --> TRIAGE[Boundary-specific triage]
  TRIAGE --> CASE[Scoped case record]
  CASE --> RESP[Defensive response]
```

## 6. Protocols and Interfaces Involved

Indicators may come from NAS, NGAP, PFCP, GTP-U, HTTP/2 SBI, SIP/IMS, Diameter, roaming, management, and subscription systems. Each source proves only its recorded outcome.

## 7. Security Mechanisms

Authenticated peering, authorization, rate limits, logging integrity, time synchronization, and access control make indicators trustworthy. Detection rules require tuning against maintenance and legitimate change.

## 8. Attack Surface Analysis

| Surface | Indicator | What it does not prove | Response |
| --- | --- | --- | --- |
| Registration | Failure rate by stage | Hostile intent | Check AMF, auth, change records |
| SBI authorization | Denial spike | Data exposure | Review consumer and policy |
 | Roaming | Partner outcome anomalies | Local compromise | Correlate home and visited records |
| Account process | Replacement velocity | Takeover | Review verification evidence |
| Forwarding | Session without packets | UPF fault alone | Check rules and export coverage |

## 9. Threat Model

Misleading indicators can cause false attribution or missed isolation. Prerequisites for a valid case include provenance, complete coverage, and a falsifiable hypothesis.

## 10. Documented Vulnerabilities and Research

Detection research and incident reports are context-specific. Basin et al. does not validate operational detection rules. A confirmed incident still requires scoped evidence and grading.

## 11. Red Team Research Perspective

For synthetic exercises, record source, timestamp, cohort, baseline, missing fields, and alternative explanations. Preserve unknown outcomes.

## 12. Detection and Defensive Controls

Triage by boundary, verify telemetry integrity, compare maintenance windows, and escalate to the accountable function owner. Tune rules using confirmed cases and false-positive review.

## 13. Research Exercise

**Objective.** Map three synthetic alerts. Use ATTACK-SURFACE-MAP.md and RESEARCH-METHODOLOGY.md.

| Alert | Indicator limit |
| --- | --- |
| NAS failures increased | Cause unknown |
| Producer denials increased | Policy or consumer version unknown |
| Partner assertion volume increased | Local acceptance unknown |

Assign each alert a boundary, owner, next evidence request, and grade.

## 14. Example Scenarios

If NAS failures follow an approved change and rollback restores service, report temporal correlation with change evidence. Do not report a confirmed attack.

## 15. Important Terminology

*Indicator* means an observable pattern used for triage. *Baseline* means expected behavior for a defined cohort and interval. *Triage* means initial classification and routing.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. Why is an indicator not proof?
2. What fields make an alert triageable?
3. How should change records affect attribution?

## 18. Knowledge Check

1. Alert spike equals confirmed attack? **No.**
2. Denial spike proves data exposure? **No.**
3. Receipt proves partner acceptance? **No.**

## 19. Summary

Map indicators to boundaries, owners, evidence classes, and next checks. Preserve unknowns and alternative explanations.