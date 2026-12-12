# Lesson 05: Roaming and Inter-Network Trust

## 1. Learning Objectives

Separate visited-network access, home-network authentication support, and partner assertions. Identify evidence needed before accepting a roaming security conclusion.

## 2. Introduction

A fictional subscriber roams on a partner network. The visited network accepts a registration request, but the home network later rejects a service operation. The investigator must not treat the partner's assertion as home-network authorization.

## 3. Technical Background

In roaming, the visited network provides access while the home network retains subscription and authentication authority. TS 23.501 describes roaming architecture. TS 33.501 describes security architecture and procedures, including home-network authentication involvement.

## 4. Architecture and Internal Working

The UE registers through the visited RAN and serving AMF. Authentication support involves the home AUSF and UDM. The visited network applies local access policies. Session and service outcomes may involve home policy and visited forwarding functions. Each network proves only its own decisions.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> VR[Visited RAN] <--> VA[Visited AMF]
  VA <-->|Roaming signaling| HA[Home AUSF]
  HA <--> HU[Home UDM UDR]
  VA <--> VS[Visited SMF UPF]
  VS <--> DN[Data network]
```

## 6. Protocols and Interfaces Involved

NAS terminates at the serving AMF. Roaming signaling carries authentication and subscription interactions between visited and home functions. SBI and interconnect protections depend on the specified interface and operator agreements.

## 7. Security Mechanisms

Home-network authentication protects subscription authority. Visited-network policy controls local access. Mutual trust is bounded by roaming agreements, interface protections, authorization policy, and monitoring. A partner assertion is evidence of what the partner sent, not proof of a local decision.

## 8. Attack Surface Analysis

| Boundary | Decision maker | Evidence |
| --- | --- | --- |
| Visited registration | Visited AMF | Registration outcome |
| Home authentication support | Home AUSF/UDM | Authentication outcome |
| Visited session | Visited SMF | Session decision |
| Inter-network signaling | Both networks | Assertion plus local acceptance |

## 9. Threat Model

A malicious or erroneous partner assertion is a distinct actor position. Prerequisites include an interconnect relationship and acceptance logic. Impact depends on which local decisions rely on the assertion. Arrival of signaling alone does not establish local acceptance or compromise.

## 10. Documented Vulnerabilities and Research

Roaming architecture does not establish a product vulnerability. Basin et al. analyzed 5G AKA models and assumptions; their result does not prove a roaming implementation defect or partner compromise.

## 11. Red Team Research Perspective

Record who sent each assertion, who accepted it, and which local policy applied. Correlate visited and home records only with stated keys and export intervals. Mark missing partner records as unknown.

## 12. Detection and Defensive Controls

Monitor interconnect volume, authentication outcomes, policy denials, and unexpected partner behavior by agreement. Validate peer protections, authorization scope, and change records. Escalate anomalies through operator-to-operator procedures.

## 13. Research Exercise

**Objective.** Classify three synthetic roaming records. Use TS 23.501 roaming architecture and TS 33.501 clause 6.

| Record | Conclusion supported |
| --- | --- |
| Visited AMF accepted registration | Visited registration outcome |
| Home AUSF completed authentication support | Home authentication-support outcome |
| Partner assertion received | Receipt only; local acceptance unknown |

State which additional local record is required to prove acceptance.

## 14. Example Scenarios

If visited registration and home authentication support succeeded but the visited session was denied, review visited subscription and policy inputs. If local acceptance is absent, do not conclude that the partner assertion caused a service outcome.

## 15. Important Terminology

*Visited network* provides access away from home. *Home network* owns subscription authority. *Partner assertion* means a signaling claim sent by another operator under agreement.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which network owns subscription authority during roaming?
2. What distinguishes receipt from acceptance of a partner assertion?
3. Which records must correlate before assigning cause?

## 18. Knowledge Check

1. Does visited registration prove home authorization for every service? **No.**
2. Does arrival of partner signaling prove local acceptance? **No.**
3. Which functions support home authentication? **AUSF and UDM.**

## 19. Summary

Treat roaming trust as bounded and evidence-based. Separate visited access, home authentication support, local policy, and partner assertions.