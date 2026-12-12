# Lesson 04: Management and Supply-Chain Surfaces

## 1. Learning Objectives

Separate management authority, configuration provenance, and software supply-chain evidence. Attribute a service outcome to the correct change or component.

## 2. Introduction

A fictional operator observes a failure after a network-function update. A change ticket, a software package, and a service outcome are three different records. The investigator must not treat any one of them as proof of the others.

## 3. Technical Background

Network functions may be supplied as vendor products, open-source components, container images, or virtual appliances. Management systems configure and operate them. TS 23.501 defines 5GS architecture. The provenance of each component and change is deployment evidence, not an architectural assumption.

## 4. Architecture and Internal Working

An authorized administrator or controller applies a versioned change to a target function. The function records its effective configuration and operational outcome. A supply-chain record identifies component origin, version, and integrity evidence. Service decisions remain recorded by the responsible network function.

## 5. Architecture Diagram

```mermaid
flowchart LR
  SUP[Supplier and component provenance] --> MGMT[Management and orchestration]
  MGMT -->|Versioned change| NF[Network function]
  NF -->|Service decision| SVC[Service outcome]
  NF -->|Configuration record| AUD[Audit and monitoring]
  SUP --> AUD
```

## 6. Protocols and Interfaces Involved

Management and supply-chain interfaces vary by vendor and deployment. This lesson evaluates authority, provenance, and evidence conceptually. It provides no vendor-specific administrative or update procedure.

## 7. Security Mechanisms

Authenticated administration, least privilege, separation of duties, approved change records, software signing or integrity verification where applicable, vulnerability patching, and audit logging are core controls. A package receipt does not prove the function runs the intended version.

## 8. Attack Surface Analysis

| Surface | Security question | Evidence |
| --- | --- | --- |
| Management authority | Who may change this function? | Authorization record |
| Configuration | What is effective now? | Versioned configuration export |
| Component provenance | What software is installed? | Version, origin, and integrity record |
| Service decision | What did the function decide? | Function outcome record |

## 9. Threat Model

Excessive management privilege, unreviewed automation, or a compromised component can affect availability or policy. Prerequisites include management reachability, approval failure, or supply-chain compromise. Impact depends on target scope and rollback. A failure after an update alone does not prove any of these causes.

## 10. Documented Vulnerabilities and Research

No product vulnerability is established here. Basin et al. analyzed 5G AKA formally; their result does not prove management-plane, update, or supply-chain behavior in a deployment.

## 11. Red Team Research Perspective

Compare intended change, effective configuration, component version, timestamps, and service outcomes. Record missing exports as unknown. Do not use production credentials or operational systems in course exercises.

## 12. Detection and Defensive Controls

Alert on unauthorized management access, configuration drift, unexpected component versions, disabled audit logging, and divergence between approved and effective state. Review privileged accounts and software provenance periodically.

## 13. Research Exercise

**Objective.** Classify three synthetic records. Use RESEARCH-METHODOLOGY.md sections 5 and 10.

| Record | Supported conclusion |
| --- | --- |
| Change ticket approved | Intended change only |
| Component version recorded | Supply-chain provenance stage |
| Service failures rose after update | Temporal correlation |

State what additional evidence is required for a causal finding.

## 14. Example Scenarios

If effective configuration matches the intended change, the component version matches the approved package, and failures stop after rollback, report correlation with configuration and provenance evidence. A causal conclusion also requires exclusion of simultaneous site, transport, or policy changes.

## 15. Important Terminology

*Management plane* controls configuration and operation. *Supply chain* means the origin and handling of components and software. *Provenance* means recorded origin, version, and completeness of an artifact.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What evidence proves the effective component version?
2. Why is temporal correlation not causation?
3. Which record proves a network-function service decision?

## 18. Knowledge Check

1. Does an approved ticket prove deployment? **No.**
2. Does a failure after update prove compromise? **No.**
3. What confirms remediation? **Fresh effective-configuration and service evidence.**

## 19. Summary

Management and supply-chain findings require authority, provenance, effective configuration, and service outcomes. Keep each evidence type separate.