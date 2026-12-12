# Lesson 02: Registration and Security Context Establishment

## 1. Learning Objectives

Trace registration from radio access through AMF decision and security-context state. Identify evidence for each stage.

## 2. Introduction

A fictional UE reaches a gNB, but registration does not complete. The investigator must determine whether radio access, authentication support, AMF policy, or security-context establishment failed.

## 3. Technical Background

Initial registration may require fresh primary authentication. The AMF coordinates applicable AUSF and UDM interactions. A security context contains state such as derived keys, algorithms, and counters used at defined layers. TS 33.501 clause 6 describes security procedures.

## 4. Architecture and Internal Working

The UE sends a registration request through the gNB to the AMF. The serving network may obtain authentication support through the AUSF and home UDM. After successful procedures, the AMF records registration outcome and applicable security-context state. Later procedures may reuse valid context under specified conditions.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE
  participant G as gNB
  participant A as AMF
  participant H as AUSF and UDM
  UE->>G: Radio access
  G->>A: NAS registration request over N2
  A->>H: Authentication support
  H-->>A: Authentication outcome
  A-->>UE: Registration outcome via gNB
```

## 6. Protocols and Interfaces Involved

RRC terminates at the gNB. NAS terminates at the AMF. NGAP carries NAS on N2. AUSF and UDM interactions use applicable SBI interfaces. Security-context state is layer-specific.

## 7. Security Mechanisms

Primary authentication establishes applicable key material. NAS integrity and ciphering depend on context and procedure stage. Access-stratum security is separate. Do not claim protection without identifying layer and stage.

## 8. Attack Surface Analysis

| Stage | Decision maker | Evidence |
| --- | --- | --- |
| Radio access | gNB | Radio outcome |
| Registration request | AMF path | NAS transport outcome |
| Authentication support | AUSF/UDM | Authentication outcome |
| Registration completion | AMF | Registration outcome |

## 9. Threat Model

An actor able to initiate access signaling reaches the registration path. Prerequisites include applicable procedure reachability. Impact depends on admission, authentication, and recovery behavior. Reachability alone establishes neither bypass nor denial.

## 10. Documented Vulnerabilities and Research

Basin et al. formally analyzed 5G AKA and identified goals dependent on additional assumptions. Grade: academically demonstrated for the analyzed model and release. It does not prove a deployed registration defect.

## 11. Red Team Research Perspective

Define fresh-authentication and context-reuse cohorts before analysis. Record procedure reference, stage outcome, and security-context state without secrets.

## 12. Detection and Defensive Controls

Monitor registration attempts and outcomes by stage, authentication failures, context errors, and serving area. Separate maintenance effects from security anomalies.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 33.501 clause 6.

| Outcome | Supported conclusion |
| --- | --- |
| Radio access established | Access stage |
| AUSF support completed | Authentication-support stage |
| AMF registration accepted | Registration stage |

State which session or forwarding conclusion remains unknown.

## 14. Example Scenarios

If authentication support succeeds but AMF rejects registration, review AMF policy and procedure records. If registration succeeds but service fails, investigate session and forwarding stages.

## 15. Important Terminology

*Security context* means established keys, algorithms, and counters. *Primary authentication* means the applicable initial subscriber authentication procedure. *Context reuse* means use of valid prior context under specified conditions.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which function records registration outcome?
2. What does AUSF support prove?
3. Why must context state be layer-specific?

## 18. Knowledge Check

1. Does radio access prove registration? **No.**
2. Which function coordinates registration? **AMF.**
3. Does registration prove forwarding? **No.**

## 19. Summary

Trace registration by stage: radio, NAS transport, authentication support, AMF decision, and security-context state.