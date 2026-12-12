# Lesson 04: Roaming and Interconnect Threats

## 1. Learning Objectives

Separate visited access, home authentication, partner assertions, and local acceptance. Identify interconnect evidence requirements.

## 2. Introduction

A fictional roaming subscriber is rejected after partner signaling arrives. Receipt is not acceptance. The investigator needs both the partner record and the local decision.

## 3. Technical Background

The visited network provides access. The home network owns subscription authority. Roaming signaling carries authentication and service interactions between operators. Legacy interconnects may use Diameter or SS7-era signaling under agreement.

## 4. Architecture and Internal Working

The UE registers through the visited RAN and AMF. Home AUSF and UDM support authentication. The visited network applies local policy. Partner assertions are evaluated before local acceptance. Each network records its own outcome.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> VR[Visited RAN AMF]
  VR <-->|Roaming signaling| HA[Home AUSF UDM]
  VR <--> VS[Visited SMF UPF]
  P[Partner network] <-->|Interconnect| VR
  VR --> L[Local acceptance decision]
```

## 6. Protocols and Interfaces Involved

NAS terminates at the serving AMF. SEPP and roaming interfaces may apply in specified 5G roaming. Diameter and SS7-era protocols may apply to legacy interconnects. interfaces.

## 7. Security Mechanisms

Roaming agreements, authenticated peering, authorization scope, interconnect screening, monitoring, and operator escalation procedures bound trust. A partner assertion proves what was sent, not what was accepted.

## 8. Attack Surface Analysis

| Surface | Prerequisite | Potential impact | Evidence |
| --- | --- | --- | --- |
| Erroneous partner assertion | Interconnect relationship | Incorrect local decision | Assertion plus local acceptance |
| Home authentication failure | Roaming authentication path | Registration rejection | Home and visited outcomes |
| Legacy signaling misuse | Partner reachability | Routing or service errors | Screening decision records |
| Agreement drift | Undocumented peer change | Excess trust | Peer and policy inventory |

## 9. Threat Model

A malicious, compromised, or misconfigured partner is a distinct actor position. Prerequisites include interconnect reachability and local reliance. Impact depends on acceptance logic and monitoring. No operational signaling procedure is described.

## 10. Documented Vulnerabilities and Research

Published interconnect research is product-, protocol-, and agreement-specific. Basin et al. does not prove a roaming or interconnect implementation flaw.

## 11. Red Team Research Perspective

Record sender, assertion, receiver, local policy, acceptance outcome, and correlation keys. Mark missing partner records as unknown.

## 12. Detection and Defensive Controls

Monitor partner volume, authentication outcomes, screening failures, unexpected peers, and agreement changes. Apply authenticated peering, least-privilege interconnects, and rapid operator escalation.

## 13. Research Exercise

**Objective.** Classify three synthetic records. Use TS 23.501 roaming architecture and TS 33.501.

| Record | Supported conclusion |
| --- | --- |
| Partner assertion received | Receipt only |
| Home authentication support completed | Home stage |
| Local acceptance absent | Local outcome unknown |

State which additional record proves acceptance.

## 14. Example Scenarios

If visited registration succeeds but a service operation is denied, review visited policy. If local acceptance is absent, do not attribute the outcome to the partner assertion.

## 15. Important Terminology

*Visited network* provides access. *Home network* owns subscription authority. *Partner assertion* means a signaling claim from another operator. *Acceptance* means the local decision to act on it.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What distinguishes receipt from acceptance?
2. Which network owns subscription authority?
3. What records must correlate in a roaming claim?

## 18. Knowledge Check

1. Assertion arrival proves acceptance? **No.**
2. Visited registration proves all home services? **No.**
3. Which functions support home authentication? **AUSF and UDM.**

## 19. Summary

Roaming trust is bounded by agreement and local policy. Claims require sender, assertion, and receiver decision evidence.