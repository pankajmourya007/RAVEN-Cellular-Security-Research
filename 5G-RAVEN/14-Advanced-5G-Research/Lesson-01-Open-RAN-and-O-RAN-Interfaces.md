# Lesson 01: Open RAN and O-RAN Interfaces

## 1. Learning Objectives

Distinguish integrated RAN, virtualized RAN, and Open RAN. Attribute each radio decision to its component and interface version.

## 2. Introduction

A fictional operator uses multivendor RAN components. A radio outcome could originate in a radio unit, distributed unit, central unit, or controller. Open specifications improve interoperability; they do not prove secure implementation.

## 3. Technical Background

The O-RAN ALLIANCE states that its specifications define interfaces, functions, and processes for open, intelligent, virtualized, and interoperable RANs. 3GPP TS 38.300 describes NR and NG-RAN architecture. The applicable functional split and specification versions determine component responsibilities.

## 4. Architecture and Internal Working

Radio units handle radio-frequency functions. Distributed and central units host selected gNB processing. Controllers may provide optimization or management functions. Each component records its own decisions and health outcomes.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> RU[Radio unit]
  RU <--> DU[Distributed unit]
  DU <--> CU[Central unit]
  CU <--> AMF[AMF]
  RIC[RAN controller] <--> DU
  RIC <--> CU
  MGMT[Management] <--> RU
  MGMT <--> DU
  MGMT <--> CU
```

## 6. Protocols and Interfaces Involved

3GPP interfaces support UE, RAN, and core interactions. O-RAN specifications define open interfaces and control relationships. Exact interface names, versions, and security profiles are deployment evidence.

## 7. Security Mechanisms

Component authentication, interface protection, software integrity, management access control, controller authorization, and audit logging are separate controls. An open interface specification does not certify an implementation.

## 8. Attack Surface Analysis

| Component | Decision | Evidence |
| --- | --- | --- |
| Radio unit | RF transmission and reception | Radio health record |
| Distributed unit | Lower-layer processing | Processing outcome |
| Central unit | Higher-layer radio control | RRC-related outcome by split |
| Controller | Optimization or policy guidance | Control decision record |
| Management | Configuration and lifecycle | Change and audit records |

## 9. Threat Model

A compromised component or excessive controller permission reaches different assets. Prerequisites include interface reachability and authorization failure. Impact depends on component authority and segmentation.

## 10. Documented Vulnerabilities and Research

O-RAN architecture does not establish a product vulnerability. Basin et al. analyzed 5G AKA formally and did not evaluate Open RAN implementations.

## 11. Red Team Research Perspective

Record vendor, component, software version, functional split, interface, specification version, and decision. Separate radio, controller, management, and core evidence.

## 12. Detection and Defensive Controls

Inventory components and versions, authenticate interfaces, monitor controller decisions, validate software integrity, and alert on unexpected component relationships.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 38.300 and the O-RAN specifications page.

| Outcome | Supported conclusion |
| --- | --- |
| Radio signal received | Radio-unit stage |
| Controller issued guidance | Controller decision only |
| RRC procedure completed | Relevant RAN component stage |

State why controller guidance does not prove NAS acceptance.

## 14. Example Scenarios

If radio reception succeeds but RRC fails, review distributed and central unit records. If a controller hint changes without registration changes, report the controller decision without claiming service impact.

## 15. Important Terminology

*Open RAN* means RAN based on open specifications and multivendor components. *Distributed unit* hosts part of gNB processing. *Central unit* hosts higher-layer gNB functions.

## 16. Research References

- O-RAN ALLIANCE, *O-RAN Specifications*. [Specifications page](https://www.o-ran.org/specifications)
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*. [Specification history](https://www.3gpp.org/dynareport/38300.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. Which component owns a stated RRC outcome?
2. Why does openness not prove security?
3. What evidence links a controller decision to a radio outcome?

## 18. Knowledge Check

1. Open interface equals secure implementation? **No.**
2. Controller hint equals NAS acceptance? **No.**
3. Must interface versions be recorded? **Yes.**

## 19. Summary

Open RAN distributes RAN decisions across components and interfaces. Attribute outcomes to component, version, and evidence.