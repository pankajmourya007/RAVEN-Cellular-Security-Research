# Lesson 04: Open5GS, free5GC, UERANSIM, and srsRAN

## 1. Learning Objectives

Distinguish open-source 5G Core implementations, UE/RAN simulation, and software-radio RAN suites. State the evidence limits of each.

## 2. Introduction

A fictional teaching environment uses different projects for core, UE/RAN simulation, and radio-access research. Each project models a different part of the system. Results from one component do not automatically describe another component or a deployed network.

## 3. Technical Background

Open5GS describes itself as an open-source implementation for 5G Core and Evolved Packet Core. free5GC describes itself as an open-source 5G core-network implementation. UERANSIM describes itself as an open-source 5G UE and RAN (gNodeB) simulator and states that the NR radio interface is simulated rather than a complete physical-layer implementation. The srsRAN website describes legacy open-source 4G and 5G software-radio suites and states that the srsRAN Project is now the OCUDU Project. Project documentation is descriptive evidence, not 3GPP normative text.

## 4. Architecture and Internal Working

A core implementation provides some or all network functions and records their decisions. A UE/RAN simulator represents endpoints and procedures without reproducing every physical-radio property. A software-radio suite connects digital radio processing with network functions in an authorized test configuration. Component versions, supported features, and configuration determine what an observation means.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UEUERANSIM[UERANSIM UE and RAN simulation] <--> CORE[Isolated Open5GS or free5GC core]
  SRS[srsRAN software-radio research component] <--> CORE
  ISO[Authorization and network isolation] <--> UEUERANSIM
  ISO <--> SRS
  ISO <--> CORE
```

## 6. Protocols and Interfaces Involved

Depending on the project and enabled features, records may concern NAS, RRC, NGAP, PFCP, GTP-U, and service-based interfaces. Fidelity varies. A simulated interface does not prove physical-layer or production behavior.

## 7. Security Mechanisms

Authorized isolation, synthetic identities, controlled credentials, access control, version inventory, and protected logs are required. Open-source availability does not prove secure configuration or complete standards conformance.

## 8. Attack Surface Analysis

| Project category | Research value | Evidence limit |
| --- | --- | --- |
| 5G Core implementation | Signed procedure and NF decision records in a test environment | Not a commercial deployment claim |
| UE/RAN simulator | UE and gNodeB procedure observation | Partial radio simulation |
| Software-radio RAN suite | Radio-stack research in authorized containment | Hardware, driver, and configuration dependent |

## 9. Threat Model

The main risks are accidental public-network exposure, use of real credentials, unauthorized radiation, and overgeneralizing test results. Mitigation is written authorization, isolation, containment, and synthetic data.

## 10. Documented Vulnerabilities and Research

Project home pages establish each project’s self-description only. They do not establish vulnerabilities or standards conformance for a particular release. Product claims require version-specific advisories, records, or authorized scoped evidence.

## 11. Red Team Research Perspective

Record project, version, enabled features, component topology, synthetic identities, interface records, and limitations. Compare behavior with the applicable 3GPP release rather than treating an implementation as the standard.

## 12. Detection and Defensive Controls

Maintain inventories of test components and versions, verify isolation, protect logs and credentials, monitor unexpected network paths, and archive evidence under authorization.

## 13. Research Exercise

**Objective.** Classify three synthetic observations. Use the project references and TS 23.501.

| Observation | Supported conclusion |
| --- | --- |
| Simulator records registration acceptance | Simulated UE/RAN and test-core stage |
| Core implementation denies a session | Test-core session decision |
| Software-radio component receives samples | Authorized test-component stage |

State why none proves behavior in a commercial operator network.

## 14. Example Scenarios

If a simulator completes registration but the test core has no session record, report the registration stage only. Do not infer PDU-session or forwarding success.

## 15. Important Terminology

*UE* means User Equipment. *RAN* means Radio Access Network. *Simulator* means software representing selected system behavior. *Test core* means an isolated core implementation used for authorized study.

## 16. Research References

- Open5GS, *Open5GS*. [Project website](https://open5gs.org/)
- free5GC, *free5GC*. [Project website](https://free5gc.org/)
- UERANSIM, *Open source 5G UE and RAN (gNodeB) implementation*. [Project repository](https://github.com/aligungr/UERANSIM)
- srsRAN Project, *srsRAN Project – Open Source RAN*. [Project website](https://www.srsran.com/)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)

## 17. Technical Interview Questions

1. Which projects primarily provide core functions?
2. What does UERANSIM’s simulation limit mean?
3. Why does a test-core outcome not prove operator behavior?

## 18. Knowledge Check

1. Open-source implementation equals production network? **No.**
2. Simulator implements the complete physical layer? **No, per its project description.**
3. srsRAN website currently uses which project-transition wording? **It states srsRAN Project is now OCUDU.**

## 19. Summary

Open5GS and free5GC represent core implementations, UERANSIM represents simulated UE/RAN endpoints, and srsRAN represents software-radio RAN research. Each result remains component-, version-, and environment-specific.