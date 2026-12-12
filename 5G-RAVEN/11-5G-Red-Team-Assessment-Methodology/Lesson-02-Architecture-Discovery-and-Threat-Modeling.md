# Lesson 02: Architecture Discovery and Threat Modeling

## 1. Learning Objectives

Discover architecture from authorized documents and records. Build falsifiable threat models by boundary and decision maker.

## 2. Introduction

A fictional operator provides diagrams that omit a management interface. Discovery must reconcile diagrams with inventories and configuration evidence before modeling.

## 3. Technical Background

Architecture discovery identifies functions, interfaces, trust relationships, data classes, versions, and owners. Threat modeling states asset, actor position, prerequisites, property, evidence, and falsifying observation.

## 4. Architecture and Internal Working

The assessor inventories functions and interfaces, assigns decision owners, states properties by cohort, and lists records that would support or weaken each model. Missing components remain unknown.

## 5. Architecture Diagram

```mermaid
flowchart LR
  DOC[Authorized architecture documents] --> INV[Function and interface inventory]
  INV --> TM[Boundary threat models]
  TM --> EV[Evidence plan]
  EV --> F[Falsifying observations]
```

## 6. Protocols and Interfaces Involved

Typical interfaces include NR, RRC, NAS, N2, N3, N4, SBI, IMS/SIP, roaming, management, and platform APIs. Each requires its own decision record.

## 7. Security Mechanisms

Inventory accuracy, version control, access control, and change records support trustworthy modeling. Diagrams alone do not prove runtime behavior.

## 8. Attack Surface Analysis

| Discovery item | Question | Evidence |
| --- | --- | --- |
| Function | What decision does it own? | Architecture record |
| Interface | Who are the peers? | Interface inventory |
| Data class | What is processed? | Data-flow record |
| Version | Which release applies? | Configuration export |

## 9. Threat Model

A model that cannot be falsified by records is speculation. Actor position must be tied to reachable interfaces and prerequisites.

## 10. Documented Vulnerabilities and Research

Architecture discovery does not establish vulnerabilities. Basin et al. remains an academically demonstrated formal result for its model.

## 11. Red Team Research Perspective

Reconcile diagrams, inventories, and effective configuration. Record discrepancies as findings about documentation completeness, not automatically as security defects.

## 12. Detection and Defensive Controls

Operators maintain authoritative inventories, review changes, monitor unexpected interfaces, and update models after deployment changes.

## 13. Research Exercise

**Objective.** Build three boundary models from synthetic inventory rows. Use `ATTACK-SURFACE-MAP.md`.

For each row, write asset, decision maker, actor position, prerequisite, property, evidence, and falsifying observation.

## 14. Example Scenarios

If an interface appears in configuration but not diagrams, record an inventory discrepancy and request ownership evidence. Do not assume it is exposed or vulnerable.

## 15. Important Terminology

*Discovery* means identifying functions, interfaces, and owners. *Threat model* means a falsifiable statement of asset, actor, prerequisites, and evidence. *Falsifying observation* means evidence that weakens the model.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-30 Rev. 1, *Guide for Conducting Risk Assessments*, September 2012. [Publication record](https://csrc.nist.gov/pubs/sp/800/30/r1/final)

## 17. Technical Interview Questions

1. What belongs in architecture discovery?
2. How is a threat model made falsifiable?
3. What does a diagram discrepancy prove?

## 18. Knowledge Check

1. Diagram equals runtime? **No.**
2. Actor position proves exploitability? **No.**
3. Missing inventory item is unknown? **Yes.**

## 19. Summary

Discovery establishes boundaries and owners. Threat models become useful only when evidence can weaken them.