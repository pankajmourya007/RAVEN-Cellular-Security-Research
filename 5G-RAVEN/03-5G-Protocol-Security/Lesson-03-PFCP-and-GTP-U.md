# Lesson 03: PFCP and GTP-U

## 1. Learning Objectives

Separate PFCP control decisions from GTP-U packet carriage. Identify which records prove rule installation and forwarding.

## 2. Introduction

A fictional subscriber has an accepted session, but packets stop before the data network. The investigator must determine whether the SMF installed rules in the UPF or whether forwarding failed after installation.

## 3. Technical Background

Packet Forwarding Control Protocol (PFCP) operates on N4 between the Session Management Function (SMF) and User Plane Function (UPF). GPRS Tunnelling Protocol for the user plane (GTP-U) carries encapsulated user traffic, including on N3. TS 23.501 defines the architecture. PFCP controls forwarding behavior; GTP-U carries packets.

## 4. Architecture and Internal Working

The SMF decides session state and sends PFCP instructions to the UPF. The UPF acknowledges applicable rule operations. Subscriber packets then traverse the gNB-to-UPF path and onward to the data network. A session decision, a PFCP acknowledgment, and packet forwarding are three distinct outcomes.

## 5. Architecture Diagram

```mermaid
flowchart LR
  S[SMF] <-->|N4 PFCP control| U[UPF]
  G[gNB] <-->|N3 GTP-U user traffic| U
  U <-->|N6| D[Data network]
  S -.->|Session decision| U
```

## 6. Protocols and Interfaces Involved

PFCP supports node association, session rules, and related control operations between SMF and UPF. GTP-U encapsulates user packets between tunnel endpoints such as gNB and UPF. Neither protocol proves the other protocol's outcome.

## 7. Security Mechanisms

N4 requires protected control relationships, authenticated peers where specified, and strict authorization. N3 traffic requires appropriate transport and forwarding safeguards. A PFCP acknowledgment proves a control outcome, not packet delivery. GTP-U carriage proves packet movement on that path, not correct session authorization.

## 8. Attack Surface Analysis

| Interface | Outcome proved | Outcome not proved |
| --- | --- | --- |
| N4 PFCP | UPF rule operation | End-to-end packet delivery |
| N3 GTP-U | User traffic carriage on path | Session authorization |
| SMF policy path | Session decision | UPF rule behavior |

## 9. Threat Model

An actor positioned to send unauthorized control instructions is a different position from an actor able to inject or alter user-plane packets. Prerequisites and impacts differ. Reachability alone establishes neither capability.

## 10. Documented Vulnerabilities and Research

Protocol architecture does not establish a product vulnerability. Basin et al. analyzed 5G AKA formally; that result does not prove PFCP or GTP-U implementation behavior.

## 11. Red Team Research Perspective

Record session reference, PFCP operation, UPF response, and forwarding observation as separate fields. If forwarding records are absent, grade packet delivery unknown.

## 12. Detection and Defensive Controls

Monitor PFCP association failures, rule rejections, session-rule divergence, tunnel errors, and forwarding anomalies separately. Correlate UPF changes and capacity events before attributing packet loss.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 23.501 and TS 33.501.

| Outcome | Supported conclusion |
| --- | --- |
| Session accepted by SMF | Control decision only |
| UPF acknowledged rule installation | N4 outcome |
| Packet observed at data network | Forwarding outcome |

Identify the missing conclusion when only the first two records are supplied.

## 14. Example Scenarios

If the session and PFCP rule succeeded but traffic stopped, investigate N3 path and UPF forwarding records. If PFCP rejected the rule, review the SMF-to-UPF control path first.

## 15. Important Terminology

*PFCP* means Packet Forwarding Control Protocol on N4. *GTP-U* means the user-plane tunnelling protocol carrying subscriber packets. *Rule installation* means programming forwarding behavior in the UPF.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which record proves UPF rule installation?
2. Does PFCP acknowledgment prove packet delivery?
3. What does GTP-U carriage prove about session authorization?

## 18. Knowledge Check

1. Which protocol controls the UPF from the SMF? **PFCP.**
2. Which protocol carries user packets on N3? **GTP-U.**
3. Does session acceptance prove forwarding? **No.**

## 19. Summary

Keep session decisions, PFCP rule outcomes, and GTP-U forwarding evidence separate. Each interface proves a different result.