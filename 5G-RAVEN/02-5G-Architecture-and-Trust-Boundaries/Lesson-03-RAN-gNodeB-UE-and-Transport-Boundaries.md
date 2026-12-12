# Lesson 03: RAN, gNodeB, UE, and Transport Boundaries

## 1. Learning Objectives

Trace UE, gNodeB, and transport decisions separately. Identify which records prove radio access, N2 control, and N3 forwarding outcomes.

## 2. Introduction

A fictional UE fails to establish data service near one cell. The radio link appears available, but application traffic does not reach the data network. The investigator must determine whether the failure occurred at the radio layer, the N2 control association, session establishment, or user-plane forwarding.

## 3. Technical Background

The gNodeB (gNB) provides NR radio access and connects to the 5G Core. The UE is subscriber equipment containing subscription credentials. Control signaling uses N2 toward the AMF. User traffic uses N3 toward the UPF. TS 38.300 describes NR and NG-RAN overall architecture; TS 23.501 describes the 5GS architecture.

## 4. Architecture and Internal Working

The UE establishes radio signaling with the gNB. RRC terminates at the gNB. NAS mobility signaling is carried through the gNB to the AMF. NGAP on N2 provides the transport association. Once a PDU session exists, user packets travel from gNB to UPF on N3. A healthy radio link proves only the radio stage.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <-->|NR radio<br/>RRC terminates at gNB| G[gNB]
  G <-->|N2 NGAP<br/>carries NAS| A[AMF]
  G <-->|N3 user traffic| U[UPF]
  U <-->|N6| D[Data network]
```

## 6. Protocols and Interfaces Involved

RRC operates between UE and gNB. NAS operates between UE and AMF and is carried over the access path. NGAP operates on N2. N3 carries GTP-U encapsulated user traffic toward the UPF. Each interface has a different termination point and decision maker.

## 7. Security Mechanisms

Access-stratum security protects radio signaling between UE and gNB after establishment. NAS security protects applicable UE-to-AMF signaling. N2 and N3 transport rely on operator network protections and applicable 3GPP security requirements. Presence of one protected interface does not prove protection at another.

## 8. Attack Surface Analysis

| Boundary | Decision maker | Evidence |
| --- | --- | --- |
| NR radio | gNB | Radio establishment outcome |
| NAS over access path | AMF | Registration outcome by stage |
| N2 association | gNB and AMF | Association state and NGAP outcome |
| N3 forwarding | UPF path | Session and forwarding outcome |

## 9. Threat Model

An actor able to originate access signaling may affect radio resources. An actor positioned on transport infrastructure affects a different boundary. Prerequisites and impacts differ. Signal availability alone establishes neither core compromise nor forwarding failure.

## 10. Documented Vulnerabilities and Research

Architecture documentation does not establish a product vulnerability. Basin et al. analyzed 5G AKA formally; that result does not prove a defect in a gNB, transport implementation, or N3 path.

## 11. Red Team Research Perspective

Name the failing stage before assigning cause. Pair radio records with AMF procedure records and UPF forwarding records using stated correlation keys. Record missing exports as unknown.

## 12. Detection and Defensive Controls

Monitor radio establishment, N2 association, NAS outcomes, session establishment, and N3 forwarding separately. Correlate cell, time interval, and procedure references with maintenance records before attributing failures to hostile activity.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 23.501 and TS 33.501 clause 6.

| Observation | Established conclusion |
| --- | --- |
| Radio link established | Radio stage only |
| NAS registration accepted | AMF registration stage |
| No N3 forwarding record supplied | Forwarding unknown |

Write one sentence per boundary and identify the missing evidence needed for a forwarding conclusion.

## 14. Example Scenarios

If radio and registration succeeded but no session record exists, review the session path next. If a session succeeded but forwarding is unknown, request UPF rule and forwarding evidence rather than repeating radio tests.

## 15. Important Terminology

*gNodeB* means the NR base station. *N2* means the NG-RAN to AMF control interface. *N3* means the NG-RAN to UPF user-plane interface.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What evidence proves N2 association health?
2. Why does NAS acceptance not prove N3 forwarding?
3. Which boundary owns an RRC failure?

## 18. Knowledge Check

1. Where does RRC terminate? **At the gNB.**
2. Where does NAS terminate? **At the AMF.**
3. Does radio success prove packet forwarding? **No.**

## 19. Summary

Separate radio, NAS, N2, session, and forwarding evidence. The first successful stage does not explain a later failure.