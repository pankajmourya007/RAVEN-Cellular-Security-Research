# Lesson 01: AMF, SMF, and UPF Security

## 1. Learning Objectives

Assign registration, session, and forwarding security decisions to AMF, SMF, and UPF. Identify the primary evidence for each function.

## 2. Introduction

A fictional subscriber registers but cannot reach a data network. The AMF, SMF, and UPF each control a different stage. The investigation proceeds by the first failed or unknown decision.

## 3. Technical Background

The AMF manages registration and mobility. The SMF manages PDU sessions and interacts with policy functions. The UPF forwards packets and enforces installed forwarding rules. TS 23.501 defines these roles; TS 33.501 defines applicable security procedures.

## 4. Architecture and Internal Working

The AMF records registration outcomes. The SMF decides session establishment and sends control instructions to the UPF. The UPF applies forwarding rules and carries traffic. Success at one stage does not prove success at the next.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> G[gNB] <--> A[AMF]
  A <--> S[SMF]
  S <-->|N4 PFCP| U[UPF]
  G <-->|N3| U
  U <--> D[Data network]
```

## 6. Protocols and Interfaces Involved

NAS terminates at the AMF. NGAP operates on N2. SMF-to-UPF control uses PFCP on N4. User traffic uses N3 toward the UPF. SBI interactions support applicable control functions.

## 7. Security Mechanisms

Each function requires authenticated peers where specified, operation authorization, input handling controls, and protected management. AMF evidence proves registration decisions. SMF evidence proves session decisions. UPF evidence proves rule and forwarding outcomes.

## 8. Attack Surface Analysis

| Function | Security decision | Primary evidence |
| --- | --- | --- |
| AMF | Registration and mobility | Procedure outcome |
| SMF | Session establishment | Session decision |
| UPF | Rule enforcement and forwarding | PFCP and forwarding outcomes |

## 9. Threat Model

A weakness in one function does not automatically compromise the others. Prerequisites include reachability and permission for that function's interfaces. Impact is limited to decisions that function controls unless additional evidence shows propagation.

## 10. Documented Vulnerabilities and Research

Function architecture does not prove a product flaw. Basin et al. analyzed 5G AKA formally; their result does not establish AMF, SMF, or UPF implementation defects.

## 11. Red Team Research Perspective

Trace the last successful decision and first unknown decision. Request evidence from that boundary. Do not test later stages until authorized scope and failure point are clear.

## 12. Detection and Defensive Controls

Monitor registration, authentication-support, session, PFCP, and forwarding outcomes separately. Alert on stage divergence after checking export completeness and change records.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 23.501 and TS 33.501.

| Outcome | Function |
| --- | --- |
| Registration accepted | AMF |
| Session denied by policy | SMF decision path |
| Packet forwarded | UPF path |

State which stage remains unknown if UPF records are unavailable.

## 14. Example Scenarios

If AMF registration succeeds and SMF denies the session, review subscription and policy inputs. If SMF succeeds but forwarding is unknown, request UPF evidence.

## 15. Important Terminology

*AMF* manages access and mobility. *SMF* manages sessions. *UPF* forwards packets.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which function owns registration outcome?
2. Which record proves UPF rule installation?
3. Why does session success not prove forwarding?

## 18. Knowledge Check

1. AMF or SMF manages registration? **AMF.**
2. Which function forwards packets? **UPF.**
3. Does registration prove session success? **No.**

## 19. Summary

AMF, SMF, and UPF decisions are sequential but distinct. Evidence must follow the first unknown stage.