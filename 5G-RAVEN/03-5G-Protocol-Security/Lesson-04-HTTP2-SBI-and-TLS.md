# Lesson 04: HTTP/2, SBI, and TLS

## 1. Learning Objectives

Separate NRF discovery, Transport Layer Security (TLS) peer authentication, and producer operation authorization. Match each SBI claim to its decision record.

## 2. Introduction

A fictional consumer discovers a producer and opens a protected connection. The discovery and transport outcomes succeed, but the producer denies the requested operation. The investigator must not convert the first two successes into an authorization finding.

## 3. Technical Background

Service-Based Interfaces (SBIs) support interactions among 5G Core network functions. HTTP/2 is a common realization. TLS can protect transport and authenticate peers under the applicable profile. TS 29.500 defines SBA realization. TS 33.501 defines security architecture and procedures.

## 4. Architecture and Internal Working

A consumer discovers a producer through the Network Repository Function (NRF). The consumer then connects to the producer. The producer evaluates the authenticated identity and the requested operation. Discovery answers “where is the service?” Transport authentication answers “which peer connected?” Authorization answers “may this peer perform this operation?”

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant C as NF consumer
  participant N as NRF
  participant P as NF producer
  C->>N: Discovery request
  N-->>C: Producer profile
  Note over C,P: Discovery does not authorize operations
  C->>P: Protected request and operation
  P-->>C: Allow or deny decision
```

## 6. Protocols and Interfaces Involved

HTTP/2 carries SBI requests in the specified realization. TLS provides transport confidentiality and peer authentication when configured under the applicable security profile. OAuth 2.0 mechanisms and access tokens may apply at the application layer, depending on the interface and release.

## 7. Security Mechanisms

Certificate validation, peer identity, token properties, operation authorization, schema validation, and rate limits are separate controls. A valid TLS session does not prove that the requested operation is permitted.

## 8. Attack Surface Analysis

| Decision | Evidence |
| --- | --- |
| Discovery | NRF profile response |
| Peer authentication | TLS validation outcome |
| Operation authorization | Producer allow or deny record |
| Request validity | Schema and policy outcome |

## 9. Threat Model

A misconfigured consumer identity or excessive token scope is a potential authorization weakness. Impact depends on producer policy, accessible operations, segmentation, and monitoring. A successful connection alone establishes neither excessive permission nor data exposure.

## 10. Documented Vulnerabilities and Research

This is a design-analysis model, not a product vulnerability claim. Basin et al. studied 5G AKA formally; their result does not establish an SBI authorization defect in any implementation.

## 11. Red Team Research Perspective

Record consumer identity, producer, service, operation, transport outcome, authorization context, and decision separately. Never store usable tokens or private keys in research records.

## 12. Detection and Defensive Controls

Monitor profile changes, unexpected consumer-to-producer relationships, authorization denials, certificate errors, unusual request rates, and configuration drift. Minimize sensitive data in logs.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 29.500 and TS 33.501.

| Outcome | Supported conclusion |
| --- | --- |
| Producer profile discovered | Discovery only |
| TLS peer validated | Transport authentication only |
| Producer denied operation | Authorization decision |

State why the first two outcomes do not override the denial.

## 14. Example Scenarios

If discovery and TLS succeed but authorization denies `subscriber-export`, the supported finding is operation denial for that consumer. It is not evidence of subscriber-data access.

## 15. Important Terminology

*SBI* means Service-Based Interface. *NRF* means Network Repository Function. *Producer* provides a service; *consumer* invokes it.

## 16. Research References

- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Does NRF discovery authorize an operation?
2. What does TLS peer validation prove?
3. Which record proves producer authorization?

## 18. Knowledge Check

1. Discovery equals authorization? **No.**
2. TLS success equals operation permission? **No.**
3. Which component returns a service profile? **NRF.**

## 19. Summary

Discovery, transport authentication, and operation authorization are separate decisions. Grade each claim by the record that actually proves it.