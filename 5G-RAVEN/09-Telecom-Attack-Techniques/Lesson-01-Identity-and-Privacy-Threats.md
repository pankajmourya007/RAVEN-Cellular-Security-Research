# Lesson 01: Identity and Privacy Threats

## 1. Learning Objectives

Model identity exposure by identifier type, observer position, and evidence. Separate SUPI concealment from residual linkability.

## 2. Introduction

An authorized review finds that a fictional network conceals SUPI but retains stable metadata. The correct finding concerns linkability and retention, not SUPI disclosure. This lesson covers prerequisites and defenses at a non-operational level.

## 3. Technical Background

The SUPI is permanent. SUCI conceals it with the home network public key. 5G-GUTI is a temporary serving identity. IMSI is the permanent identity in applicable legacy or IMSI-based formats. Equipment identity is distinct from subscription identity.

## 4. Architecture and Internal Working

During applicable initial registration, the UE presents SUCI. The home network recovers SUPI. The serving network may assign a temporary identity. Radio context, timing, and procedure records remain visible to authorized network functions.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] -->|SUCI| SN[Serving network]
  SN -->|Home processing| HN[Home network]
  SN -->|5G-GUTI| UE
  SN --> META[Timing cell and procedure metadata]
```

## 6. Protocols and Interfaces Involved

NAS conveys identity representations. RRC and radio procedures expose access context. Core logs record temporary identities and outcomes. Each source has different privacy exposure.

## 7. Security Mechanisms

Correct SUCI provisioning, home-key protection, temporary-identity handling, access control, log minimization, and retention limits reduce exposure. SUCI does not provide anonymity to authorized network functions.

## 8. Attack Surface Analysis

| Threat surface | Prerequisite | Potential impact | Defensive evidence |
| --- | --- | --- | --- |
| Permanent-identity solicitation | Radio reachability and weak provisioning | Identity exposure | SUCI configuration review |
| Temporary-identifier linkage | Repeated observation or log access | Activity correlation | Assignment and retention review |
| Metadata correlation | Timing and cell context | Presence inference | Minimized procedure records |
| Log exposure | Unauthorized log access | Subscriber-data disclosure | Access audit records |

## 9. Threat Model

An observer near initial access may attempt to solicit or correlate identifiers. An insider or compromised log source presents a different position. Prerequisites and impacts differ. No operational collection technique is described.

## 10. Documented Vulnerabilities and Research

Published 5G identity-privacy research examines SUCI deployment and residual linkability. Basin et al. formally analyzed 5G AKA assumptions. Neither proves exposure in a particular deployed network.

## 11. Red Team Research Perspective

Use synthetic identifiers and authorized configuration records. State observer position, identifier lifetime, correlation keys, and retention. Grade unverified exposure claims as unverified.

## 12. Detection and Defensive Controls

Monitor abnormal identity requests, SUCI provisioning failures, unusual temporary-identity patterns, and unauthorized log access. Protect subscription records and minimize retained identifiers.

## 13. Research Exercise

**Objective.** Classify three synthetic observations. Use TS 33.501.

| Observation | Supported conclusion |
| --- | --- |
| SUCI presented | SUPI concealed in that representation |
| Stable temporary identity retained | Linkability risk within assignment scope |
| Repeated timing and cell pattern | Correlation hypothesis only |

State why the third observation does not prove identity.

## 14. Example Scenarios

If SUCI provisioning is correct but logs retain stable identifiers beyond policy, report a retention finding. Do not report SUPI exposure.

## 15. Important Terminology

*SUCI* means Subscription Concealed Identifier. *Linkability* means connecting records to the same subject or device. *Residual exposure* means observable data remaining after protection.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What does SUCI protect?
2. Why is metadata still a privacy concern?
3. Which evidence proves a retention finding?

## 18. Knowledge Check

1. SUCI eliminates metadata? **No.**
2. Temporary identity equals SUPI? **No.**
3. Does pattern repetition prove identity? **No.**

## 19. Summary

Identity threats depend on identifier type and observer position. SUCI reduces SUPI exposure; metadata and retention require separate controls.