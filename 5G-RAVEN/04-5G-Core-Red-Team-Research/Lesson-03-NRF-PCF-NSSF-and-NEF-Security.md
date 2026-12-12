# Lesson 03: NRF, PCF, NSSF, and NEF Security

## 1. Learning Objectives

Separate NRF discovery, PCF policy, NSSF slice selection, and NEF exposure decisions. Match each claim to the function that made it.

## 2. Introduction

A fictional consumer discovers a service, receives a policy update, selects a slice, and requests an exposed capability. Four functions participate, and each decision requires different evidence.

## 3. Technical Background

The Network Repository Function (NRF) supports NF registration and discovery. The Policy Control Function (PCF) supplies policy rules. The Network Slice Selection Function (NSSF) supports slice selection. The Network Exposure Function (NEF) exposes controlled capabilities to authorized applications. TS 23.501 defines these roles.

## 4. Architecture and Internal Working

A producer registers its profile with the NRF. A consumer discovers a suitable profile. The PCF supplies applicable policy. The NSSF supports slice selection. The NEF evaluates external application requests under its authorization policy. Discovery does not authorize producer operations, and slice selection does not prove session success.

## 5. Architecture Diagram

```mermaid
flowchart LR
  C[NF consumer] <--> N[NRF]
  C <--> P[PCF]
  C <--> NS[NSSF]
  APP[Authorized application] <--> NE[NEF]
  NE <--> C
```

## 6. Protocols and Interfaces Involved

SBIs support applicable NRF, PCF, NSSF, and NEF interactions. HTTP/2 and TLS may apply under the specified realization and security profile. External NEF access requires application authorization and data minimization.

## 7. Security Mechanisms

Profile registration, discovery, policy supply, slice selection, and capability exposure are separate decisions. Each requires authenticated peers where specified and least-privilege authorization. A profile response proves discovery only.

## 8. Attack Surface Analysis

| Function | Decision | Primary evidence |
| --- | --- | --- |
| NRF | Registration and discovery | Profile and discovery records |
| PCF | Policy supply | Policy decision |
| NSSF | Slice selection support | Selection outcome |
| NEF | External capability exposure | Application authorization decision |

## 9. Threat Model

An actor with an unintended consumer or application permission reaches a different boundary at each function. Impact depends on the operation, data class, and additional controls. Discovery alone establishes neither policy authority nor data exposure.

## 10. Documented Vulnerabilities and Research

Architecture does not prove a product defect. Basin et al. formally analyzed 5G AKA; their result does not establish NRF, PCF, NSSF, or NEF implementation behavior.

## 11. Red Team Research Perspective

Name function, interface, operation, and decision maker for every claim. Record profile changes and policy revisions with provenance. Keep discovery, policy, selection, and exposure outcomes in separate fields.

## 12. Detection and Defensive Controls

Monitor unexpected profiles, discovery changes, policy divergence, slice-selection anomalies, and NEF authorization denials. Protect logs and minimize subscriber and application data.

## 13. Research Exercise

**Objective.** Classify four synthetic outcomes. Use TS 23.501 and TS 33.501.

| Outcome | Function |
| --- | --- |
| Producer profile returned | NRF |
| Policy rule supplied | PCF |
| Slice instance selected | NSSF-supported selection |
| External capability denied | NEF |

State which outcomes remain unknown without producer and session records.

## 14. Example Scenarios

If discovery succeeds but the producer denies the operation, the finding is an authorization decision for that consumer. If selection succeeds but the session fails, review SMF and policy evidence next.

## 15. Important Terminology

*NRF* means Network Repository Function. *PCF* means Policy Control Function. *NSSF* means Network Slice Selection Function. *NEF* means Network Exposure Function.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)

## 17. Technical Interview Questions

1. Which function returns a producer profile?
2. Which function supplies policy rules?
3. Why does NEF discovery not prove application authorization?

## 18. Knowledge Check

1. Discovery equals authorization? **No.**
2. Which function supports slice selection? **NSSF.**
3. Which function exposes capabilities externally? **NEF.**

## 19. Summary

NRF, PCF, NSSF, and NEF make separate decisions. Attribute each outcome to its function and evidence record.