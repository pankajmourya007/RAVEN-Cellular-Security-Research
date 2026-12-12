# Lesson 02: AUSF, UDM, and UDR Security

## 1. Learning Objectives

Separate authentication support, subscription-data management, and repository storage. Identify evidence that protects subscriber data while supporting analysis.

## 2. Introduction

A fictional home network rejects authentication support for one roaming subscriber. The visited network accepted the access request earlier. The investigator must distinguish visited registration handling from home AUSF, UDM, and UDR decisions.

## 3. Technical Background

The AUSF supports primary authentication for the serving network. The UDM manages subscription data and authentication-related functions. The UDR stores structured subscription data used by authorized functions. TS 23.501 defines their roles; TS 33.501 defines security procedures.

## 4. Architecture and Internal Working

The serving network requests authentication support. The AUSF interacts with the home UDM. The UDM retrieves or manages subscription data through authorized paths, including UDR where applicable. The AUSF returns the applicable authentication outcome to the serving network. Each function records its own decision.

## 5. Architecture Diagram

```mermaid
flowchart LR
  V[Visited or serving AMF] <--> AU[AUSF]
  AU <--> U[UDM]
  U <--> R[UDR]
  AU -->|Authentication outcome| V
```

## 6. Protocols and Interfaces Involved

SBI interactions support AUSF, UDM, and UDR functions where specified. Interfaces require authenticated peers and operation authorization under the applicable profile. Subscriber data must be minimized in research records.

## 7. Security Mechanisms

Access to subscription data requires strict authorization, protected transport, audit logging, and data minimization. Authentication secrets are never copied into reports. A successful AUSF outcome does not prove later session success.

## 8. Attack Surface Analysis

| Function | Security decision | Evidence |
| --- | --- | --- |
| AUSF | Authentication support outcome | Outcome record without secrets |
| UDM | Subscription-data handling | Authorized access decision |
| UDR | Stored subscription data | Repository access record |

## 9. Threat Model

Unauthorized access to subscription functions is a high-sensitivity position. Prerequisites include network reachability and valid authorization context. Impact depends on data accessed and additional controls. A rejected authentication outcome alone does not prove data exposure.

## 10. Documented Vulnerabilities and Research

Basin et al. formally analyzed 5G AKA and reported goals dependent on additional assumptions. Their academic result does not prove an AUSF, UDM, or UDR product defect. Product claims require vendor, CVE, or authorized scoped evidence.

## 11. Red Team Research Perspective

Use synthetic identities and redacted references. Record function, operation, outcome, and policy reference. Do not request authentication secrets, keys, or full subscriber records for ordinary analysis.

## 12. Detection and Defensive Controls

Monitor unauthorized access attempts, unusual subscription-data queries, authentication failures, and administrative changes. Protect logs, enforce least privilege, and review UDR access regularly.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 33.501 clause 6 and RESEARCH-METHODOLOGY.md.

| Outcome | Supported conclusion |
| --- | --- |
| Visited AMF received request | Serving-network receipt only |
| AUSF returned failure outcome | Home authentication-support stage |
| Session record absent | Session outcome unknown |

State which records would be needed to assess subscription policy.

## 14. Example Scenarios

If AUSF support fails, review home authentication-support records. If AUSF succeeds but registration fails, review serving-network procedure records. Do not infer session outcome from either stage.

## 15. Important Terminology

*AUSF* supports subscriber authentication. *UDM* manages subscription data. *UDR* stores structured subscription data.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which function supports authentication for the serving network?
2. Why must secrets be excluded from research records?
3. Does AUSF success prove session establishment?

## 18. Knowledge Check

1. AUSF or UPF supports authentication? **AUSF.**
2. Which function stores structured subscription data? **UDR.**
3. Does authentication support prove forwarding? **No.**

## 19. Summary

Separate serving-network handling, AUSF support, UDM subscription management, and UDR storage. Protect subscriber data and grade each outcome by its function.