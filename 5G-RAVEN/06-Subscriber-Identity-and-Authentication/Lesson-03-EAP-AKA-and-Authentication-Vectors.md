# Lesson 03: EAP-AKA' and Authentication Vectors

## 1. Learning Objectives

Distinguish EAP-AKA' deployments from 5G AKA. Describe authentication-vector handling without exposing credential material.

## 2. Introduction

A fictional non-3GPP access authenticates a UE using EAP-AKA'. The resulting access decision is distinct from 5G AKA on 3GPP access. Evidence must name the method and access type.

## 3. Technical Background

EAP-AKA' is an Extensible Authentication Protocol method derived from AKA concepts and used in specified non-3GPP access contexts. Authentication vectors contain challenge-related data used by authorized network functions and the USIM. TS 33.501 describes applicable security procedures. Vectors and keys are secrets and never appear in course evidence.

## 4. Architecture and Internal Working

The access network requests authentication support. The home network supplies applicable material through authorized functions. The UE and USIM participate in the EAP-AKA' exchange. Successful authentication establishes keys for the access procedure. It does not by itself prove 3GPP registration or session outcomes.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE and USIM] <--> ACC[Non-3GPP access]
  ACC <--> AF[Authentication function]
  AF <--> HN[Home subscription functions]
  UE -.->|Outcome only in reports| R[Evidence record]
```

## 6. Protocols and Interfaces Involved

EAP conveys authentication messages between peer and authenticator functions. NAS may apply on 3GPP access. SBI or other authorized interfaces support home authentication functions where specified.

## 7. Security Mechanisms

Key derivation is method- and context-specific. Replay protection uses procedure state. Successful EAP-AKA' authentication proves only the applicable access authentication stage.

## 8. Attack Surface Analysis

| Surface | Question | Safe evidence |
| --- | --- | --- |
| EAP method | Which method and access? | Method and access labels |
| Vector handling | Was material accessed by authorized function? | Access decision, no secrets |
| Authentication outcome | Did peer authenticate? | Outcome record |
| Access result | Did service access succeed? | Separate access decision |

## 9. Threat Model

Vector misuse or excessive access to authentication functions is a sensitive position. Prerequisites include authorized-system reachability and permission failure. Impact depends on key separation and monitoring. An outcome record alone does not prove vector exposure.

## 10. Documented Vulnerabilities and Research

Basin et al. formally analyzed 5G AKA. Their result does not prove EAP-AKA' implementation behavior. Product claims require identified versions and authorized evidence.

## 11. Red Team Research Perspective

Separate method, access type, vector access, authentication outcome, and service outcome. Use synthetic labels only. Never request vectors, keys, or usable credentials.

## 12. Detection and Defensive Controls

Monitor authentication failures, unusual vector requests, method downgrade attempts, and unauthorized access to authentication functions. Protect and audit home subscription interfaces.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 33.501.

| Outcome | Supported conclusion |
| --- | --- |
| EAP-AKA' peer authenticated | Non-3GPP access authentication stage |
| Vector requested by authorized function | Authorized access stage |
| 3GPP registration absent | Registration unknown |

State why the EAP outcome does not prove 3GPP registration.

## 14. Example Scenarios

If EAP-AKA' succeeds on non-3GPP access but 3GPP registration fails, investigate the access-specific paths separately.

## 15. Important Terminology

*EAP* means Extensible Authentication Protocol. *EAP-AKA'* is an AKA-derived EAP method. *Authentication vector* means challenge-related authentication data.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- IETF RFC 5448, *EAP-AKA'*, 2009. [RFC Editor](https://www.rfc-editor.org/rfc/rfc5448)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What access types use EAP-AKA' in this lesson?
2. Why must vectors stay out of reports?
3. Does EAP success prove 3GPP registration?

## 18. Knowledge Check

1. EAP-AKA' and 5G AKA identical? **No.**
2. Should vectors be recorded? **No.**
3. Does authentication prove session success? **No.**

## 19. Summary

Name the authentication method, access type, and outcome. Keep credential material out of evidence and service decisions separate.