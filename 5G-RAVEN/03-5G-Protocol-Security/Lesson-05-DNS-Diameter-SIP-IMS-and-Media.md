# Lesson 05: DNS, Diameter, SIP, IMS, and Media

## 1. Learning Objectives

Separate name resolution, legacy authentication signaling, IMS session control, and media transport. Identify the evidence each protocol can prove.

## 2. Introduction

A fictional voice service fails after a number rewrite. The investigator receives DNS, Diameter, SIP, and RTP records from different systems. Each record proves a different stage; none proves the whole call by itself.

## 3. Technical Background

DNS resolves names to network locations. Diameter historically supports authentication, authorization, and accounting interactions in legacy and interworking contexts. SIP signals multimedia sessions. IMS uses SIP-based control for IP multimedia services. RTP carries media streams, with RTCP providing control and quality feedback.

## 4. Architecture and Internal Working

A UE or application may resolve a service name, authenticate through applicable IMS procedures, establish a SIP session, and exchange RTP media. Each component records its own decision. A DNS answer proves resolution at that time. A SIP response proves a signaling stage. RTP packets prove media carriage on a path, not user identity or authorization by themselves.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE or application] --> DNS[DNS]
  UE --> IMS[IMS SIP control]
  IMS -->|Diameter where applicable| AAA[AAA or subscription functions]
  IMS <-->|SIP signaling| Peer[IMS peer]
  UE <-->|RTP media| Peer
  Peer <-->|RTCP feedback| UE
```

## 6. Protocols and Interfaces Involved

DNS supports name resolution. Diameter supports specified authentication and policy interactions. SIP establishes and manages sessions. IMS applies SIP within operator multimedia architecture. RTP carries real-time media payloads and RTCP carries control feedback.

## 7. Security Mechanisms

Controls differ by protocol: protected DNS transport where configured, authenticated Diameter peers, SIP and IMS authentication and authorization, and media-path protections. A record from one protocol does not prove another protocol's security outcome.

## 8. Attack Surface Analysis

| Protocol | Evidence it can provide | Limit |
| --- | --- | --- |
| DNS | Name-to-address resolution | Does not prove service authorization |
| Diameter | Authentication or policy interaction | Does not prove SIP session outcome |
| SIP/IMS | Session signaling stage | Does not prove media delivery |
| RTP/RTCP | Media carriage and feedback | Does not prove subscriber identity alone |

## 9. Threat Model

An actor positioned at resolution, signaling, or media infrastructure reaches different assets. Prerequisites and impacts are protocol-specific. Legacy Diameter evidence cannot be transferred to a 5G SBI claim without interface-specific proof.

## 10. Documented Vulnerabilities and Research

Protocol use does not establish a vulnerability. Basin et al. analyzed 5G AKA; their result does not prove DNS, Diameter, SIP, IMS, or RTP implementation behavior.

## 11. Red Team Research Perspective

Name the protocol, peer, session reference, and decision for every claim. Correlate records only with stated keys and time windows. Mark missing protocol records as unknown.

## 12. Detection and Defensive Controls

Monitor resolution failures, authentication errors, SIP response patterns, session anomalies, and media-path failures separately. Minimize subscriber and content data in retained records.

## 13. Research Exercise

**Objective.** Classify four synthetic records. Use TS 23.501 for 5GS context and TS 33.501 for security boundaries.

| Record | Supported conclusion |
| --- | --- |
| DNS answer returned | Resolution succeeded |
| Authentication interaction completed | AAA stage only |
| SIP invitation accepted by peer | Signaling stage |
| RTP packets observed | Media carriage on observed path |

State which end-to-end call conclusion remains unsupported without correlated records.

## 14. Example Scenarios

If DNS and SIP succeed but RTP is absent, investigate media negotiation and path evidence. If RTP flows but authentication failed, do not treat media carriage as proof of authorized identity.

## 15. Important Terminology

*IMS* means IP Multimedia Subsystem. *SIP* means Session Initiation Protocol. *RTP* means Real-time Transport Protocol. *RTCP* means RTP Control Protocol.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What does a DNS answer prove?
2. Does SIP acceptance prove RTP delivery?
3. Why cannot Diameter evidence prove an SBI authorization outcome?

## 18. Knowledge Check

1. Does DNS resolution prove IMS authorization? **No.**
2. Does RTP carriage prove subscriber identity? **No.**
3. Which protocol signals IMS sessions? **SIP.**

## 19. Summary

Keep resolution, authentication, signaling, and media evidence separate. End-to-end conclusions require correlated records from each relevant stage.