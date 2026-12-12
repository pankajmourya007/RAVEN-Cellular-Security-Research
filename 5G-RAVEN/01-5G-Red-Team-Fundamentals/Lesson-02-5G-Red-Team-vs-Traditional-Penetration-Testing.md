# Lesson 02: 5G Red Teaming and Traditional Penetration Testing

## 1. Learning Objectives

Compare a telecom red-team assessment with a bounded penetration test. Identify dependencies that can affect service availability. Choose evidence that supports a scoped finding without claiming more than the assessment established.

## 2. Introduction

Northstar Mobile authorizes an assessment of a fictional, offline 5G Core design. The objective is to evaluate whether service discovery and operation-level authorization enforce the documented policy. The sponsor excludes radio transmission, production credentials, subscriber records and public operator systems. The assessment team records those boundaries before interpreting architecture diagrams or test evidence.

## 3. Technical Background

A penetration test usually validates specified security properties within an agreed technical scope. A red-team assessment uses a defined adversary objective to evaluate how people, process and technology respond across agreed boundaries. The terms do not prescribe a universal telecom methodology. Authorization and rules of engagement determine permitted activities; neither label implies permission to disrupt service or cross into another operator's network.

Telecom systems include availability-sensitive control and user planes, radio access, subscriber credentials, operational management, roaming partners and shared infrastructure. A finding about one service or simulated configuration cannot establish the security of every function, vendor, slice or deployment using the same generation label.

## 4. Architecture and Internal Working

For this exercise, a fictional network-function consumer asks the Network Repository Function (NRF) to discover an approved service. Discovery returns a producer profile. It does not grant permission to invoke every producer operation. The producer must apply its own applicable authentication and authorization policy. Transport authentication, application permissions and service-discovery policy answer separate questions.

The team reviews a fictional policy matrix and supplied decision records. It does not connect to an API, generate requests, use credentials or test a running cellular system. This controlled approach can evaluate whether the written policy and sample records agree. It cannot establish how an absent production implementation behaves.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant C as Fictional NF consumer
  participant N as NRF
  participant P as Fictional NF producer
  C->>N: Request discovery in the approved scenario
  N-->>C: Service profile
  Note over C,P: Discovery result does not authorize operations
  C->>P: Supplied synthetic decision record
  P->>P: Evaluate fictional identity and operation policy
  P-->>C: Supplied allow or deny outcome
```

## 6. Protocols and Interfaces Involved

Network Function (NF) services form part of the Service-Based Architecture (SBA). The 3GPP architecture, service realization and security specifications define applicable behavior in TS 23.501, TS 29.500 and TS 33.501. HTTP/2 and Transport Layer Security (TLS) describe transport-level properties; neither replaces application-level authorization. This lesson inspects no live protocol exchange.

## 7. Security Mechanisms

An assessment should distinguish at least four decisions: whether an NF profile may register; whether a consumer may discover a service; whether communicating peers authenticate under the configured security profile; and whether the producer permits the requested service operation. Security findings need evidence for the specific decision under review. A successful discovery response alone cannot establish authorization to access a producer function.

## 8. Attack Surface Analysis

| Surface | Research question | Safe evidence in this exercise |
| --- | --- | --- |
| NRF profile and registration policy | Does the documented fictional policy constrain eligible profiles? | Policy matrix and fabricated profile |
| Consumer-to-producer identity | Does the mock policy bind the expected identity to the intended service? | Synthetic identity reference and policy text |
| Producer operation | Does the supplied decision match the specified operation permission? | Fictional allow-or-deny record |
| Assessment boundary | Does the activity stay within approved systems and data? | Written scope and exercise record |

## 9. Threat Model

The hypothetical threat actor is a network function operating with an unintended permission. Its objective is to access a service beyond the approved policy. The scenario assumes a policy or identity-mapping error. It does not assume that any deployed product has such a flaw. Potential impact depends on the service, accessible data, network segmentation and additional controls. A paper policy inconsistency is a potential weakness until an authorized, controlled validation confirms implementation behavior.

## 10. Documented Vulnerabilities and Research

This fictional example is not a CVE, vendor advisory, incident or reproduced vulnerability. Do not assign a product, version, CVSS score or exploit status to an invented scenario. The formal analysis by Basin et al. is a published academic study of specified 5G AKA models and assumptions; it does not demonstrate an NRF authorization defect. Keep each research result attached to its actual protocol, model and evidence.

## 11. Red Team Research Perspective

Before evaluation, record the written objective, systems and data in scope, exclusions, allowed evidence, stop conditions, contacts and approval period. Separate the sponsor's hypothesized risk from observed evidence. Record provenance for every supplied policy and decision record. If actual implementation testing is not authorized or available, report the result as a policy review or test limitation, not as a demonstrated attack path.

## 12. Detection and Defensive Controls

Operators can compare intended service permissions with observed registration, discovery and authorization decisions. Monitor profile changes, unexpected consumer-to-service relationships, repeated denials, certificate validation errors and access patterns inconsistent with the approved role. Protect logs, minimize subscriber and credential data, and correlate records using controlled references. Exercise alerting and service-continuity procedures in a separately authorized environment.

## 13. Research Exercise

**Objective.** Classify whether each fictional result supports a policy observation, an implementation finding or no conclusion. Use the architecture in section 5 and TS 29.500 and TS 33.501 for standards context.

The invented policy says consumer `consumer-lab.invalid` may discover service `status-lab.invalid` and may read its status operation. A supplied mock decision says that consumer may not perform the fictional `subscriber-export` operation. These identifiers and decisions are paper-only teaching data.

1. State whether discovery permission authorizes the export operation. It does not.
2. Record the supplied denial as an observation about the mock decision record.
3. State that the record does not demonstrate deployed implementation behavior.
4. List the additional written authorization, versioned configuration, and controlled evidence needed to assess an implementation.

Expected result: a scoped observation that the fictional policy denies the unlisted operation, with no claim of a product vulnerability. The exercise cannot verify certificate handling, runtime identity, isolation or operator behavior.

## 14. Example Scenarios

A test report states that a fictional consumer “could access all subscriber data.” Review shows the only input was a policy table and a denied mock operation. The assessor narrows the report to a policy-design observation and removes the unsupported access and impact claims. A separate authorized implementation assessment would require its own scope and evidence.

## 15. Important Terminology

*Assessment objective* is the security property the authorized work evaluates. *Rules of engagement* define permitted conduct, boundaries, communications and stop conditions. *Observation* records evidence. *Finding* interprets evidence against a requirement or risk. *Demonstrated vulnerability* requires evidence that a weakness exists in an identified system under stated conditions.

## 16. Research References

- 3rd Generation Partnership Project (3GPP), TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Pinned specification PDF](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP, TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- 3GPP, TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, uploaded 2024-01-04. [Pinned specification PDF](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. General testing guidance; it is not a 5G-specific standard and should be read with current organizational requirements. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Author manuscript and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What evidence distinguishes a design review from an implementation finding?
2. Why does service discovery not prove operation-level authorization?
3. Which boundaries and stop conditions belong in written rules of engagement?
4. How should a report describe an impact that the assessment did not validate?

## 18. Knowledge Check

1. Does the term “red team” by itself authorize testing a public operator network? **No; written authorization and scope govern permitted work.**
2. Does a paper policy inconsistency establish a product vulnerability? **No; it supports a scoped policy observation only.**
3. Is an NRF discovery response equivalent to producer authorization? **No; discovery and operation permission are distinct.**

## 19. Summary

Telecom assessment names do not replace a precise scope. Separate discovery, authentication and operation authorization. Distinguish policy observations from implementation evidence and verified impact. Report only what the authorized evidence supports.