# Lesson 03: Core and SBA Threats

## 1. Learning Objectives

Model core and SBA threats by function, interface, prerequisite, evidence, and impact without API exploitation guidance.

## 2. Introduction

A fictional producer denies an operation after discovery and peer validation succeed. The lesson distinguishes policy failure, identity failure, and unsupported exploitation claims.

## 3. Technical Background

Core functions expose SBIs. The NRF supports registration and discovery. Producers authenticate consumers and authorize operations. The NEF exposes controlled capabilities. Management and platform systems configure functions.

## 4. Architecture and Internal Working

A consumer discovers a producer, connects under the applicable transport profile, and requests an operation. The producer validates identity and authorization, applies schema and limits, then records allow or deny. A misconfigured permission is a potential weakness until authorized implementation evidence confirms it.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant C as Consumer
  participant N as NRF
  participant P as Producer
  C->>N: Discover service
  N-->>C: Producer profile
  Note over C,P: Discovery is not authorization
  C->>P: Operation request
  P-->>C: Allow or deny
```

## 6. Protocols and Interfaces Involved

SBIs may use HTTP/2 and TLS under the specified profile. OAuth 2.0 tokens and mTLS may support authentication and authorization where specified. N4 PFCP and N2 NGAP are separate core boundaries.

## 7. Security Mechanisms

Least-privilege authorization, certificate lifecycle management, token validation, schema enforcement, rate limits, network segmentation, and audit logging reduce risk. Each control requires its own evidence.

## 8. Attack Surface Analysis

| Threat surface | Prerequisite | Potential impact | Evidence |
| --- | --- | --- | --- |
| Excessive producer permission | Policy or mapping error | Unauthorized operation in scope | Producer decision record |
| Stale profile or trust material | Lifecycle failure | Misdirected or invalid peering | Inventory and validation outcome |
| NEF exposure error | Application authorization failure | Excess capability exposure | NEF decision log |
| Management-plane exposure | Excess administrative privilege | Configuration disruption | Audit and change records |
| Slice isolation failure | Cross-slice policy error | Unauthorized slice access | Per-slice decision records |

## 9. Threat Model

A compromised consumer workload, erroneous policy, or exposed management interface represents different actor positions. Impact depends on reachable operations, segmentation, and monitoring. This lesson provides no unauthorized-access procedure.

## 10. Documented Vulnerabilities and Research

No fictional scenario here is a CVE or product finding. Basin et al. formally analyzed 5G AKA; their result does not prove an SBA authorization flaw.

## 11. Red Team Research Perspective

Review synthetic policy, inventory, and decision records. Record consumer, producer, operation, identity outcome, authorization basis, and limitations. Do not contact real APIs.

## 12. Detection and Defensive Controls

Monitor unexpected consumers, profile changes, authorization denials, certificate errors, management anomalies, and cross-slice attempts. Alert on divergence from approved policy.

## 13. Research Exercise

**Objective.** Classify three synthetic core outcomes. Use TS 29.500 and TS 33.501.

| Outcome | Supported conclusion |
| --- | --- |
| Profile discovered | Discovery only |
| Peer validated | Transport authentication only |
| Export denied | Producer authorization decision |

State which outcome controls permission and what remains unvalidated.

## 14. Example Scenarios

If a stale NEF application permission allows a mock operation in supplied records, report a synthetic policy observation. Do not claim production data exposure without authorized implementation evidence.

## 15. Important Terminology

*SBA* means Service-Based Architecture. *Producer* provides a service. *Consumer* invokes it. *Least privilege* means granting only required operations.

## 16. Research References

- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)

## 17. Technical Interview Questions

1. Which decision controls SBA operation permission?
2. How does a management-plane finding differ from a producer finding?
3. What evidence proves slice isolation failure?

## 18. Knowledge Check

1. Discovery equals authorization? **No.**
2. Peer validation equals permission? **No.**
3. Does a policy error prove production access? **No.**

## 19. Summary

Core and SBA threats are function-specific. Prerequisites, evidence, and impact must be tied to the exact decision and scope.