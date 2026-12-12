# Lesson 05: Management Plane and Configuration Security

## 1. Learning Objectives

Separate management-plane authority from service-plane decisions. Use versioned configuration and change evidence to assess a finding.

## 2. Introduction

A fictional core policy changes during maintenance, and service failures rise. One report blames hostile activity; another blames the change. Configuration provenance determines which explanation the evidence supports.

## 3. Technical Background

The management plane configures, provisions, monitors, and maintains network functions. Service planes carry registration, session, and user traffic. TS 23.501 defines 5GS architecture. Management authority, orchestration, and configuration systems are deployment-specific components that require strict access control and audit.

## 4. Architecture and Internal Working

An authorized administrator or controller applies a versioned change. The target function records its configuration and operational outcome. Monitoring compares intended and effective configuration. A change ticket alone does not prove the effective configuration or remediation.

## 5. Architecture Diagram

```mermaid
flowchart LR
  ADM[Authorized operations] -->|Management| NF[Network functions]
  NF -->|Decision records| MON[Monitoring and audit]
  CHG[Versioned change record] <--> NF
  MON -->|Drift review| ADM
```

## 6. Protocols and Interfaces Involved

Management interfaces vary by vendor and deployment and may include proprietary or standardized orchestration interfaces. This lesson evaluates policy and evidence conceptually. It provides no vendor-specific administrative procedure.

## 7. Security Mechanisms

Least-privilege administration, authenticated management access, configuration signing or integrity checks where applicable, separation of duties, audit logging, backup, and rollback are defensive controls. Effective configuration must be verified, not assumed from a ticket.

## 8. Attack Surface Analysis

| Surface | Question | Evidence |
| --- | --- | --- |
| Management access | Who can change this function? | Authorization and audit records |
| Configuration | What is effective now? | Versioned export |
| Change process | What changed and when? | Change record with approvals |
| Monitoring | Did behavior diverge? | Decision and health records |

## 9. Threat Model

Unauthorized or mistaken management change can affect availability or policy. Prerequisites include management reachability or excessive privilege. Impact depends on the changed function and rollback controls. A failure spike alone does not prove unauthorized access.

## 10. Documented Vulnerabilities and Research

No product vulnerability is established here. Basin et al. analyzed 5G AKA formally; their result does not prove management-plane or configuration behavior in a deployment.

## 11. Red Team Research Perspective

Compare intended configuration, effective configuration, change time, and service outcomes. Record missing exports as unknown. Retest remediation with fresh evidence under the original scope.

## 12. Detection and Defensive Controls

Alert on unauthorized management access, configuration drift, disabled audit logging, stale accounts, and repeated failed changes. Review privileged access and retain protected change history.

## 13. Research Exercise

**Objective.** Classify three synthetic records. Use RESEARCH-METHODOLOGY.md sections 5 and 10.

| Record | Supported conclusion |
| --- | --- |
| Change ticket approved | Intended change only |
| Effective config export matches ticket | Configuration stage |
| Service outcome improved after rollback | Correlated outcome; causation requires timing and scope |

State why ticket closure alone cannot confirm remediation.

## 14. Example Scenarios

If failures begin after a policy change and stop after rollback, the supported conclusion is a temporal correlation. A causal finding requires effective-configuration evidence and exclusion of other simultaneous changes.

## 15. Important Terminology

*Management plane* controls configuration and operations. *Configuration drift* means effective state differs from intended state. *Retest* means fresh verification evidence after remediation.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What evidence proves effective configuration?
2. Why is a closed ticket not remediation evidence?
3. How should temporal correlation be reported?

## 18. Knowledge Check

1. Does a change ticket prove effective configuration? **No.**
2. Does a failure spike prove unauthorized access? **No.**
3. What confirms remediation? **Fresh retest evidence.**

## 19. Summary

Management-plane findings require intended configuration, effective configuration, change provenance, and service outcomes. Keep each evidence type separate.