# Lesson 01: Formal Analysis of 5G Authentication

## 1. Learning Objectives

State the Basin et al. result with its model, assumptions, specification basis, and evidence grade. Avoid transferring it to products or later releases without new evidence.

## 2. Introduction

This case study examines a peer-reviewed formal analysis of 5G AKA. Its value is methodological: it shows how to derive security goals from standards text, model the protocol, and identify assumptions on which each goal depends.

## 3. Technical Background

5G Authentication and Key Agreement (5G AKA) is a primary authentication protocol. The paper provides a formal model, extracts requirements from 3GPP standards defining 5G, and evaluates the model with the Tamarin security-protocol verification tool. The authors state that some critical security goals are not met except under additional assumptions missing from the standard analyzed, and they provide recommendations.

## 4. Architecture and Internal Working

The relevant architecture involves the UE and USIM, serving AMF, AUSF, and home UDM. Authentication establishes applicable key material and security context. Registration and session decisions remain separate procedures.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE as UE and USIM
  participant A as Serving AMF
  participant AU as AUSF
  participant U as UDM
  A->>AU: Authentication support
  AU->>U: Home authentication data
  U-->>AU: Authentication data
  AU-->>A: Support outcome
  A->>UE: Authentication procedure
  UE-->>A: Authentication response
```

## 6. Protocols and Interfaces Involved

5G AKA operates through NAS between UE and AMF, with AUSF and UDM support over applicable service-based interfaces. The paper’s model and the analyzed standards text define its scope.

## 7. Security Mechanisms

Security goals include authentication and key-establishment properties evaluated in the formal model. Each goal is reported with the assumptions required by the model.

## 8. Attack Surface Analysis

| Surface | Paper’s analytical role | Deployment evidence still required |
| --- | --- | --- |
| 5G AKA procedure | Formal security-goal evaluation | Release comparison |
| USIM credential boundary | Model participant | Product evidence |
| AUSF/UDM support | Model participant | Configuration evidence |
| Registration outcome | Separate service decision | AMF records |

## 9. Threat Model

A formal-model limitation is a hypothesis for standards and implementation review. It is not, by itself, evidence that an attacker can exploit a deployed network.

## 10. Documented Vulnerabilities and Research

Evidence grade: academically demonstrated formal analysis for the paper’s model and analyzed standards. The arXiv record identifies version 4, last revised 10 January 2020, and reports acceptance at CCS ’18. No product, affected version, CVE, or deployed-network compromise is established by the abstract.

## 11. Red Team Research Perspective

Cite the model, assumptions, security goal, and standards basis. Before applying the result to a later release, compare clauses and model changes. Before applying it to a product, obtain product and version evidence.

## 12. Detection and Defensive Controls

Operators validate authentication outcomes, failure handling, roaming support, and configuration against the applicable specification release. Formal findings should trigger clause review, not automatic product claims.

## 13. Research Exercise

**Objective.** Rewrite three overclaims correctly. Use the paper abstract and TS 33.501 Release 17 v17.12.0.

| Overclaim | Correct scoped statement |
| --- | --- |
| “5G AKA is broken in production” | “The formal model found goals dependent on assumptions in the analyzed scope” |
| “Vendor X is vulnerable” | “Product applicability is unknown without product evidence” |
| “Release 17 has the same result” | “Clause and model comparison is required” |

## 14. Example Scenarios

If a later assessment cites this paper, the report should name the security goal, assumption, release compared, implementation evidence, and resulting grade.

## 15. Important Terminology

*Formal model* means a mathematical representation of protocol behavior. *Security goal* means a property the protocol is expected to provide. *Assumption* means a condition required by the analysis.

## 16. Research References

- David Basin, Jannik Dreier, Lucca Hirschi, Saša Radomirović, Ralf Sasse, and Vincent Stettler, *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018; arXiv:1806.10360v4, last revised 10 January 2020. [Paper record](https://arxiv.org/abs/1806.10360v4)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. What evidence grade applies to the paper?
2. Why must assumptions travel with the conclusion?
3. What is required to apply the result to a product?

## 18. Knowledge Check

1. Formal result equals confirmed product vulnerability? **No.**
2. Version and model scope matter? **Yes.**
3. Registration outcome is proven by AKA model alone? **No.**

## 19. Summary

Basin et al. demonstrates the value of formal standards analysis. Its conclusions remain scoped to the modeled protocol, assumptions, and analyzed standards.