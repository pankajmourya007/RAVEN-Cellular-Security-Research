# Lesson 05: Availability, Fraud, and Account Threats

## 1. Learning Objectives

Separate service-availability, revenue-fraud, and subscriber-account risks. Identify authorized evidence and defensive controls without operational misuse guidance.

## 2. Introduction

A fictional operator sees registration failures, unusual subscription changes, and disputed charges. One symptom does not explain the others. Each risk requires a different owner and evidence set.

## 3. Technical Background

Availability threats affect registration, session, signaling, or forwarding capacity. Fraud threats misuse subscriptions, services, or billing relationships for unauthorized benefit. Account threats target subscriber credentials, SIM replacement processes, and customer-service verification. Controls differ by asset.

## 4. Architecture and Internal Working

Network functions record service outcomes. Subscription systems record authorized changes. Billing systems create charging records. Customer channels record identity-verification outcomes. Cross-system conclusions require stated correlation and provenance.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> RAN[RAN] <--> CORE[5GC]
  CORE --> CHG[Charging records]
  SUB[Subscription systems] <--> CORE
  CUST[Customer service channel] --> SUB
  MON[Monitoring] <--> CORE
  MON <--> SUB
```

## 6. Protocols and Interfaces Involved

NAS, NGAP, PFCP, GTP-U, SBI, IMS/SIP, and charging interfaces may be involved depending on the symptom. Subscription-change and customer-service processes are operational systems with their own authorization controls.

## 7. Security Mechanisms

Capacity and admission controls protect availability. Subscription-change authorization, strong customer verification, fraud monitoring, billing reconciliation, and audit logging reduce account and revenue risk.

## 8. Attack Surface Analysis

| Risk class | Prerequisite | Potential impact | Primary evidence |
| --- | --- | --- | --- |
| Availability degradation | Reachable service capacity | Registration, session, or forwarding failure | Outcome rates by stage |
| Subscription fraud | Weak change authorization | Unauthorized service or billing state | Subscription-change audit |
| SIM replacement abuse | Weak customer verification | Account takeover risk | Replacement verification record |
| Charging fraud | Billing-policy or mediation failure | Revenue loss | Charging and reconciliation records |

## 9. Threat Model

An external actor, malicious insider, or compromised account represents different positions. Prerequisites include reachability, privilege, or verification failure. Impact depends on monitoring and recovery. No account-takeover or fraud procedure is described.

## 10. Documented Vulnerabilities and Research

Public fraud and account-security reporting is sector- and process-specific. It does not prove a deployed network function or customer process is vulnerable. Academic AKA analysis does not establish SIM-swap or billing behavior.

## 11. Red Team Research Perspective

Use synthetic accounts and redacted records. Separate service outcome, subscription change, verification outcome, and charging outcome. Grade unverified fraud claims as unverified.

## 12. Detection and Defensive Controls

Monitor authentication and registration anomalies, subscription-change velocity, SIM-replacement patterns, charging exceptions, and reconciliation differences. Require strong verification and alert on high-risk changes.

## 13. Research Exercise

**Objective.** Classify three synthetic incidents. Use RESEARCH-METHODOLOGY.md and TS 33.501.

| Incident | Supported conclusion |
| --- | --- |
| Registration failures across one area | Availability symptom; cause unknown |
| SIM replaced after weak verification record | Process-control observation |
| Charges differ from usage records | Reconciliation exception |

State which records are needed before assigning fraud or takeover.

## 14. Example Scenarios

If a SIM replacement followed approved verification and later use matches the subscriber record, do not report takeover. If verification evidence is missing, report a process-control gap scoped to that record.

## 15. Important Terminology

*Availability threat* means action or failure that degrades service capacity. *SIM swap* means replacing the SIM associated with a subscription. *Reconciliation* means comparing records across systems for consistency.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. How do availability, fraud, and account findings differ?
2. What evidence proves a SIM-replacement control failure?
3. Why does a charging exception not prove fraud?

## 18. Knowledge Check

1. Outage proves fraud? **No.**
2. SIM replacement proves takeover? **No.**
3. Charging mismatch proves unauthorized use? **No.**

## 19. Summary

Availability, fraud, and account risks require separate evidence. Process, subscription, service, and charging outcomes must not be conflated.