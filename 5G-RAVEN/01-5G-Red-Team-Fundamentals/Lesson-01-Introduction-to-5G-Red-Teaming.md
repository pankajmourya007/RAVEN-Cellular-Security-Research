# Lesson 01: Introduction to 5G Red Teaming

## 1. Learning Objectives

Trace a registration request across two trust boundaries. Identify which party can verify each security decision. Write a finding whose scope a second researcher can check.

## 2. Introduction

A fictional operator, Alder Mobile, receives a report that a device registered successfully but could not reach a data service. The assessor first asks what the registration record proves. Several functions participate in access, and a different set of decisions governs data connectivity. An incorrect assumption here could send an investigation to the wrong team.

## 3. Technical Background

In the Standalone (SA) deployment studied here, user equipment (UE) communicates with a radio base station (gNB) connected to the 5G Core. A *control-plane* message requests or coordinates service. The *user plane* carries application packets. Registration establishes mobility-management state. A Protocol Data Unit (PDU) session supplies connectivity to a data network. The two procedures can have different outcomes. See Technical Specification (TS) 23.501, clauses 4.2 and 5.6.

## 4. Architecture and Internal Working

The gNB relays a UE registration request to the Access and Mobility Management Function (AMF). For an ordinary initial registration requiring fresh primary authentication, the serving network consults the Authentication Server Function (AUSF), which obtains authentication material from the home network's Unified Data Management (UDM). The UE and network establish security context through the applicable authentication and security procedures. The AMF records the registration outcome.

For data connectivity, the Session Management Function (SMF) manages session state and selects and controls the User Plane Function (UPF). The UPF forwards traffic according to installed rules. A registration record alone leaves the outcome of session establishment and forwarding unknown.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <-->|Radio| G[gNB]
  G <-->|N2 control| A[AMF]
  A <-->|Authentication service| H[AUSF]
  H <-->|Authentication data| U[UDM]
  A <-->|Session management| S[SMF]
  S <-->|N4 forwarding rules| P[UPF]
  G <-->|N3 user traffic| P
  P <-->|N6| D[Data network]
```

The radio link crosses from subscriber equipment to operator access infrastructure. N2 crosses from access infrastructure to core control. The diagram shows logical peers. Physical placement and administrative ownership require deployment evidence.

## 6. Protocols and Interfaces Involved

Radio Resource Control (RRC) terminates between the UE and gNB. Non-Access Stratum (NAS) mobility signaling terminates between the UE and AMF. The gNB carries the NAS message inside Next Generation Application Protocol (NGAP) signaling on N2. An N2 transport acknowledgment and a NAS registration acceptance consequently answer different questions.

## 7. Security Mechanisms

5G Authentication and Key Agreement (5G AKA) is one primary authentication method. Derived keys protect later exchanges at specific layers. NAS integrity protects covered signaling between UE and AMF after activation. Access-stratum security has a separate termination point at the gNB. When reviewing a trace, identify the layer, message and context state before claiming that integrity protection should have applied. See TS 33.501, clause 6.

## 8. Attack Surface Analysis

| Boundary | Asset | Question | Evidence appropriate to the question |
| --- | --- | --- | --- |
| UE to serving network | Registration state | At which stage did the AMF accept the procedure? | Correlated, minimized procedure and security-context records |
| gNB to AMF | Control-plane availability | Did an access-side failure prevent registration? | N2 association history and AMF outcomes for the same interval |
| SMF to UPF | Forwarding policy | Did the selected UPF acknowledge the session rules? | Session decision and corresponding rule-installation outcome |

## 9. Threat Model

Consider a party able to initiate ordinary access signaling. Its hypothetical objective is to consume control-plane resources. The exposed asset is the capacity to process legitimate registrations. The precondition is reachability of initial access procedures. Capacity, admission policy and recovery behavior determine impact. Merely identifying this surface establishes neither resource exhaustion nor malicious intent.

## 10. Documented Vulnerabilities and Research

Basin and colleagues modeled 5G AKA and found that some security goals depended on assumptions beyond those explicit in the standard they analyzed. Classify this as a published formal-analysis result. Applying it to a later release requires comparing model assumptions and specification changes. A product-level claim also requires product evidence. The paper supplies no incident evidence for Alder Mobile.

## 11. Red Team Research Perspective

Write the property before collecting evidence. For example, “Every successful initial registration in the supplied fresh-authentication cohort has a corresponding completed security-context establishment.” Define how the cohort excludes context reuse. Establish how records link across functions. If the export omits context events, record the resulting coverage gap.

## 12. Detection and Defensive Controls

Compare registration outcomes per attempt by serving area and time interval. Check maintenance and recovery records before attributing a spike to hostile activity. Separate authentication failures from later session failures. Retain procedure references and coarse timing under restricted access. Permanent identities and authentication secrets add privacy risk and are unnecessary for this comparison.

## 13. Research Exercise

**Objective.** Determine which stage failed in a fictional service complaint. Use the architecture in section 5, TS 23.501 clause 5.6 and TS 33.501 clause 6. Consider the distinction between subscriber authentication, service authorization and packet forwarding.

| Synthetic record | Procedure reference | Observation |
| --- | --- | --- |
| AMF-A | R41 | Initial registration accepted |
| SMF-B | S18, linked to R41 | Requested data network denied by subscription policy |
| UPF-C | Export interval unavailable | No usable evidence |

Which decision explains the complaint? Which evidence would distinguish an intended denial from a policy error? Trace the references, mark each outcome, then write one sentence per decision. Cite the two matching records and identify the missing approved subscription policy. The expected observation is a recorded policy denial after registration. This dataset cannot establish whether the policy was correct or whether any packet reached the UPF. Record that limitation in the finding.

## 14. Example Scenarios

If the approved subscription excludes the requested data network, the denial supports correct enforcement for S18. If the approved subscription includes that network, compare the effective policy revision with its approved revision. The second case warrants configuration review. Both cases produce the same user-visible symptom.

## 15. Important Terminology

*Trust boundary* means a transition where one party relies on another party's identity, data or decisions. *Security context* comprises state such as keys, selected algorithms and counters used to protect communication. *Correlation* links records under stated assumptions about identifiers, time and provenance.

## 16. Research References

- 3rd Generation Partnership Project (3GPP), TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0, clauses 4.2 and 5.6. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP, TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. Author manuscript v4, 10 January 2020. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. Which evidence would support a forwarding failure after a successful session decision?
2. Why might an AMF see a NAS decision that a radio-side observer cannot interpret?
3. What would have to match before applying a formal authentication result to a particular release?

## 18. Knowledge Check

1. Which function controls UPF session rules? **The SMF.**
2. Which component terminates UE mobility-management NAS signaling? **The AMF.**
3. Does an unavailable UPF export demonstrate dropped traffic? **The forwarding outcome is unknown.**

## 19. Summary

A defensible assessment identifies the procedure, decision maker and affected asset. In the Alder Mobile case, the joined records establish registration acceptance and a later policy denial. The approved subscription policy is the evidence needed to judge that denial.