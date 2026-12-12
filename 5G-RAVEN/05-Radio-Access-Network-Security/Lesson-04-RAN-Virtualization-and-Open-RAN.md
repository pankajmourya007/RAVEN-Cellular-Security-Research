# Lesson 04: RAN Virtualization and Open RAN

## 1. Learning Objectives

Separate traditional RAN, virtualized RAN, and Open RAN interfaces. Attribute radio decisions to the correct component.

## 2. Introduction

A fictional operator virtualizes parts of its RAN and adopts an open interface model. A radio failure could arise in radio units, distributed functions, controllers, or transport. Component-level evidence prevents a generic “RAN failure” conclusion.

## 3. Technical Background

Traditional gNB functions may be proprietary and integrated. Virtualized RAN places some functions on general-purpose compute. Open RAN specifies open interfaces among components from multiple suppliers. O-RAN Alliance specifications define relevant architecture and interfaces. 3GPP TS 38.300 remains the NG-RAN architecture reference.

## 4. Architecture and Internal Working

Radio units handle radio-frequency functions. Distributed and central units host varying protocol and processing functions. Controllers may optimize or manage resources. Open interfaces carry control, management, and user-plane-related traffic according to the split. Each component records its own decisions.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> RU[Radio unit]
  RU <--> DU[Distributed unit]
  DU <--> CU[Central unit]
  CU <--> AMF[AMF]
  RIC[RAN intelligent controller] <--> DU
  RIC <--> CU
```

## 6. Protocols and Interfaces Involved

3GPP interfaces support UE-to-RAN, RAN-to-core, and internal RAN functions according to the selected functional split. O-RAN specifications define open interfaces and control loops. Interface names and versions must be recorded before comparison.

## 7. Security Mechanisms

Component authentication, interface protection, software integrity, management access control, and controller authorization are distinct controls. Openness of an interface specification does not prove a secure implementation.

## 8. Attack Surface Analysis

| Component | Decision or function | Evidence |
| --- | --- | --- |
| Radio unit | RF transmission and reception | Radio health record |
| Distributed unit | Lower-layer processing | Processing outcome |
| Central unit | Higher-layer radio control | RRC or session-related outcome |
| Controller | Optimization or policy guidance | Control decision record |

## 9. Threat Model

A compromised controller, distributed unit, or management component reaches different assets. Prerequisites include interface reachability and excessive permission. Impact depends on the controlled functions and segmentation.

## 10. Documented Vulnerabilities and Research

Open interfaces increase interoperability and multivendor assurance questions; they do not by themselves establish a vulnerability. Basin et al. analyzed 5G AKA formally and did not evaluate Open RAN implementations.

## 11. Red Team Research Perspective

Name vendor, component, software version, functional split, interface, and decision for every claim. Separate physical radio evidence from controller policy evidence.

## 12. Detection and Defensive Controls

Inventory components and versions, authenticate interfaces, monitor controller decisions, validate software integrity, and alert on unexpected component relationships or management access.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 38.300 and the cited O-RAN architecture reference.

| Outcome | Supported component conclusion |
| --- | --- |
| Radio signal received | Radio-unit stage |
| RRC procedure completed | Central-unit or relevant RAN stage |
| Controller issued optimization hint | Controller decision only |

State why the controller hint does not prove RRC or NAS outcome.

## 14. Example Scenarios

If radio reception succeeds but RRC fails, review distributed and central unit records. If a controller hint changes but registration is unchanged, report the controller decision without claiming a service impact.

## 15. Important Terminology

*Open RAN* means RAN architecture using open specifications and multivendor components. *Distributed unit* hosts part of gNB processing. *Central unit* hosts higher-layer gNB functions.

## 16. Research References

- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*. [Specification history](https://www.3gpp.org/dynareport/38300.htm)
- O-RAN Alliance, *O-RAN Architecture Description*. [O-RAN specifications](https://www.o-ran.org/specifications)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. Which component terminates RRC in a stated split?
2. Why does an open interface not prove secure implementation?
3. What evidence proves a controller caused a radio outcome?

## 18. Knowledge Check

1. Open RAN equals secure by specification? **No.**
2. Does a controller hint prove NAS acceptance? **No.**
3. Which record proves radio reception? **Radio-unit health record.**

## 19. Summary

Virtualized and open RAN designs distribute decisions across components. Attribute each outcome to its component, interface, and version.