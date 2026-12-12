# Lesson 01: Planning, Authorization, and Rules of Engagement

## 1. Learning Objectives

Write an assessment charter with objective, scope, exclusions, evidence rules, contacts, and stop conditions before collecting evidence.

## 2. Introduction

A fictional sponsor requests testing of “the 5G network.” That phrase authorizes nothing. The charter narrows the work to named functions, data classes, evidence types, and exclusions.

## 3. Technical Background

Telecom assessments affect subscriber service, safety, privacy, and partner obligations. Authorization therefore precedes discovery and evidence collection. NIST SP 800-115 provides general testing guidance; it does not replace operator approval or legal review.

## 4. Architecture and Internal Working

The sponsor states the security property and business objective. The team records in-scope systems and interfaces, excluded systems, permitted evidence, data minimization, communications, approval period, escalation contacts, and stop conditions.

## 5. Architecture Diagram

```mermaid
flowchart LR
  O[Objective and property] --> S[Scope and exclusions]
  S --> ROE[Rules of engagement]
  ROE --> A{Authorized?}
  A -->|Yes| E[Scoped evidence]
  A -->|No| STOP[Stop and escalate]
```

## 6. Protocols and Interfaces Involved

The charter names relevant interfaces, such as NAS, N2, N3, N4, SBI, IMS, roaming, management, and platform systems. Unnamed interfaces are out of scope.

## 7. Security Mechanisms

Written approval, least-privilege access, protected evidence handling, service-continuity safeguards, and audit trails protect the assessment itself.

## 8. Attack Surface Analysis

| Charter element | Purpose | Evidence |
| --- | --- | --- |
| Objective | Defines the property | Signed charter |
| Scope | Bounds systems and data | Inventory reference |
| Exclusions | Prevents unauthorized activity | Exclusion list |
| Stop conditions | Protects service | Escalation record |

## 9. Threat Model

Unauthorized or poorly bounded testing can disrupt service or collect subscriber data. Prerequisites for harm include vague scope or missing approval.

## 10. Documented Vulnerabilities and Research

NIST SP 800-115 is general guidance, not 5G-specific permission. A completed charter authorizes only its stated evidence activities.

## 11. Red Team Research Perspective

Do not rationalize authorization after collection. If scope is ambiguous, stop and obtain clarification. Record sponsor, approver, period, and version.

## 12. Detection and Defensive Controls

Operators require approval workflows, access review, assessment logging, emergency contacts, and post-assessment evidence disposition.

## 13. Research Exercise

**Objective.** Draft a one-page fictional charter. Use SP 800-115 and RESEARCH-METHODOLOGY.md section 1.

Required fields: objective, property, in-scope functions/interfaces, exclusions, data classes, permitted evidence, minimization, contacts, period, stop conditions. Mark unknowns unknown.

## 14. Example Scenarios

If a requested interface is not named, treat it as excluded. If evidence would require subscriber identifiers, redesign the study with synthetic records or stop.

## 15. Important Terminology

*Authorization* means written permission for stated work. *Scope* means systems, data, and activities included. *Rules of engagement* means permitted conduct and stop conditions.

## 16. Research References

- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. What makes authorization valid for an assessment?
2. Why must exclusions be explicit?
3. What triggers a stop?

## 18. Knowledge Check

1. “Test 5G” is sufficient scope? **No.**
2. Authorization may follow collection? **No.**
3. Unnamed interface is in scope? **No.**

## 19. Summary

Planning converts a request into a bounded, authorized study. No charter, no evidence collection.