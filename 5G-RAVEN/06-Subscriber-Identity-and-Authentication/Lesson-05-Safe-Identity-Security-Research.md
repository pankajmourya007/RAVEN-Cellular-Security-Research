# Lesson 05: Safe Identity Security Research

## 1. Learning Objectives

Design an authorized, synthetic identity-security study. Record scope, data minimization, evidence grade, and stop conditions.

## 2. Introduction

A fictional assessment sponsor asks whether SUCI is provisioned correctly and whether temporary identifiers are handled according to policy. The study uses synthetic records and design documents, not subscriber identities or live radio activity.

## 3. Technical Background

Identity research evaluates identifier representations, provisioning, temporary-identity handling, access control, retention, and logging. Authorization must precede evidence collection. Research uses synthetic identities and minimized records.

## 4. Architecture and Internal Working

The researcher states a checkable property, defines the cohort, inventories synthetic evidence, verifies coverage, and grades the result. SUCI provisioning evidence proves configuration intent. Procedure records prove recorded outcomes. Neither proves real subscriber behavior.

## 5. Architecture Diagram

```mermaid
flowchart LR
  S[Written scope] --> P[Checkable property]
  P --> SYN[Synthetic evidence]
  SYN --> A[Analysis by identifier type]
  A --> G[Grade and limits]
  G --> R[Scoped report]
```

## 6. Protocols and Interfaces Involved

Applicable evidence may include NAS identity representations, AUSF and UDM outcomes, temporary-identity assignment records, and configuration snapshots. Each record names its interface and identifier type.

## 7. Security Mechanisms

Data minimization, access control, redaction, retention limits, and synthetic identifiers protect subjects and evidence. Authentication secrets are excluded.

## 8. Attack Surface Analysis

| Research area | Safe evidence | Prohibited evidence |
| --- | --- | --- |
| SUCI provisioning | Synthetic configuration record | Real home keys |
| Temporary identity | Synthetic assignment outcome | Real subscriber linkage |
| Access control | Redacted decision record | Credentials or tokens |
| Retention | Policy and export metadata | Full subscriber logs |

## 9. Threat Model

The principal research risk is unauthorized collection or re-identification. Prerequisites for harm include access to real identifiers or excessive logs. Mitigation is scope, minimization, synthetic data, and stop conditions.

## 10. Documented Vulnerabilities and Research

Basin et al. provide formal academic analysis of 5G AKA assumptions. Published identity-privacy research supplies hypotheses and mechanisms. Neither replaces deployment-specific authorized evidence.

## 11. Red Team Research Perspective

Write the property before analysis. Example: “Every synthetic initial-registration record in the cohort uses SUCI where the approved policy requires it.” Record exceptions and unknown coverage.

## 12. Detection and Defensive Controls

Operators monitor SUCI provisioning failures, abnormal identity requests, unauthorized subscription-data access, and excessive retention. Investigations use authorized, minimized records.

## 13. Research Exercise

**Objective.** Build a safe study plan from synthetic records. Use RESEARCH-METHODOLOGY.md sections 1–5.

| Record | Classification |
| --- | --- |
| Synthetic config requires SUCI | Policy evidence |
| Synthetic procedure uses SUCI | Outcome evidence |
| Export interval missing | Coverage gap |

Write scope, exclusions, cohort, correlation keys, grade, and stop condition. Do not add real identifiers.

## 14. Example Scenarios

If the synthetic cohort matches policy but export coverage is incomplete, report a scoped policy observation with a coverage limitation. Do not claim deployed-network compliance.

## 15. Important Terminology

*Data minimization* means collecting only records needed for the stated property. *Stop condition* means a predefined point where work ends or escalates. *Synthetic identity* means a fictional identifier created for training or analysis.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What belongs in written scope before identity research?
2. Why use synthetic identities?
3. How should incomplete coverage be reported?

## 18. Knowledge Check

1. Can identity research proceed without authorization? **No.**
2. Should real SUPI values be collected for training? **No.**
3. Does synthetic compliance prove deployment compliance? **No.**

## 19. Summary

Safe identity research combines authorization, synthetic data, minimization, explicit correlation, and graded conclusions.