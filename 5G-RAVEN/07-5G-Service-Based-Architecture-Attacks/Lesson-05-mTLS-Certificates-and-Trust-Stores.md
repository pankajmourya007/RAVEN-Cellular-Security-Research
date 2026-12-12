# Lesson 05: mTLS, Certificates, and Trust Stores

## 1. Learning Objectives

Separate certificate validation, peer identity, and operation authorization. Describe certificate lifecycle evidence without handling private keys.

## 2. Introduction

A fictional producer validates a consumer certificate but denies a sensitive operation. Certificate validity proves peer authentication under the configured trust policy, not operation permission.

## 3. Technical Background

Mutual TLS (mTLS) authenticates both peers using certificates. Trust stores define accepted issuers and trust anchors. Certificate lifecycle includes issuance, expiry, renewal, revocation, and removal. Applicable 5G profiles determine exact requirements.

## 4. Architecture and Internal Working

Each peer presents a certificate chain. The receiving peer validates issuer trust, validity period, identity binding, and applicable policy. If validation succeeds, transport authentication succeeds. The producer then evaluates operation authorization separately.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant C as Consumer
  participant P as Producer
  C->>P: Certificate chain
  P->>P: Validate trust, expiry, identity
  P-->>C: Peer authenticated or rejected
  Note over C,P: Authorization still required
  C->>P: Operation request
  P-->>C: Allow or deny
```

## 6. Protocols and Interfaces Involved

TLS provides transport authentication and confidentiality when configured. X.509 certificates carry identity and validity attributes. Trust-store configuration determines accepted trust anchors.

## 7. Security Mechanisms

Protect private keys, manage trust anchors, monitor expiry, revoke compromised credentials, and rotate certificates through approved processes. Never copy private keys or usable credentials into research records.

## 8. Attack Surface Analysis

| Control | Question | Safe evidence |
| --- | --- | --- |
| Trust anchor | Is the issuer trusted? | Trust-store version |
| Certificate validity | Is the certificate current? | Expiry record |
| Peer identity | Which NF is this? | Identity reference |
| Authorization | May it perform this operation? | Producer decision |

## 9. Threat Model

Stale trust material or excessive trust can weaken peer authentication. Prerequisites include lifecycle or configuration failure. Impact depends on producer authorization and monitoring. A valid certificate alone does not prove excessive permission.

## 10. Documented Vulnerabilities and Research

No product vulnerability is established here. Basin et al. analyzed 5G AKA formally; their result does not prove certificate implementation behavior.

## 11. Red Team Research Perspective

Review synthetic inventories and decision records. Record issuer, expiry status, identity reference, trust-store version, operation, and producer outcome. Do not request private keys.

## 12. Detection and Defensive Controls

Monitor certificate expiry, validation failures, trust-store changes, and unexpected peer identities. Alert on stale or revoked material and configuration drift.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 33.501.

| Outcome | Supported conclusion |
| --- | --- |
| Certificate chain trusted | Peer authentication stage |
| Certificate expired | Validation failure |
| Operation denied after validation | Authorization decision |

State why the first outcome does not permit the operation.

## 14. Example Scenarios

If a certificate is expired, the connection should fail before authorization. If validation succeeds but export is denied, review producer policy and token or role scope.

## 15. Important Terminology

*mTLS* means mutual Transport Layer Security. *Trust anchor* means an accepted root of trust. *Certificate lifecycle* means issuance, renewal, revocation, and retirement controls.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- IETF RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*. [RFC Editor](https://www.rfc-editor.org/rfc/rfc8446)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What does certificate validation prove?
2. Why is expiry monitoring important?
3. Does mTLS success authorize an operation?

## 18. Knowledge Check

1. mTLS equals authorization? **No.**
2. Expired certificate should authenticate? **No.**
3. Should private keys appear in evidence? **No.**

## 19. Summary

Certificate validation authenticates the peer. Producer authorization still decides whether the operation may proceed.