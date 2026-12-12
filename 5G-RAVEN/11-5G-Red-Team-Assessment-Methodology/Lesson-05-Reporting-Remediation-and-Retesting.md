# Lesson 05: Reporting, Remediation, and Retesting

## 1. Learning Objectives

Write a scoped technical report with observations, interpretation, impact limits, remediation, and retest criteria. Distinguish closure from verification.

## 2. Introduction

A fictional operator closes a ticket after a policy change. Service behavior improves, but no fresh evidence is collected. The report must not claim remediation.

## 3. Technical Background

Technical reporting connects objective, scope, evidence, observations, interpretation, impact, limitations, remediation, and retest criteria. Remediation changes the affected system or configuration. Retesting produces fresh evidence under the original scope.

## 4. Architecture and Internal Working

The assessor summarizes evidence by boundary and decision, grades each claim, states unvalidated impact explicitly, assigns remediation to an owner, and defines the evidence required for closure.

## 5. Architecture Diagram

```mermaid
flowchart LR
  E[Scoped evidence] --> O[Observations]
  O --> I[Interpretation and grade]
  I --> R[Remediation]
  R --> T[Fresh retest evidence]
  T --> C{Criteria met?}
  C -->|Yes| V[Verified closure]
  C -->|No| OPEN[Remain open]
```

## 6. Protocols and Interfaces Involved

Findings may concern NAS, RRC, NGAP, PFCP, GTP-U, SBI, IMS, roaming, management, identity, or platform interfaces. Each finding names its interface and evidence class.

## 7. Security Mechanisms

Least-privilege remediation, configuration control, key and certificate lifecycle updates, monitoring, and audit review support verified closure. Sensitive values remain out of reports.

## 8. Attack Surface Analysis

| Report element | Required content | Common error |
| --- | --- | --- |
| Objective | Security property and scope | Generic “5G tested” |
| Evidence | Source, version, provenance | Unlinked screenshots or claims |
| Impact | Evidence-supported effect | Unvalidated worst case presented as fact |
| Remediation | Owner and action | Ticket closure as proof |
| Retest | Fresh evidence criteria | No verification |

## 9. Threat Model

Overstated reports can misdirect resources; understated confirmed findings can delay patching. Evidence grading controls both risks.

## 10. Documented Vulnerabilities and Research

Vendor-reported, academically demonstrated, potential, theoretical, and confirmed claims retain separate grades. Basin et al. must not be relabeled as product evidence.

## 11. Red Team Research Perspective

State what was examined, what was excluded, what remains unknown, and what evidence would change the grade. Include limitations in the executive summary.

## 12. Detection and Defensive Controls

Operators track findings by owner, monitor remediation, preserve evidence, and retest after changes. Recurring themes are reviewed for systemic controls.

## 13. Research Exercise

**Objective.** Draft a one-page synthetic report. Use RESEARCH-METHODOLOGY.md section 10.

Synthetic facts: producer denied a mock export operation; certificate inventory lacks a renewal owner; log sample contains a token string. Required sections: objective, scope, evidence, observations, interpretation, limitations, remediation, and retest criteria. Do not claim production exposure.

## 14. Example Scenarios

If the producer later supplies a corrected policy and fresh decision records show denial of export with redacted logs, close only the scoped policy and logging observations. Certificate ownership requires its own inventory evidence.

## 15. Important Terminology

*Finding* means an interpretation of evidence against a requirement. *Remediation* means corrective action. *Retest* means fresh verification evidence. *Verified closure* means criteria were met with evidence.

## 16. Research References

- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What distinguishes verified closure from ticket closure?
2. Which elements belong in every finding?
3. How should unvalidated impact be described?

## 18. Knowledge Check

1. Closed ticket proves remediation? **No.**
2. Impact may exceed evidence? **No.**
3. Retest requires fresh evidence? **Yes.**

## 19. Summary

Reports preserve scope, evidence, grade, limitations, remediation, and retest criteria. Closure requires fresh verification, not correspondence.