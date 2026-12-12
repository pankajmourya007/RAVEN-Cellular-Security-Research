# Lesson 01: Core Attack Surface Inventory

## 1. Learning Objectives

Inventory 5G Core functions, interfaces, and decision owners. Record evidence appropriate to each surface.

## 2. Introduction

A fictional operator maps its core before an authorized assessment. The inventory identifies functions and interfaces but does not claim vulnerabilities.

## 3. Technical Background

The 5G Core includes AMF, SMF, UPF, AUSF, UDM, UDR, NRF, PCF, NSSF, and NEF. Control functions communicate through SBIs. The UPF is controlled through N4 and forwards traffic through N3 and N6. TS 23.501 defines the architecture.

## 4. Architecture and Internal Working

Each function owns defined decisions. The inventory records function, interface, peer, data class, authorization owner, and available evidence. Reachability is a precondition to investigate, not proof of exploitability.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <--> G[gNB] <--> A[AMF]
  A <--> AU[AUSF UDM UDR]
  A <--> S[SMF] <--> U[UPF]
  A <--> N[NRF PCF NSSF]
  APP[Authorized application] <--> NE[NEF]
```

## 6. Protocols and Interfaces Involved

NAS terminates at the AMF. NGAP operates on N2. PFCP operates on N4. GTP-U carries user traffic on N3. SBIs support control-function interactions.

## 7. Security Mechanisms

Peer authentication, operation authorization, data minimization, audit logging, and segmentation protect each surface. Controls must be verified per interface.

## 8. Attack Surface Analysis

| Surface | Decision owner | Primary evidence |
| --- | --- | --- |
| Registration | AMF | Procedure outcome |
| Authentication support | AUSF/UDM | Outcome record |
| Discovery | NRF | Profile response |
| Session | SMF | Session decision |
| Forwarding | UPF | Rule and forwarding outcomes |
| Exposure | NEF | Application authorization decision |

## 9. Threat Model

A compromised or misconfigured function affects its own decisions first. Propagation requires additional evidence. Inventory entries are hypotheses for scoped review, not findings.

## 10. Documented Vulnerabilities and Research

Architecture inventory does not establish product defects. Basin et al. analyzed 5G AKA formally; their result does not inventory or prove core implementation flaws.

## 11. Red Team Research Perspective

Build the inventory from architecture documents and authorized configuration exports. Record version, owner, interface, peer, data class, and evidence source.

## 12. Detection and Defensive Controls

Maintain authoritative inventories, monitor unexpected interfaces and relationships, and review function changes. Alert on divergence between intended and observed connectivity.

## 13. Research Exercise

**Objective.** Inventory six synthetic core surfaces. Use TS 23.501 and ATTACK-SURFACE-MAP.md.

For each surface, record function, interface, decision owner, data class, and evidence source. Mark unknown owners as unknown.

## 14. Example Scenarios

If NEF exposure appears without an owner, the inventory finding is incomplete accountability. It is not evidence of unauthorized access.

## 15. Important Terminology

*Attack surface* means reachable functions, interfaces, and data that require security decisions. *Inventory* means the authoritative list of those elements. *Decision owner* means the function accountable for an outcome.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What belongs in a core inventory?
2. Why is reachability not a vulnerability?
3. Who owns the NEF authorization decision?

## 18. Knowledge Check

1. Inventory proves exploitability? **No.**
2. Which function forwards packets? **UPF.**
3. Which function supports discovery? **NRF.**

## 19. Summary

A core inventory maps functions, interfaces, owners, and evidence. It scopes research without overstating risk.