# Lesson 04: Signaling and Interconnect Incidents

## 1. Learning Objectives

Investigate a signaling or interconnect event by protocol, peer, assertion, local acceptance, and outcome. Avoid attributing receipt or volume to compromise.

## 2. Introduction

A fictional partner sends an abnormal volume of signaling. The receiving operator must distinguish receipt, screening, acceptance, and service outcome before opening an incident conclusion.

## 3. Technical Background

Interconnect signaling includes IMS/SIP, Diameter, roaming, and legacy SS7-era interactions under operator agreements. Each peer records what it sent or received. The receiving network records its screening and acceptance decisions separately.

## 4. Architecture and Internal Working

A partner assertion crosses the interconnect boundary. The receiving function authenticates the peer where applicable, screens the message, applies local policy, then records accept, reject, or unknown. Service outcomes are recorded by the responsible function.

## 5. Architecture Diagram

```mermaid
flowchart LR
  P[Partner network] -->|Assertion| G[Interconnect gateway]
  G -->|Screening outcome| DEC[Local policy]
  DEC -->|Accept or reject| NF[Receiving NF]
  NF --> OUT[Service outcome]
  P -.-> LOG[Partner send record]
  NF -.-> LOG2[Local decision record]
```

## 6. Protocols and Interfaces Involved

SIP/IMS, Diameter, roaming SBI/SEPP where specified, and legacy interconnect protocols may be involved. The lesson provides no signaling construction or misuse procedure.

## 7. Security Mechanisms

Authenticated peering, least-privilege interconnects, screening, rate limits, monitoring, agreement management, and operator escalation bound trust.

## 8. Attack Surface Analysis

| Stage | Question | Evidence |
| --- | --- | --- |
| Assertion | What was sent? | Partner send record |
| Receipt | Did it arrive? | Gateway receipt record |
| Screening | Was it accepted for processing? | Screening outcome |
| Local decision | Did local policy act on it? | Receiving NF decision |
| Service outcome | What service result followed? | Function outcome record |

## 9. Threat Model

A malicious, compromised, or misconfigured partner is a distinct position. Prerequisites include interconnect reachability and local reliance. Impact depends on acceptance logic and monitoring.

## 10. Documented Vulnerabilities and Research

This lesson asserts no named incident. Public incident claims require operator, authority, or vendor records with protocol, dates, scope, and outcomes. Academic AKA analysis does not establish an interconnect incident.

## 11. Red Team Research Perspective

Record peer, protocol, assertion reference, timestamp basis, screening result, local decision, service outcome, correlation keys, and gaps. Mark missing partner records unknown.

## 12. Detection and Defensive Controls

Monitor interconnect volume, screening failures, unexpected peers, authentication errors, and service anomalies. Escalate through operator-to-operator procedures.

## 13. Research Exercise

**Objective.** Scope a synthetic interconnect anomaly. Use TS 23.501 roaming context and RESEARCH-METHODOLOGY.md.

| Record | Supported conclusion |
| --- | --- |
| Partner assertion received | Receipt only |
| Screening rejected assertion | Local screening decision |
| No service outcome record | Service impact unknown |

State why compromise is unverified.

## 14. Example Scenarios

If screening rejects the assertion and service outcomes remain normal, report a blocked interconnect anomaly. Do not report partner compromise or subscriber impact.

## 15. Important Terminology

*Assertion* means a signaling claim sent by a peer. *Screening* means local validation before acceptance. *Acceptance* means the receiving network’s decision to act on an assertion.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*. [Publication record](https://csrc.nist.gov/pubs/sp/800/86/final)

## 17. Technical Interview Questions

1. What distinguishes receipt from acceptance?
2. Which records prove service impact?
3. Why is volume alone insufficient attribution?

## 18. Knowledge Check

1. Assertion arrival proves compromise? **No.**
2. Screening outcome is a local decision? **Yes.**
3. Missing service record is unknown? **Yes.**

## 19. Summary

Interconnect investigations separate sending, receipt, screening, acceptance, and service outcome. Attribution requires correlated records from both sides where available.