# Lesson 02: HTTP/2 and API Authorization

## 1. Learning Objectives

Separate HTTP/2 transport, TLS peer validation, and producer operation authorization. Record API decisions without secrets.

## 2. Introduction

A fictional producer receives a valid request over a protected connection. The operation is denied because the consumer lacks permission. Transport validity and authorization validity differ.

## 3. Technical Background

HTTP/2 is a binary framing protocol for requests and responses. In 5G SBA, HTTP/2 may realize SBI operations. TLS protects transport under the applicable profile. Producer authorization controls whether a specific operation executes.

## 4. Architecture and Internal Working

The consumer sends a request for a named service operation. The producer validates peer identity and request context, checks authorization and schema, applies limits, then returns allow or deny. Error responses must avoid sensitive details.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant C as Consumer
  participant P as Producer API
  C->>P: HTTP/2 operation request
  P->>P: Validate identity, authorization, schema, limits
  P-->>C: Bounded allow or deny response
```

## 6. Protocols and Interfaces Involved

HTTP/2 carries SBI requests. TLS supports transport confidentiality and peer authentication where configured. JSON and related data formats may carry operation parameters. Authorization remains an application-layer producer decision.

## 7. Security Mechanisms

Peer validation, token-property checks where specified, operation-level authorization, schema validation, size and rate limits, safe errors, and audit logging are separate controls.

## 8. Attack Surface Analysis

| Surface | Research question | Safe evidence |
| --- | --- | --- |
| Peer identity | Which consumer connected? | Validation outcome |
| Operation | Was this action permitted? | Producer decision |
| Input handling | Was schema enforced? | Validation outcome |
| Availability | Are limits configured? | Policy record |

## 9. Threat Model

Excessive permission, weak schema enforcement, or unbounded requests are potential weaknesses. Prerequisites include policy or implementation failure. Impact depends on operation sensitivity and monitoring.

## 10. Documented Vulnerabilities and Research

This model does not establish an API product vulnerability. Basin et al. analyzed 5G AKA formally; their result does not prove HTTP/2 or producer implementation behavior.

## 11. Red Team Research Perspective

Review a fictional policy matrix and decision records. Record consumer, producer, operation, identity outcome, and authorization outcome. Do not send requests to real endpoints.

## 12. Detection and Defensive Controls

Monitor authorization denials, schema failures, unusual consumers, request rates, and configuration drift. Keep tokens and sensitive parameters out of logs.

## 13. Research Exercise

**Objective.** Classify three synthetic API outcomes. Use TS 29.500 and TS 33.501.

| Outcome | Conclusion |
| --- | --- |
| TLS peer validated | Transport authentication only |
| Schema valid | Input-stage outcome |
| Export operation denied | Authorization decision |

State why the denial controls the export conclusion.

## 14. Example Scenarios

If identity and schema pass but authorization denies export, review producer policy and token scope. If schema fails, review input validation separately.

## 15. Important Terminology

*HTTP/2* is a request-response framing protocol. *Schema validation* checks message structure against a defined model. *Operation authorization* permits a specific producer action.

## 16. Research References

- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- IETF RFC 9113, *HTTP/2*. [RFC Editor](https://www.rfc-editor.org/rfc/rfc9113)

## 17. Technical Interview Questions

1. What does TLS validation prove?
2. Which component authorizes an operation?
3. Why must tokens stay out of logs?

## 18. Knowledge Check

1. Valid HTTP/2 equals authorized? **No.**
2. Schema valid equals permitted? **No.**
3. Who denies unauthorized operations? **Producer.**

## 19. Summary

Transport, input validation, and authorization are separate API decisions. Report each with its own evidence.