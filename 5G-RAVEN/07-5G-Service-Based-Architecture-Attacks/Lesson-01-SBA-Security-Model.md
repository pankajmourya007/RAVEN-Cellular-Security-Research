# Lesson 01: SBA Security Model

## 1. Learning Objectives

Describe producer, consumer, and NRF roles. Separate discovery, authentication, authorization, and service outcome.

## 2. Introduction

A fictional consumer discovers a producer but is denied a sensitive operation. The SBA security model explains why each outcome can differ.

## 3. Technical Background

The Service-Based Architecture (SBA) allows network functions to expose and consume services. A producer provides a service. A consumer invokes it. The Network Repository Function (NRF) supports registration and discovery. TS 29.500 defines SBA realization; TS 33.501 defines security procedures.

## 4. Architecture and Internal Working

A producer registers its profile. A consumer discovers a suitable producer. The consumer connects using the applicable transport profile. The producer authenticates the peer and authorizes the operation. Discovery, connection, authorization, and service execution are separate stages.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant P as Producer NF
  participant N as NRF
  participant C as Consumer NF
  P->>N: Register profile
  C->>N: Discover service
  N-->>C: Producer profile
  C->>P: Operation request
  P-->>C: Allow or deny
```

## 6. Protocols and Interfaces Involved

SBIs support producer-consumer interactions. HTTP/2 commonly realizes the interface. TLS supports transport protection under the applicable profile. OAuth 2.0 access tokens may apply where specified.

## 7. Security Mechanisms

Profile registration controls, peer authentication, token validation, operation authorization, schema checks, and audit logging form separate layers. A successful stage does not prove the next stage.

## 8. Attack Surface Analysis

| Stage | Decision | Evidence |
| --- | --- | --- |
| Registration | Producer profile accepted | NRF record |
| Discovery | Profile returned | Discovery response |
| Authentication | Peer validated | TLS outcome |
| Authorization | Operation permitted | Producer decision |
| Execution | Service performed | Service outcome record |

## 9. Threat Model

An unintended producer-consumer relationship or excessive permission is a potential weakness. Prerequisites include profile or policy failure. Impact depends on the operation and data involved. Discovery alone proves neither access nor exposure.

## 10. Documented Vulnerabilities and Research

The SBA model does not establish a product vulnerability. Basin et al. analyzed 5G AKA formally; their result does not prove SBA implementation behavior.

## 11. Red Team Research Perspective

Evaluate written policy and supplied decision records. Record consumer, producer, service, operation, and stage outcome separately. Do not contact real operator APIs.

## 12. Detection and Defensive Controls

Monitor registrations, discovery anomalies, authentication failures, authorization denials, and unexpected producer-consumer relationships. Minimize sensitive data in logs.

## 13. Research Exercise

**Objective.** Classify five synthetic outcomes. Use TS 29.500 and TS 33.501.

| Outcome | Stage |
| --- | --- |
| Profile registered | Registration |
| Profile discovered | Discovery |
| Peer validated | Authentication |
| Operation denied | Authorization |
| Service executed | Execution |

State which outcome controls permission for the operation.

## 14. Example Scenarios

If discovery and authentication succeed but authorization denies export, the supported conclusion is operation denial. It is not evidence of data access.

## 15. Important Terminology

*Producer* provides a service. *Consumer* invokes it. *NRF* supports registration and discovery.

## 16. Research References

- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)

## 17. Technical Interview Questions

1. Who makes the authorization decision?
2. What does NRF discovery prove?
3. Why separate authentication from authorization?

## 18. Knowledge Check

1. Discovery equals authorization? **No.**
2. TLS success equals permission? **No.**
3. Which component returns profiles? **NRF.**

## 19. Summary

SBA security is a chain of separate decisions. Evidence must identify the stage that actually occurred.