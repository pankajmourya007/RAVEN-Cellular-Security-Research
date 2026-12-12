# Lesson 01: NAS and RRC Security

## 1. Learning Objectives

Distinguish NAS and RRC termination points. Match security-context claims to the correct layer, message, and procedure stage.

## 2. Introduction

A fictional UE receives a radio-configuration message, then a registration response is rejected. The investigator must determine whether the failure belongs to RRC at the gNB or NAS at the AMF.

## 3. Technical Background

Radio Resource Control (RRC) terminates between UE and gNB. Non-Access Stratum (NAS) mobility signaling terminates between UE and AMF. The gNB carries NAS inside the access path. TS 33.501 clause 6 describes relevant security procedures. Specific protection applies according to procedure stage, security context, and message type.

## 4. Architecture and Internal Working

The UE establishes RRC signaling with the gNB. NAS messages are forwarded through the gNB toward the AMF. Authentication and security-context establishment can affect later NAS protection. The gNB does not make the AMF registration decision.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE
  participant G as gNB
  participant A as AMF
  UE->>G: RRC signaling
  G->>A: NAS carried over access path
  A-->>UE: NAS registration outcome via gNB
  Note over UE,G: RRC terminates at gNB
  Note over UE,A: NAS terminates at AMF
```

## 6. Protocols and Interfaces Involved

RRC is an access-stratum protocol. NAS is the 5G mobility-management control protocol between UE and AMF. NGAP carries NAS transparently across N2. Each protocol has different security state and peer endpoints.

## 7. Security Mechanisms

NAS integrity and ciphering depend on established security context and procedure rules. Access-stratum protections are separate. Do not claim that a message was integrity-protected without identifying its layer, stage, and security-context state.

## 8. Attack Surface Analysis

| Protocol | Termination | Primary evidence |
| --- | --- | --- |
| RRC | gNB | Radio signaling outcome |
| NAS | AMF | Registration or session-management outcome |
| NGAP carriage | gNB to AMF | Transport outcome only |

## 9. Threat Model

An actor near the radio interface reaches RRC procedures. An actor with NAS-signaling reachability reaches the AMF procedure path. Prerequisites and observable evidence differ by layer.

## 10. Documented Vulnerabilities and Research

Basin et al. formally analyzed 5G AKA and identified security goals dependent on additional assumptions in the analyzed model. That is an academically demonstrated result for its scope. It does not prove an RRC defect or a deployed NAS failure.

## 11. Red Team Research Perspective

For each message claim, record protocol, endpoint, procedure, security-context state, and outcome. An N2 transport acknowledgment is not a NAS acceptance. An RRC configuration is not an AMF decision.

## 12. Detection and Defensive Controls

Monitor RRC failures, NAS outcomes by stage, authentication failures, and security-context errors separately. Protect signaling records and minimize subscriber identifiers.

## 13. Research Exercise

**Objective.** Classify four synthetic messages. Use TS 33.501 clause 6.

| Message | Layer and endpoint |
| --- | --- |
| Radio bearer configuration sent | RRC, gNB |
| Registration request received by AMF | NAS, AMF |
| NGAP container transported | N2 carriage |
| NAS registration accepted | AMF decision |

State which records prove transport, radio configuration, and registration acceptance.

## 14. Example Scenarios

If RRC succeeded but NAS registration failed, review AMF procedure and security-context records. If NAS succeeded but later service failed, move the investigation to session or forwarding evidence.

## 15. Important Terminology

*NAS* means Non-Access Stratum signaling between UE and AMF. *RRC* means Radio Resource Control between UE and gNB. *Security context* means established keys, algorithms, and counters for protected signaling.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which endpoint terminates NAS?
2. What evidence proves NAS integrity protection applied?
3. Why is NGAP transport not a registration decision?

## 18. Knowledge Check

1. Where does RRC terminate? **gNB.**
2. Where does NAS terminate? **AMF.**
3. Does RRC success prove registration? **No.**

## 19. Summary

Name the protocol, endpoint, stage, and security context before interpreting a signaling outcome.