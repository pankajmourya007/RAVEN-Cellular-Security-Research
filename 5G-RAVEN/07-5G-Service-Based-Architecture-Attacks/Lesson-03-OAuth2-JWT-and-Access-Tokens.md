# Lesson 03: OAuth 2.0, JWT, and Access Tokens

## 1. Learning Objectives

Describe token issuer, audience, scope, and validity checks conceptually. Keep token values out of research records.

## 2. Introduction

A fictional producer receives a token reference with a read-only scope. The consumer requests an export operation. The producer denies it. The lesson examines which token properties matter without handling real credentials.

## 3. Technical Background

OAuth 2.0 supports delegated authorization using access tokens. JSON Web Token (JWT) is a token format that can carry claims. In 5G SBA, applicable token use is defined by 3GPP specifications and deployment profiles. Generic web practices do not replace those requirements.

## 4. Architecture and Internal Working

An authorized token issuer creates a token context for an intended consumer, producer, scope, and validity period. The producer validates the applicable properties before authorizing an operation. Expired, wrong-audience, wrong-scope, or invalid tokens must not authorize access.

## 5. Architecture Diagram

```mermaid
flowchart LR
  I[Token issuer] -->|Token context| C[Consumer]
  C -->|Operation request| P[Producer]
  P --> V[Validate issuer audience scope validity]
  V --> D{Operation permitted?}
  D -->|Yes| A[Allow scoped operation]
  D -->|No| X[Deny]
```

## 6. Protocols and Interfaces Involved

OAuth 2.0 defines authorization concepts. JWT defines a signed token format. TLS protects token transmission where configured. Producer policy remains the final operation decision.

## 7. Security Mechanisms

Validate issuer, signature or trust basis where applicable, audience, scope, expiry, and binding to the intended operation. Store only safe references in logs. Rotate and revoke through approved lifecycle processes.

## 8. Attack Surface Analysis

| Property | Failure concern | Safe evidence |
| --- | --- | --- |
| Audience | Token intended for another producer | Audience label |
| Scope | Excessive permission | Scope label |
| Expiry | Stale token accepted | Validity outcome |
| Issuer trust | Untrusted token accepted | Issuer reference |

## 9. Threat Model

Mis-scoped or stale token acceptance is a potential weakness. Prerequisites include validation failure. Impact depends on operation sensitivity. A token-format observation alone does not prove unauthorized access.

## 10. Documented Vulnerabilities and Research

No product vulnerability is established by this fictional model. Basin et al. analyzed 5G AKA formally; their result does not prove OAuth or JWT implementation behavior.

## 11. Red Team Research Perspective

Review synthetic token metadata and producer policy. Never request, replay, or record usable tokens. Record issuer, audience, scope, validity outcome, operation, and decision.

## 12. Detection and Defensive Controls

Monitor validation failures, scope-denied operations, unexpected issuers, expiry spikes, and configuration drift. Protect signing keys and token stores through approved key management.

## 13. Research Exercise

**Objective.** Classify three synthetic token cases. Use TS 33.501 and RFC 9113 context.

| Case | Producer outcome |
| --- | --- |
| Valid audience, read-only scope, export requested | Deny export |
| Expired token reference | Deny |
| Wrong-audience token reference | Deny |

State which property controls each decision. Use labels only; no token values.

## 14. Example Scenarios

If a read-only token requests export, the correct outcome is denial. The finding concerns scope enforcement, not token theft. If an expired token is accepted in a supplied mock record, grade it as a synthetic policy observation, not a product vulnerability.

## 15. Important Terminology

*Audience* identifies the intended recipient. *Scope* identifies permitted actions. *Issuer* identifies the token authority. *JWT* means JSON Web Token.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- IETF RFC 6749, *The OAuth 2.0 Authorization Framework*. [RFC Editor](https://www.rfc-editor.org/rfc/rfc6749)
- IETF RFC 7519, *JSON Web Token (JWT)*. [RFC Editor](https://www.rfc-editor.org/rfc/rfc7519)

## 17. Technical Interview Questions

1. Which token properties must a producer validate?
2. Why is scope critical?
3. What should logs record instead of token values?

## 18. Knowledge Check

1. Does a JWT format prove authorization? **No.**
2. Does read-only scope permit export? **No.**
3. Should tokens appear in reports? **No.**

## 19. Summary

Token validation is property-specific. Producer authorization remains the final decision, and credential values stay out of evidence.