# Lesson 04: Identity Privacy and Metadata Limits

## 1. Learning Objectives

Explain what SUCI protects and what metadata can remain observable. Distinguish privacy improvement from anonymity.

## 2. Introduction

A fictional network correctly conceals SUPI in initial signaling. A researcher still observes timing, cell, temporary identity, and procedure patterns. SUCI improves identity privacy; it does not erase all linkability.

## 3. Technical Background

SUCI conceals the SUPI using the home network public key. Temporary identities reduce repeated permanent-identity exposure. Network procedures still generate metadata such as timing, serving area, procedure type, and temporary identifiers. Authorized network functions may correlate records for service operation.

## 4. Architecture and Internal Working

The UE presents SUCI during applicable initial registration. The home network recovers SUPI. The serving network assigns temporary identity state. Subsequent procedures and network logs create metadata even when permanent identity is concealed on the radio interface.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] -->|SUCI| SN[Serving network]
  SN -->|Home processing| HN[Home network]
  SN -->|Temporary identity| UE
  SN --> META[Procedure metadata]
  HN --> SUB[Subscription record]
```

## 6. Protocols and Interfaces Involved

NAS conveys identity representations. RRC and access procedures reveal radio context. Core logs record procedure outcomes. Each source has different privacy exposure and retention requirements.

## 7. Security Mechanisms

Correct SUCI provisioning, home-key protection, temporary-identity rotation where applicable, access control, log minimization, and retention limits reduce exposure. No single mechanism guarantees anonymity.

## 8. Attack Surface Analysis

| Residual source | Privacy concern | Limit |
| --- | --- | --- |
| Timing and cell context | Presence inference | Context-dependent |
| Temporary identity | Linkability within scope | Assignment-dependent |
| Procedure pattern | Behavior inference | Not identity proof alone |
| Network logs | Authorized correlation | Access-controlled |

## 9. Threat Model

An observer may correlate metadata to infer presence or activity. Prerequisites include observation position and repeated context. Impact depends on identifier stability, coverage, and retention. Metadata presence alone does not prove a specific subscriber identity.

## 10. Documented Vulnerabilities and Research

Published identity-privacy research examines SUCI deployment assumptions and residual linkability. Basin et al. analyzed 5G AKA formally. Neither proves exposure in a particular deployed network without deployment evidence.

## 11. Red Team Research Perspective

State the observer position, identifier lifetime, correlation keys, and retention. Use synthetic data. Do not attempt to identify real subscribers.

## 12. Detection and Defensive Controls

Operators audit SUCI provisioning, temporary-identity practices, log access, and retention. Research reports minimize identifiers and avoid unnecessary correlation.

## 13. Research Exercise

**Objective.** Classify four synthetic observations. Use TS 33.501.

| Observation | Supported conclusion |
| --- | --- |
| SUCI presented | SUPI concealed in that representation |
| Temporary identity assigned | Serving-network temporary state |
| Same cell and time pattern repeated | Possible correlation hypothesis |
| Home record accessed by authorized function | Authorized processing stage |

State why the third observation does not prove identity.

## 14. Example Scenarios

If SUCI provisioning is correct but logs retain stable temporary identifiers longer than policy allows, the finding concerns retention and linkability, not SUPI concealment failure.

## 15. Important Terminology

*Linkability* means the ability to connect records to the same subject or device. *Metadata* means contextual data about a procedure or transaction. *Residual exposure* means observable information remaining after a protection mechanism is applied.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)
- National Institute of Standards and Technology (NIST), SP 800-30 Rev. 1, *Guide for Conducting Risk Assessments*, September 2012. [Publication record](https://csrc.nist.gov/pubs/sp/800/30/r1/final)

## 17. Technical Interview Questions

1. What does SUCI protect?
2. Why is SUCI not anonymity?
3. Which metadata can remain linkable?

## 18. Knowledge Check

1. SUCI hides SUPI in applicable representation? **Yes.**
2. SUCI eliminates all metadata? **No.**
3. Does repeated metadata prove identity? **No.**

## 19. Summary

SUCI reduces permanent-identity exposure. Timing, context, temporary identifiers, and logs can still create linkability under stated observer conditions.