# Lesson 05: Attack Surface Map and Evidence Model

## 1. Learning Objectives

Use `ATTACK-SURFACE-MAP.md` to scope a claim. Record boundary, decision, evidence class, provenance, and grade for every finding.

## 2. Introduction

Three fictional reports arrive together: radio failures, an SBI operation denial, and a roaming rejection. The course map assigns each report to a different boundary and evidence class. Without that step, the reports appear to describe one incident.

## 3. Technical Background

An attack-surface map inventories where security decisions occur. For each surface it names the trust boundary, the decision maker, and the record class that can support a finding. RESEARCH-METHODOLOGY.md defines evidence grades and correlation rules.

## 4. Architecture and Internal Working

The researcher selects the boundary, states a checkable property, identifies the decision maker, inventories available records, checks provenance and coverage, then grades the interpretation. A missing record class makes the affected outcome unknown.

## 5. Architecture Diagram

```mermaid
flowchart LR
  M[ATTACK-SURFACE-MAP.md] --> B[Boundary and decision maker]
  B --> P[Checkable property]
  P --> E[Evidence inventory]
  E --> C[Provenance and coverage check]
  C --> G[Graded finding]
```

## 6. Protocols and Interfaces Involved

The map spans NAS, RRC, NGAP, PFCP, GTP-U, SBIs, IMS/SIP, Diameter, roaming, management, and platform interfaces. Each lesson names its interface; the map prevents transferring evidence across boundaries.

## 7. Security Mechanisms

Evidence integrity depends on authorized collection, minimization, timestamps, access control, and retention. Log integrity supports review but does not prove that a recorded interpretation is correct.

## 8. Attack Surface Analysis

| Map surface | Decision | Required evidence class |
| --- | --- | --- |
| Radio access | Registration origin handling | AMF outcomes per attempt |
| NAS | Registration acceptance | NAS records linked to authentication outcome |
| N2/N3 | Association and forwarding | NGAP history; UPF records against installed rules |
| Core SBI | Producer operation permission | Producer decision with operation and identity reference |
| Management | Configuration authorization | Change records against approved tickets |

## 9. Threat Model

The research risk is boundary confusion: using radio evidence for an AMF claim, discovery for authorization, or a change ticket for effective configuration. The map mitigates this by assigning each claim an evidence class before collection.

## 10. Documented Vulnerabilities and Research

The map is an inventory, not a vulnerability list. Basin et al. is graded academic formal analysis. A confirmed product claim still requires an identified product, version, and authoritative record.

## 11. Red Team Research Perspective

For every report, write: boundary, decision maker, property, cohort, evidence class, provenance, gaps, grade, and limitations. Preserve unknowns in the final report.

## 12. Detection and Defensive Controls

Operators maintain the map as an authoritative inventory, review it after architectural changes, and monitor each surface with its own decision records. Divergence between intended and observed surfaces triggers review.

## 13. Research Exercise

**Objective.** Scope three synthetic reports using the map. Use `ATTACK-SURFACE-MAP.md` and RESEARCH-METHODOLOGY.md.

| Report | Boundary | Missing evidence |
| --- | --- | --- |
| Cell failures rose | Radio access | AMF registration outcomes |
| Producer denied operation | Core SBI | Runtime configuration version |
| Roaming registration rejected | Home/visited trust | Correlated home and visited outcomes |

Assign each report a property, evidence class, and grade. Do not merge them into one incident.

## 14. Example Scenarios

If radio failures have AMF records showing unchanged outcomes, the supported finding is limited to the radio surface. If the producer denial has a complete decision record, grade the authorization observation scoped to that operation and version.

## 15. Important Terminology

*Evidence class* means the record type appropriate to a surface. *Provenance* means origin, completeness, and version of a record. *Coverage gap* means a missing interval, system, or record type.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. How does the map prevent boundary confusion?
2. What must every graded finding record?
3. Why is the map not a vulnerability list?

## 18. Knowledge Check

1. Does a surface entry prove a vulnerability? **No.**
2. Can discovery evidence prove authorization? **No.**
3. What is recorded when coverage is missing? **Unknown.**

## 19. Summary

The map assigns each claim a boundary, decision maker, and evidence class. Graded findings preserve provenance, gaps, and scope.