# Lesson 04: Controlled Validation and Limitations

## 1. Learning Objectives

Validate a claim only within written authorization and safety limits. Record coverage gaps, unknown outcomes, and evidence grade.

## 2. Introduction

A fictional assessment has synthetic records but no permission to test a running implementation. The correct result is a scoped paper observation with an explicit limitation. Controlled validation never expands the charter by implication.

## 3. Technical Background

Validation checks a stated property against an identified system, version, and configuration. It requires authorization, isolation or service safeguards, predefined success and stop conditions, and protected evidence handling. A simulator or mock record does not prove deployed behavior.

## 4. Architecture and Internal Working

The assessor confirms scope and environment, records expected and observed outcomes, preserves provenance, notes deviations, and stops at predefined thresholds. Missing records remain unknown.

## 5. Architecture Diagram

```mermaid
flowchart LR
  S[Written authorization] --> P[Predefined property]
  P --> V[Controlled validation]
  V --> O{Within scope and safe?}
  O -->|Yes| E[Record outcome]
  O -->|No| STOP[Stop and escalate]
  E --> G[Grade and limitations]
```

## 6. Protocols and Interfaces Involved

Validation may concern NAS, RRC, NGAP, PFCP, GTP-U, SBI, IMS, roaming, management, or platform interfaces. Each interface requires its own authorization and outcome record.

## 7. Security Mechanisms

Isolation, least-privilege access, synthetic data, rate and time limits, emergency contacts, rollback planning, and audit logging protect service continuity and evidence integrity.

## 8. Attack Surface Analysis

| Validation element | Question | Evidence |
| --- | --- | --- |
| Authorization | Is this system and activity in scope? | Charter |
| Environment | Which version and configuration? | Version record |
| Outcome | Did the property hold? | Observation record |
| Limitations | What was not covered? | Coverage statement |

## 9. Threat Model

Uncontrolled validation can disrupt service, expose subscriber data, or create false confidence. Prerequisites for harm include vague scope, production access, or missing stop conditions.

## 10. Documented Vulnerabilities and Research

Basin et al. is academically demonstrated formal analysis. It does not validate a deployed product. A controlled validation finding requires identified versions and scoped evidence.

## 11. Red Team Research Perspective

Write expected, observed, unknown, and deviation before interpretation. Do not convert absence of evidence into a specific failure mode.

## 12. Detection and Defensive Controls

Operators require change approval, monitoring during validation, rollback criteria, and post-activity review. Assessors report incidents and scope breaches immediately.

## 13. Research Exercise

**Objective.** Build a validation plan for a synthetic API policy claim. Use NIST SP 800-115 and RESEARCH-METHODOLOGY.md.

Required fields: property, scope, exclusions, environment, version, cohort, expected outcome, stop conditions, evidence handling, limitations, and grade. Do not contact real systems.

## 14. Example Scenarios

If only mock records are available, grade the result as a synthetic policy observation. State that implementation behavior remains unvalidated.

## 15. Important Terminology

*Controlled validation* means authorized checking under predefined safeguards. *Coverage* means systems, versions, intervals, and record types examined. *Deviation* means a recorded departure from the plan.

## 16. Research References

- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What must exist before validation begins?
2. How are unknown outcomes reported?
3. When must validation stop?

## 18. Knowledge Check

1. Mock evidence proves production behavior? **No.**
2. Absence proves a specific failure? **No.**
3. Stop conditions are optional? **No.**

## 19. Summary

Controlled validation is bounded by authorization, version, safeguards, and predefined outcomes. Limitations travel with the finding.