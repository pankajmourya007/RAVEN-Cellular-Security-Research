# Lesson 05: RAN Management and Orchestration Security

## 1. Learning Objectives

Separate RAN service decisions from management and orchestration authority. Use versioned configuration and audit evidence for findings.

## 2. Introduction

A fictional operator pushes a RAN configuration change. Radio failures increase afterward. The investigator must compare intended configuration, effective configuration, and service outcomes before assigning cause.

## 3. Technical Background

RAN management systems provision, configure, monitor, and maintain radio components. Orchestration coordinates deployment across sites and compute resources. Management-plane compromise or error can affect many cells, so administrative authority requires strong separation and audit.

## 4. Architecture and Internal Working

Authorized operations submit a versioned change. Management systems apply it to target components. Each component records effective configuration and operational outcome. Monitoring compares intended and effective state. A ticket proves intent, not effective state.

## 5. Architecture Diagram

```mermaid
flowchart LR
  OPS[Authorized operations] -->|Versioned change| MGMT[RAN management and orchestration]
  MGMT --> RAN[RAN components]
  RAN -->|Configuration and health records| MGMT
  MGMT --> AUD[Audit and monitoring]
```

## 6. Protocols and Interfaces Involved

Management interfaces vary by supplier and architecture and may include 3GPP management models, O-RAN management interfaces, or vendor systems. This lesson evaluates authority and evidence conceptually and provides no administrative procedure.

## 7. Security Mechanisms

Authenticated administration, least privilege, separation of duties, signed or integrity-protected configuration where applicable, approval records, rollback, and audit logging are core controls.

## 8. Attack Surface Analysis

| Surface | Question | Evidence |
| --- | --- | --- |
| Management access | Who can change RAN components? | Authorization and audit records |
| Configuration | What is effective? | Versioned export |
| Orchestration | Which sites were targeted? | Deployment record |
| Service outcome | Did radio behavior change? | RRC and registration outcomes |

## 9. Threat Model

Excessive management privilege or erroneous automation can affect radio availability or policy. Prerequisites include management reachability or approval failure. Impact depends on target scope and rollback. A failure spike alone does not prove unauthorized access.

## 10. Documented Vulnerabilities and Research

No product vulnerability is established here. Basin et al. analyzed 5G AKA formally; their result does not prove RAN management implementation behavior.

## 11. Red Team Research Perspective

Compare intended configuration, effective configuration, target list, timestamps, and radio outcomes. Record missing exports as unknown. Do not use production credentials or operational systems in course exercises.

## 12. Detection and Defensive Controls

Alert on unexpected management access, configuration drift, bulk changes, disabled logging, and divergence between intended and effective state. Review privileged accounts and orchestration approvals.

## 13. Research Exercise

**Objective.** Classify three synthetic records. Use RESEARCH-METHODOLOGY.md sections 5 and 10.

| Record | Supported conclusion |
| --- | --- |
| Change approved | Intent only |
| Effective config matches change | Configuration stage |
| Radio failures rose after change | Temporal correlation |

State what additional evidence is required for a causal finding.

## 14. Example Scenarios

If effective configuration matches the intended change and failures stop after rollback, report correlation and configuration evidence. A causal conclusion also requires exclusion of simultaneous site or transport changes.

## 15. Important Terminology

*Orchestration* means automated coordination of deployment and configuration. *Effective configuration* means the configuration actually applied. *Configuration drift* means divergence from intended state.

## 16. Research References

- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*. [Specification history](https://www.3gpp.org/dynareport/38300.htm)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What proves effective RAN configuration?
2. Why is temporal correlation not causation?
3. Which records prove radio impact?

## 18. Knowledge Check

1. Does an approved change prove deployment? **No.**
2. Does a failure spike prove unauthorized access? **No.**
3. What confirms remediation? **Fresh effective-configuration and service evidence.**

## 19. Summary

Separate management intent, effective configuration, target scope, and radio outcomes. Causal claims require aligned evidence across all four.