# Lesson 04: Supply Chain and API Security

## 1. Learning Objectives

Separate component provenance, API identity, producer authorization, and deployed configuration. Assign evidence to the correct lifecycle stage.

## 2. Introduction

A fictional network function receives an updated container image. The API later denies an operation. Image provenance, workload identity, and producer authorization are three different records.

## 3. Technical Background

NIST SP 800-204 analyzes security strategies for microservices-based application systems, including authentication and access management, service discovery, secure communication, monitoring, and integrity assurance during induction of new services. In 5G, TS 33.501 remains the relevant security architecture baseline for the cited release.

## 4. Architecture and Internal Working

A supplier provides a component with recorded origin and version. An operator admits it through change control, assigns workload identity, applies configuration, and starts the function. Consumers invoke APIs. The producer records its authorization decision.

## 5. Architecture Diagram

```mermaid
flowchart LR
  SUP[Supplier component and provenance] --> ADM[Admission and change control]
  ADM --> WL[NF workload]
  WL <-->|API| C[Consumer NF]
  WL --> DEC[Producer decision record]
  SUP --> INV[Inventory and integrity record]
```

## 6. Protocols and Interfaces Involved

Supply-chain, registry, orchestration, identity, and management interfaces vary by deployment. 5G SBIs, HTTP/2, TLS, and OAuth mechanisms may apply at the network-function layer. Each interface requires its own evidence.

## 7. Security Mechanisms

Component integrity verification where applicable, least-privilege admission, workload identity, API authentication, operation authorization, schema validation, monitoring, patching, and rollback are separate controls.

## 8. Attack Surface Analysis

| Lifecycle stage | Question | Evidence |
| --- | --- | --- |
| Supplier | What component and version were supplied? | Provenance record |
| Admission | Was it approved for this environment? | Change record |
| Workload | What identity and configuration are effective? | Runtime inventory |
| API | Was this operation permitted? | Producer decision |

## 9. Threat Model

A compromised component, excessive workload privilege, or API policy error presents different risks. Prerequisites include provenance, admission, identity, or authorization failure. Impact depends on reachable operations and segmentation.

## 10. Documented Vulnerabilities and Research

NIST SP 800-204 is general microservices security guidance, not a 5G product finding. Basin et al. does not prove supply-chain or API implementation behavior.

## 11. Red Team Research Perspective

Record supplier, component, version, integrity evidence, admission decision, workload identity, configuration version, API operation, and producer outcome separately. Use synthetic inventories only.

## 12. Detection and Defensive Controls

Monitor unexpected components, version drift, excessive privileges, API denials, and configuration changes. Reconcile deployed components with approved inventory.

## 13. Research Exercise

**Objective.** Classify four synthetic records. Use SP 800-204 and TS 33.501.

| Record | Supported conclusion |
| --- | --- |
| Component version supplied | Provenance stage |
| Change approved | Admission intent |
| Effective config exported | Runtime configuration stage |
| Producer denied operation | API authorization decision |

State which record controls permission for the operation.

## 14. Example Scenarios

If provenance and admission are complete but the producer denies export, report the authorization outcome. Do not claim supply-chain compromise.

## 15. Important Terminology

*Supply chain* means the origin and handling of components and software. *Provenance* means recorded origin, version, and integrity evidence. *Admission* means approval to introduce a component into an environment.

## 16. Research References

- National Institute of Standards and Technology (NIST), SP 800-204, *Security Strategies for Microservices-based Application Systems*, August 2019. [Publication record](https://csrc.nist.gov/pubs/sp/800/204/final)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, uploaded 2024-01-04. [Specification history](https://www.3gpp.org/dynareport/33501.htm)
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)

## 17. Technical Interview Questions

1. Which record proves component provenance?
2. Which record proves API authorization?
3. Why separate admission from runtime behavior?

## 18. Knowledge Check

1. Supplier shipment equals secure runtime? **No.**
2. Approved change equals effective config? **No.**
3. Producer denial proves supply-chain compromise? **No.**

## 19. Summary

Supply-chain and API security span provenance, admission, workload identity, configuration, and producer decisions. Each stage requires its own evidence.