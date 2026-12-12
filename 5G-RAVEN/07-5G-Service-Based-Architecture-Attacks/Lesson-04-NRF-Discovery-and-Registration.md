# Lesson 04: NRF Discovery and Registration

## 1. Learning Objectives

Separate producer registration, consumer discovery, and producer authorization. Identify profile evidence limits.

## 2. Introduction

A fictional producer registers a service profile. A consumer discovers it. The consumer then requests an operation and is denied. Discovery succeeded; authorization did not.

## 3. Technical Background

The Network Repository Function (NRF) maintains NF profiles and supports discovery. Registration records the services a producer offers. Discovery returns matching profiles to a consumer. Neither decision grants permission to invoke an operation.

## 4. Architecture and Internal Working

A producer registers identity, services, capabilities, and endpoints under NRF policy. A consumer queries for a service. The NRF returns matching profiles. The consumer contacts the producer, which independently authenticates the peer and authorizes the operation.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant P as Producer
  participant N as NRF
  participant C as Consumer
  P->>N: Register profile
  C->>N: Discover service
  N-->>C: Matching profile
  Note over C,P: Producer still decides authorization
  C->>P: Operation request
  P-->>C: Allow or deny
```

## 6. Protocols and Interfaces Involved

NRF services operate over applicable SBI interfaces. HTTP/2 and TLS may apply under the specified realization. Profile contents and authorization policy determine what discovery can return.

## 7. Security Mechanisms

Authenticated registration, profile integrity, least-privilege discovery, producer authorization, and audit logging are separate controls. A stale or excessive profile is a policy finding, not proof of data access.

## 8. Attack Surface Analysis

| Stage | Question | Evidence |
| --- | --- | --- |
| Registration | Which profile was accepted? | NRF registration record |
| Discovery | Which profile was returned? | Discovery response |
| Authorization | Was the operation permitted? | Producer decision |
| Profile lifecycle | Is the profile current? | Version and expiry record |

## 9. Threat Model

An unauthorized or stale profile could misdirect discovery. Prerequisites include registration-policy failure. Impact depends on consumer validation and producer authorization. Discovery of a profile alone does not prove exploitation.

## 10. Documented Vulnerabilities and Research

No product vulnerability is established here. Basin et al. analyzed 5G AKA formally; their result does not prove NRF implementation behavior.

## 11. Red Team Research Perspective

Compare intended profile policy, registered profile, discovery result, and producer decision. Record profile version and timestamps. Use synthetic profiles only.

## 12. Detection and Defensive Controls

Monitor profile changes, duplicate identities, unexpected capabilities, discovery anomalies, and authorization denials. Alert on stale profiles and unauthorized registrations.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 29.500 and TS 33.501.

| Outcome | Supported conclusion |
| --- | --- |
| Profile registered | Registration stage |
| Profile discovered | Discovery stage |
| Operation denied | Producer authorization decision |

State why discovery does not override the denial.

## 14. Example Scenarios

If a stale profile is discovered but the producer denies the operation, the finding is profile lifecycle divergence. It is not evidence of unauthorized data access.

## 15. Important Terminology

*Registration* means submitting a producer profile to the NRF. *Discovery* means locating a producer profile. *Profile* means the registered description of NF services and capabilities.

## 16. Research References

- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)

## 17. Technical Interview Questions

1. What does registration prove?
2. What does discovery prove?
3. Who authorizes the operation?

## 18. Knowledge Check

1. Discovery equals authorization? **No.**
2. Registration equals operation permission? **No.**
3. Which function makes the producer decision? **Producer.**

## 19. Summary

NRF registration and discovery locate services. Producer authorization decides whether an operation may execute.