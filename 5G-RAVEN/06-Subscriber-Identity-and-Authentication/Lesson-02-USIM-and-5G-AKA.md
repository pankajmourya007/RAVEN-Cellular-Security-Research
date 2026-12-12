# Lesson 02: USIM and 5G AKA

## 1. Learning Objectives

Trace primary authentication roles among UE, USIM, serving network, AUSF, and UDM. Separate authentication outcome from registration and session outcomes.

## 2. Introduction

A fictional UE completes authentication support but registration is rejected for a separate policy reason. The authentication record proves its stage only; it does not override the AMF decision.

## 3. Technical Background

The Universal Subscriber Identity Module (USIM) stores subscription credentials and performs authentication calculations. 5G Authentication and Key Agreement (5G AKA) is a primary authentication method. The AUSF supports serving-network authentication, and the UDM provides home-network subscription and authentication data. TS 33.501 clause 6 defines the procedures.

## 4. Architecture and Internal Working

The serving network obtains authentication support through the AUSF. The AUSF interacts with the UDM. The UE and USIM participate in the applicable challenge-response procedure. Successful authentication produces key material for defined security contexts. Registration and session decisions remain separate procedures.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE as UE and USIM
  participant A as Serving AMF
  participant AU as AUSF
  participant U as UDM
  A->>AU: Authentication support request
  AU->>U: Subscription and authentication data request
  U-->>AU: Authentication data
  AU-->>A: Authentication support outcome
  A->>UE: Authentication procedure
  UE-->>A: Authentication response
```

## 6. Protocols and Interfaces Involved

NAS conveys authentication signaling between UE and AMF. Serving and home functions use applicable SBI interfaces. The USIM performs credential-bound calculations inside subscriber equipment.

## 7. Security Mechanisms

Authentication vectors, sequence state, derived keys, and security-context establishment protect applicable procedures. Authentication secrets remain in protected USIM and home-network boundaries. Reports record outcomes and references, not secrets.

## 8. Attack Surface Analysis

| Component | Decision or role | Evidence |
| --- | --- | --- |
| USIM | Credential-bound authentication calculation | Outcome only in authorized records |
| AUSF | Serving-network authentication support | Support outcome |
| UDM | Home subscription and authentication data | Authorized access outcome |
| AMF | Registration decision | Registration outcome |

## 9. Threat Model

A threat model may consider credential misuse, replay conditions, or authentication-policy errors. Prerequisites and impacts are procedure-specific. A failed outcome alone does not prove credential compromise.

## 10. Documented Vulnerabilities and Research

Basin et al. formally modeled 5G AKA and found some security goals dependent on assumptions beyond those explicit in the analyzed standard. Grade: academically demonstrated for that model and release. Transfer to a later release or product requires clause comparison and product evidence.

## 11. Red Team Research Perspective

State the model, release, cohort, and authentication outcome. Do not request or record keys, vectors, or usable credentials in course material. Synthetic examples use outcome labels only.

## 12. Detection and Defensive Controls

Monitor authentication failures, abnormal rates, sequence errors, roaming anomalies, and policy denials separately. Protect UDM access and audit authentication-support decisions.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 33.501 clause 6.

| Outcome | Supported conclusion |
| --- | --- |
| AUSF support completed | Home support stage |
| UE authentication response accepted | Authentication stage |
| AMF registration denied by policy | Registration decision |

Explain why authentication success does not override the policy denial.

## 14. Example Scenarios

If authentication succeeds but registration is denied, review AMF policy. If authentication fails repeatedly, review serving area, roaming path, and approved maintenance records before attribution.

## 15. Important Terminology

*USIM* means Universal Subscriber Identity Module. *5G AKA* means 5G Authentication and Key Agreement. *Authentication vector* means data used in a primary authentication procedure.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)

## 17. Technical Interview Questions

1. Which functions support authentication?
2. What does authentication success prove?
3. Why must keys remain out of reports?

## 18. Knowledge Check

1. Does AUSF success prove registration? **No.**
2. Which component performs USIM calculations? **USIM.**
3. Is Basin et al. product evidence? **No, it is formal academic analysis.**

## 19. Summary

5G AKA involves UE, USIM, AMF, AUSF, and UDM. Each record proves its own stage; authentication does not replace registration or session decisions.