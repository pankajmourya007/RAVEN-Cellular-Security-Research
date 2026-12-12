# Lesson 06: Fictional API Assessment Exercises

## 1. Learning Objectives

Conduct a paper-only SBA policy review. Produce a scoped finding with evidence grade and remediation.

## 2. Introduction

A fictional operator supplies a policy matrix, synthetic certificate inventory, and mock decision records. The assessor evaluates discovery, authentication, and authorization without contacting any API.

## 3. Technical Background

SBA security separates NRF discovery, transport peer authentication, token or role context, and producer operation authorization. TS 29.500 and TS 33.501 provide the standards context. Written authorization defines the scope and exclusions.

## 4. Architecture and Internal Working

The assessor compares intended policy with supplied mock outcomes. Each result is labeled by stage. Missing runtime evidence is recorded as a limitation. No requests are sent and no credentials are used.

## 5. Architecture Diagram

```mermaid
flowchart LR
  S[Written scope] --> P[Policy matrix]
  P --> D[Synthetic decision records]
  D --> A[Stage-by-stage analysis]
  A --> F[Scoped finding]
  F --> R[Remediation and retest criteria]
```

## 6. Protocols and Interfaces Involved

Applicable interfaces may use HTTP/2, TLS, OAuth 2.0 mechanisms, and JWT claims under the specified profile. This exercise reviews records only.

## 7. Security Mechanisms

Least-privilege authorization, certificate lifecycle ownership, token validation, schema checks, rate limits, and minimized audit logging are evaluated against the fictional policy.

## 8. Attack Surface Analysis

| Area | Synthetic evidence | Limitation |
| --- | --- | --- |
| Discovery | Policy matrix | Does not prove runtime behavior |
| Peer identity | Certificate inventory | No private keys reviewed |
| Authorization | Mock allow or deny record | Not a product test |
| Logging | Redacted sample fields | No subscriber data |

## 9. Threat Model

The hypothetical risk is excessive permission through a policy error. Prerequisites include an overbroad rule. Impact is unvalidated without an authorized implementation assessment.

## 10. Documented Vulnerabilities and Research

This fictional exercise is not a CVE or vendor finding. Basin et al. analyzed 5G AKA formally; their result does not prove SBA API behavior.

## 11. Red Team Research Perspective

State objective, scope, exclusions, evidence provenance, cohort, grade, limitations, and retest criteria. Separate policy observations from implementation claims.

## 12. Detection and Defensive Controls

Recommend operation-level least privilege, certificate renewal ownership, token validation, schema enforcement, monitoring of denials, and periodic policy review.

## 13. Research Exercise

**Objective.** Produce a one-page fictional assessment. Use TS 29.500 and TS 33.501.

Synthetic policy: `consumer-lab.invalid` may discover `status-lab.invalid` and read its status operation. A mock record denies `subscriber-export`. A certificate inventory has no renewal owner. A sample log contains a full synthetic token string.

Deliver: policy matrix, lifecycle gap, logging correction, scoped conclusion, and retest criteria. Do not use real endpoints or credentials.

## 14. Example Scenarios

The correct report states that the fictional policy denies export, renewal ownership is missing, and token logging violates minimization. It does not claim subscriber-data exposure or a product vulnerability.

## 15. Important Terminology

*Policy matrix* means a table of permitted consumer-service-operation relationships. *Retest criteria* means evidence required to verify remediation. *Scoped finding* means a conclusion limited to supplied evidence.

## 16. Research References

- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What makes a finding implementation-grade?
2. Why is a missing renewal owner a lifecycle finding?
3. How should token logging be corrected?

## 18. Knowledge Check

1. Does a mock denial prove product security? **No.**
2. Does discovery authorize export? **No.**
3. Should tokens be logged? **No.**

## 19. Summary

A fictional API assessment evaluates policy alignment and evidence limits. It produces scoped observations, not production vulnerability claims.