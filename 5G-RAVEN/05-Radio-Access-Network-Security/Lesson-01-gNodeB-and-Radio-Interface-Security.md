# Lesson 01: gNodeB and Radio Interface Security

## 1. Learning Objectives

Separate radio access, RRC termination, NAS carriage, and N2/N3 outcomes. Identify gNB evidence limits.

## 2. Introduction

A fictional UE attaches to a cell but registration fails. The radio record proves access-stage activity only. The AMF record is needed for the registration decision.

## 3. Technical Background

The gNodeB (gNB) provides NR radio access. RRC terminates at the gNB. NAS terminates at the AMF and is carried through the access path. N2 connects NG-RAN to the AMF. N3 carries traffic to the UPF. TS 38.300 describes NR architecture; TS 23.501 describes 5GS.

## 4. Architecture and Internal Working

The UE establishes radio signaling with the gNB. The gNB forwards NAS over N2. After session establishment, user traffic traverses N3 to the UPF. Each stage has a different decision maker and record.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <-->|NR RRC| G[gNB]
  G <-->|N2 NGAP carries NAS| A[AMF]
  G <-->|N3 user traffic| U[UPF]
```

## 6. Protocols and Interfaces Involved

RRC operates between UE and gNB. NAS operates between UE and AMF. NGAP operates on N2. GTP-U commonly carries user traffic on N3.

## 7. Security Mechanisms

Access-stratum security protects applicable radio signaling. NAS security protects applicable UE-to-AMF signaling after context establishment. Transport safeguards protect N2 and N3. One layer's protection does not prove another layer's outcome.

## 8. Attack Surface Analysis

| Boundary | Decision maker | Evidence |
| --- | --- | --- |
| Radio access | gNB | Radio establishment outcome |
| RRC | gNB | RRC procedure outcome |
| NAS | AMF | Registration outcome |
| N3 | UPF path | Forwarding outcome |

## 9. Threat Model

Radio reachability, transport reachability, and core authorization are different actor positions. Prerequisites and observable evidence differ by boundary.

## 10. Documented Vulnerabilities and Research

Architecture does not establish a gNB product flaw. Basin et al. analyzed 5G AKA formally; their result does not prove radio-interface implementation behavior.

## 11. Red Team Research Perspective

Record cell, radio outcome, RRC outcome, NAS outcome, and forwarding outcome separately. Do not infer core decisions from radio records.

## 12. Detection and Defensive Controls

Monitor radio failures, RRC errors, NAS outcomes, N2 association, and N3 forwarding separately. Correlate maintenance and interference records before attribution.

## 13. Research Exercise

**Objective.** Classify three synthetic outcomes. Use TS 38.300 and TS 33.501.

| Outcome | Supported conclusion |
| --- | --- |
| Radio link established | Access stage only |
| RRC configuration completed | gNB radio stage |
| NAS registration accepted | AMF decision |

State which conclusion remains unknown without session records.

## 14. Example Scenarios

If radio and RRC succeed but NAS fails, review AMF procedure records. If NAS succeeds but traffic stops, review session and forwarding evidence.

## 15. Important Terminology

*gNodeB* means the NR base station. *RRC* means Radio Resource Control. *NG-RAN* means Next Generation Radio Access Network.

## 16. Research References

- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*. [Specification history](https://www.3gpp.org/dynareport/38300.htm)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. Which endpoint terminates RRC?
2. What does radio success prove?
3. Which record proves registration?

## 18. Knowledge Check

1. RRC terminates at AMF? **No, at gNB.**
2. Does radio success prove NAS acceptance? **No.**
3. Which interface connects gNB to AMF? **N2.**

## 19. Summary

Keep radio, RRC, NAS, and forwarding evidence separate. The gNB record proves only its own stage.