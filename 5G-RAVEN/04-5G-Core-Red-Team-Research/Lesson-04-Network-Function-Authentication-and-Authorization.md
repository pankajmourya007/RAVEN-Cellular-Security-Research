# Lesson 04: Network Function Authentication and Authorization

## 1. Learning Objectives

Distinguish NF identity, transport authentication, and operation authorization. Record token and certificate claims without exposing secrets.

## 2. Introduction

A fictional producer accepts a TLS connection but denies a sensitive operation. The connection outcome and the authorization outcome differ. The report must keep them separate.

## 3. Technical Background

Network functions authenticate peers and authorize operations under TS 33.501 and applicable SBA specifications. TS 29.500 defines SBA realization. TLS supports transport protection and peer authentication under the configured profile. OAuth 2.0-based access tokens may support application authorization where specified.

## 4. Architecture and Internal Working

A consumer connects to a producer. Peer identity is validated. The producer evaluates the requested service and operation against its authorization policy and any applicable token context. The producer records an allow or deny decision. Transport success does not grant operation permission.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant C as NF consumer
  participant P as NF producer
  C->>P: Protected connection
  P-->>C: Peer identity validated
  Note over C,P: Authentication is not operation authorization
  C->>P: Operation request
  P-->>C: Allow or deny
```

## 6. Protocols and Interfaces Involved

SBI interactions commonly use HTTP/2. TLS provides transport security under the applicable profile. Access-token validation, where specified, includes issuer, audience, scope, validity, and binding to the intended operation. Generic web defaults do not replace 3GPP requirements.

## 7. Security Mechanisms

Certificate lifecycle, private-key protection, trust-anchor management, token validation, least-privilege scopes, schema validation, and audit logging are separate controls. Logs record decisions and safe references, never usable secrets.

## 8. Attack Surface Analysis

| Control | Question | Evidence |
| --- | --- | --- |
| Peer identity | Which NF connected? | Validation outcome |
| Token context | What was authorized? | Safe token-property reference |
| Operation policy | Was this operation permitted? | Producer decision |
| Certificate lifecycle | Is trust current? | Inventory and expiry record |

## 9. Threat Model

An overly broad permission or stale trust configuration is a potential weakness. Prerequisites include a policy or lifecycle error. Impact depends on accessible operations and monitoring. A denied operation does not prove that identity validation failed.

## 10. Documented Vulnerabilities and Research

No product vulnerability is established by this model. Basin et al. analyzed 5G AKA formally; their result does not prove NF certificate or token implementation behavior.

## 11. Red Team Research Perspective

Evaluate written policy first. Record consumer, producer, operation, identity outcome, authorization basis, and decision. Treat missing runtime evidence as a limitation, not as confirmed behavior.

## 12. Detection and Defensive Controls

Monitor certificate expiry, validation failures, authorization denials, unexpected consumer relationships, and configuration drift. Rotate credentials through approved lifecycle processes and alert on stale trust material.

## 13. Research Exercise

**Objective.** Classify three synthetic decisions. Use TS 29.500 and TS 33.501.

| Decision | Supported conclusion |
| --- | --- |
| Peer identity validated | Transport authentication only |
| Token scope read-only | Authorization context only |
| Producer denied export operation | Operation denied |

Explain why the denial is the controlling outcome for the export request.

## 14. Example Scenarios

If identity validation succeeds but authorization denies export, review the producer policy and token scope. If identity validation fails, review certificate and trust configuration. Keep the two investigations separate.

## 15. Important Terminology

*Authentication* proves peer identity. *Authorization* permits an operation. *Access token* is a credential artifact whose properties must be validated where specified.

## 16. Research References

- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What does peer validation prove?
2. Which record proves operation authorization?
3. Why should tokens never appear in logs?

## 18. Knowledge Check

1. TLS success equals authorization? **No.**
2. Which component makes the operation decision? **Producer.**
3. Should private keys be recorded for troubleshooting? **No.**

## 19. Summary

Authenticate the peer, then authorize the operation. Report each decision with its own evidence.