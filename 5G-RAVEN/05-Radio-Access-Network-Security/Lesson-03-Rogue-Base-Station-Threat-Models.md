# Lesson 03: Rogue Base Station Threat Models

## 1. Learning Objectives

Model rogue-base-station risk by prerequisites, observable evidence, and defensive controls without operational deployment guidance.

## 2. Introduction

Reports describe unexpected cell behavior in a fictional area. The investigator must distinguish legitimate network changes, interference, misconfiguration, and an unauthorized transmitter hypothesis.

## 3. Technical Background

A UE selects radio resources based on broadcast and signaling information. A rogue base station threat model assumes an unauthorized transmitter presents itself as legitimate access infrastructure. 5G identity protection and authentication procedures reduce certain permanent-identity exposures, but radio availability and signaling integrity remain defense-in-depth concerns.

## 4. Architecture and Internal Working

The UE interacts with a radio transmitter. If the transmitter is not an authorized gNB, its claims lack operator authorization. Legitimate registration still requires core-network procedures through authorized infrastructure. Evidence must connect observed radio behavior to authenticated network outcomes before assigning impact.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <-->|Observed radio| X[Unverified transmitter claim]
  UE <-->|Authorized NR| G[Authorized gNB]
  G <--> A[AMF]
  X -.->|No authorized core decision| Q[Evidence required]
```

## 6. Protocols and Interfaces Involved

Radio broadcast and RRC procedures are observable at the access layer. NAS terminates at the AMF. Authentication involves authorized serving and home functions. A radio observation does not prove NAS acceptance.

## 7. Security Mechanisms

SUCI conceals the permanent subscription identifier in applicable initial procedures. Primary authentication protects subscription authority. Operators monitor cell inventories, radio anomalies, registration outcomes, and interference reports.

## 8. Attack Surface Analysis

| Observation | What it proves | What remains unknown |
| --- | --- | --- |
| Unexpected cell identifier | Radio claim observed | Authorization and core impact |
| Registration failure increase | Service symptom | Cause |
| No AMF acceptance record | No established registration | Whether rogue radio was involved |

## 9. Threat Model

Prerequisites in non-operational terms include local radio reachability and a UE willing to interact with an unverified transmitter. Potential objectives include identity solicitation, service denial, or signaling confusion. Impact depends on UE behavior, network authentication, monitoring, and recovery. No deployment procedure is provided.

## 10. Documented Vulnerabilities and Research

Published 5G identity-privacy research examines permanent-identifier exposure and mitigations. Basin et al. formally analyzed 5G AKA assumptions. Neither establishes that a particular observed cell is rogue or that a deployed product is compromised.

## 11. Red Team Research Perspective

Correlate authorized cell inventory, radio observations, AMF outcomes, interference reports, and physical-site records. Grade “rogue transmitter” as unverified until authorized infrastructure is excluded and core evidence is assessed.

## 12. Detection and Defensive Controls

Operators monitor unauthorized cells, abnormal registration patterns, radio interference, and authentication failures. Subscribers should use updated devices and report suspected cellular anomalies through operator channels. Research must remain in authorized, contained environments.

## 13. Research Exercise

**Objective.** Classify a synthetic anomaly. Use TS 33.501 and RESEARCH-METHODOLOGY.md.

| Evidence | Classification |
| --- | --- |
| Cell not in authorized inventory | Unverified anomaly |
| No AMF registrations through cell | No core acceptance established |
| Maintenance record missing | Cause unknown |

Write the falsifying evidence needed to reject the rogue-transmitter hypothesis.

## 14. Example Scenarios

If the cell is added to the authorized inventory and AMF records match a maintenance window, reject the rogue hypothesis. If inventory and core records exclude authorization, escalate through operator security procedures.

## 15. Important Terminology

*Rogue base station* means an unauthorized transmitter claiming legitimate access infrastructure. *SUCI* means Subscription Concealed Identifier. *Cell inventory* means the authorized record of deployed radio sites.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*. [Specification history](https://www.3gpp.org/dynareport/38300.htm)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What evidence distinguishes an unverified cell from an authorized cell?
2. Does SUCI eliminate all radio privacy risk? **No.**
3. Why does radio observation not prove core compromise?

## 18. Knowledge Check

1. Does an unknown cell prove rogue operation? **No.**
2. Which function makes registration decisions? **AMF.**
3. Does SUCI reveal the SUPI directly? **No.**

## 19. Summary

Treat rogue-base-station claims as hypotheses. Correlate inventory, radio, registration, and maintenance evidence before assigning cause or impact.