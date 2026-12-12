# Lesson 05: Telecom Threat Models

## 1. Learning Objectives

Write a telecom threat model that a reviewer can falsify. Separate actor position, prerequisites, asset, and impact. Grade each resulting claim using RESEARCH-METHODOLOGY.md.

## 2. Introduction

A fictional operator, Alder Mobile, receives three reports: repeated registration failures, unexpected service-discovery responses, and a roaming-partner outage. Each report names a different boundary. A useful threat model states which boundary is under examination and what evidence would weaken the model.

## 3. Technical Background

A threat model identifies an asset, an actor position, prerequisites, a security property, and a potential impact. Actor position describes reachability and trusted relationships, not motive. Prerequisites are stated in non-operational terms. Potential impact remains unvalidated until scoped evidence supports it. NIST SP 800-30 Rev. 1 provides general risk-assessment structure; 3GPP TS 33.501 provides the 5GS security requirements relevant to a specific model.

## 4. Architecture and Internal Working

The model proceeds in four steps: select the procedure and decision maker; define the cohort and exclusions; list actor positions that can reach the relevant interface; record the evidence each position would generate. For an SBI operation, the producer decision record is the primary evidence. For registration, the AMF procedure record is primary. For roaming, the partner assertion and local acceptance records are both required.

## 5. Architecture Diagram

```mermaid
flowchart LR
  A[Asset and security property] --> B[Boundary and decision maker]
  B --> C[Actor position and prerequisites]
  C --> D[Observable evidence]
  D --> E[Impact supported by evidence]
  E --> F[Grade and limitations]
```

## 6. Protocols and Interfaces Involved

Candidate interfaces include NAS between UE and AMF, N2 between gNB and AMF, SBIs among network functions, and interconnect interfaces with partner networks. Each interface has a different decision maker. A model that names only “the 5G network” cannot be checked.

## 7. Security Mechanisms

Identity, authorization, integrity protection, and monitoring are controls to test, not assumptions to embed in the model. The model states the expected control, the record that would show it operating, and the result if that record is absent.

## 8. Attack Surface Analysis

| Surface | Asset | Decision maker | Primary record |
| --- | --- | --- | --- |
| Registration | Mobility state | AMF | Registration outcome by stage |
| Session establishment | Data-network access | SMF | Session decision |
| SBI operation | Producer service | Producer NF | Operation allow or deny |
| Roaming signaling | Partner assertion | Receiving network function | Assertion and local acceptance |

## 9. Threat Model

For the registration surface, an actor able to initiate access signaling could consume processing capacity. Prerequisites include reachability of initial procedures. Impact depends on admission limits and recovery behavior. Neither reachability nor a failure spike establishes intent or exploitability.

## 10. Documented Vulnerabilities and Research

Basin et al. modeled 5G AKA under stated assumptions. That result is academically demonstrated for its model and specification release. It is not evidence for an SBI authorization defect or a roaming failure. Transfer requires a new model, clause comparison, and implementation evidence.

## 11. Red Team Research Perspective

Write the falsifying observation before collecting evidence. Example: “If every denied operation in the cohort has a producer record showing an unauthorized operation name, the unauthorized-access model is weakened.” Record actor position separately from outcome.

## 12. Detection and Defensive Controls

Monitor outcomes by stage, producer operation, and partner interface. Correlate changes and maintenance before attributing events to hostile activity. Minimize subscriber and credential data in retained records.

## 13. Research Exercise

**Objective.** Build three boundary-specific models from synthetic records. Use TS 33.501 clause 6 and RESEARCH-METHODOLOGY.md sections 2–4.

| Case | Supplied observation | Missing evidence |
| --- | --- | --- |
| A | Registration accepted; data network denied | Approved subscription policy |
| B | Discovery returned a producer profile | Producer operation decision |
| C | Partner signaling arrived during an outage | Local acceptance record |

For each case, write the asset, decision maker, actor position, falsifying observation, and grade. Case A is a session-policy question. Case B cannot support an authorization conclusion. Case C cannot establish acceptance. Record all three limits explicitly.

## 14. Example Scenarios

If Case A later includes an approved policy denying the requested network, the model supports correct enforcement for that session. If the approved policy permits the network, the case becomes a configuration-review question. The initial symptom is identical in both outcomes.

## 15. Important Terminology

*Actor position* means the interfaces and trust relationships an actor can reach. *Prerequisite* means a non-operational condition required by the model. *Falsifying observation* means evidence that would weaken or reject the model.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- NIST SP 800-30 Rev. 1, *Guide for Conducting Risk Assessments*, September 2012. [Publication record](https://csrc.nist.gov/pubs/sp/800/30/r1/final)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which record would falsify the unauthorized-operation model in Case B?
2. Why does actor position not establish intent?
3. What changes when the decision maker moves from AMF to SMF?

## 18. Knowledge Check

1. Does a discovery response prove operation authorization? **No.**
2. Does partner signaling arrival prove local acceptance? **No.**
3. Does a threat model establish exploitability? **No; it establishes a checkable investigation.**

## 19. Summary

Model one boundary at a time. Name the asset, decision maker, actor position, prerequisites, falsifying evidence, and grade. A model that cannot be weakened by evidence is speculation, not analysis.