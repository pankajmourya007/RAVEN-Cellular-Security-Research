# Lesson 02: NGAP, N2, and N3

## 1. Learning Objectives

Separate NGAP control transport from NAS decisions and N3 user-plane forwarding. Identify the evidence each interface can provide.

## 2. Introduction

A fictional gNB has an active N2 association, and the AMF accepts registration. Application traffic still fails. The investigator must determine whether the problem lies in session establishment, N3 transport, or the UPF.

## 3. Technical Background

Next Generation Application Protocol (NGAP) operates on N2 between NG-RAN and AMF. N2 carries NAS transparently and associated control signaling. N3 carries user-plane traffic between gNB and UPF, commonly using GTP-U encapsulation. TS 23.501 and TS 33.501 define the architecture and security context.

## 4. Architecture and Internal Working

The gNB and AMF maintain the N2 association. NAS messages traverse that association. After session establishment, user packets traverse N3 to the UPF. An active N2 association proves control reachability, not session authorization or packet forwarding.

## 5. Architecture Diagram

```mermaid
flowchart LR
  G[gNB] <-->|N2 NGAP control| A[AMF]
  G <-->|N3 GTP-U user traffic| U[UPF]
  A <--> S[SMF]
  S <-->|N4 control| U
  U <--> D[Data network]
```

## 6. Protocols and Interfaces Involved

NGAP is the N2 application protocol. NAS terminates at the AMF and is carried as a payload across the access path. Packet Forwarding Control Protocol (PFCP) controls the UPF on N4. GTP-U carries encapsulated user traffic on N3.

## 7. Security Mechanisms

Control and user interfaces require appropriate network protections, peer authentication, and authorization according to the applicable profile. Transport success on N2 does not prove NAS acceptance. N3 packet presence does not prove correct UPF policy enforcement.

## 8. Attack Surface Analysis

| Interface | Decision or carriage | Evidence |
| --- | --- | --- |
| N2 NGAP | Control association and NAS carriage | Association and procedure transport outcome |
| NAS | AMF registration decision | Registration outcome |
| N3 GTP-U | User traffic path | Forwarding-path outcome |
| N4 PFCP | SMF control of UPF | Rule installation outcome |

## 9. Threat Model

An actor with N2 reachability affects control transport. An actor affecting N3 affects the user path. Prerequisites, decision makers, and impacts differ. Neither position alone establishes core compromise.

## 10. Documented Vulnerabilities and Research

Interface architecture does not establish a product defect. Basin et al. analyzed 5G AKA formally; their result does not prove NGAP, GTP-U, or UPF implementation behavior.

## 11. Red Team Research Perspective

Record interface, peer identities, procedure reference, and outcome for every claim. Keep transport acknowledgments, NAS decisions, session decisions, rule installation, and forwarding in separate columns.

## 12. Detection and Defensive Controls

Monitor N2 association changes, NGAP errors, NAS outcomes, session outcomes, PFCP rule outcomes, and N3 forwarding indicators separately. Correlate maintenance and configuration changes before attributing anomalies.

## 13. Research Exercise

**Objective.** Classify four synthetic outcomes. Use TS 23.501 and TS 33.501.

| Outcome | Interface conclusion |
| --- | --- |
| N2 association active | Control reachability |
| NAS registration accepted | AMF decision |
| UPF rule installed | N4 control outcome |
| Packet reached data network | Forwarding outcome |

State which outcome is missing if only N2 and NAS records are supplied.

## 14. Example Scenarios

If N2 and NAS succeed but no PFCP rule record exists, the session path remains unknown. If rules succeed but traffic stops, request UPF and N3 forwarding evidence.

## 15. Important Terminology

*NGAP* means Next Generation Application Protocol on N2. *N2* means NG-RAN to AMF control. *N3* means NG-RAN to UPF user plane.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What does an active N2 association prove?
2. Which record proves registration acceptance?
3. Which interface controls UPF rules?

## 18. Knowledge Check

1. Does N2 transport prove NAS acceptance? **No.**
2. What protocol controls the UPF from the SMF? **PFCP on N4.**
3. What carries user traffic on N3? **GTP-U encapsulation.**

## 19. Summary

Separate control transport, NAS decisions, session control, and user forwarding. Each interface proves a different outcome.