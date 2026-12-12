# Lesson 03: Telecom Threat Landscape

## 1. Learning Objectives

Classify a telecom threat actor by capability, access and objective rather than by label alone. Distinguish a documented incident, a published research finding and a theoretical attack path. Map a threat to the boundary it must cross and the decision it tries to influence.

## 2. Introduction

A fictional operator, Alder Mobile, receives three unrelated reports in one week: a spike in failed registrations, a third-party alert about signaling messages arriving from a roaming partner, and a researcher’s claim that a subscriber identifier can be exposed under a specific configuration. The reports use similar language, but they are not the same kind of evidence. The assessor’s first task is to place each report in the threat landscape: who could plausibly act, from where, against which boundary, and with what proof.

## 3. Technical Background

Telecom threats are usefully described by four independent attributes. **Capability** describes the technical resources an actor can bring to bear, from ordinary network access to control of infrastructure in another administrative domain. **Access** describes where the actor sits relative to trust boundaries: outside the network, as an authorized subscriber, as a connected network peer, or inside an operational domain. **Objective** describes the asset sought, such as service availability, subscriber metadata, fraudulent use of service, or disruption of a specific function. **Proof class** describes how the claim is supported: confirmed incident, vendor-reported vulnerability, academically demonstrated result, independently reproduced issue, potential weakness, theoretical attack, or unverified claim. Two actors with the same objective can differ in every other attribute, and the defensive response differs accordingly.

## 4. Architecture and Internal Working

In a 5G standalone deployment, the surfaces most often discussed in public research sit at different depths. At the edge, the radio interface and initial-access procedures are reachable by any device in radio range. Deeper in the network, Service-Based Interfaces (SBIs) between core network functions are reachable only from inside the core trust zone or through a misconfigured exposure. Between operators, roaming and interconnect signaling cross administrative boundaries under bilateral agreements. A threat statement that does not name its depth is incomplete: “the attacker is close to the victim” means something different at the radio edge than inside the core.

## 5. Architecture Diagram

```mermaid
flowchart LR
  A1[Unprivileged outsider] -->|radio range| R[Ran and initial access]
  A2[Subscriber-position actor] -->|presented identity| R
  A3[Connected peer or partner] -->|signaling agreements| I[Roaming and interconnect]
  A4[Core-position actor] -->|inside trust zone| C[Core network functions]
  R --> C
  C --> I
  note["Depth determines capability and evidence required"]
```

## 6. Protocols and Interfaces Involved

At the edge, Radio Resource Control (RRC) and Non-Access Stratum (NAS) procedures govern initial access and registration. Between radio and core, NGAP on N2 carries NAS transparently; a transport success on N2 does not prove a NAS outcome. Inside the core, SBIs use HTTP/2-based service operations (TS 29.500) with security mechanisms defined in TS 33.501. Across operators, legacy signaling — notably Diameter interworking and, historically, SS7 — remains relevant to roaming analysis even in 5G deployments. Each protocol family has its own research literature and its own evidence standards; findings do not transfer automatically between them.

## 7. Security Mechanisms

The landscape is shaped by the controls each boundary relies on. The radio edge relies on subscriber credentials held in the USIM, concealment of the Subscription Permanent Identifier (SUPI) as a Subscription Concealed Identifier (SUCI) where provisioned, and primary authentication (5G AKA). The core relies on network-function authentication, authorization of service operations, and network segmentation. Inter-operator trust relies on agreements, screening, and monitoring rather than on the subscriber’s credentials. Where a control depends on configuration — for example, whether SUCI concealment is provisioned — the threat claim must state the configuration it assumes.

## 8. Attack Surface Analysis

| Surface | Plausible actor positions | Objective classes | Evidence a finding requires |
| --- | --- | --- | --- |
| Initial access and registration | Outsider in radio range; subscriber-position actor | Availability of control plane; identity exposure under stated configurations | Procedure outcomes per attempt; provisioning state |
| Core SBI and discovery | Core-position actor; misconfigured exposure | Unauthorized service operation; policy bypass | Producer decision records per operation |
| Roaming and interconnect | Partner-position actor; compromised peer | Signaling abuse; fraudulent service use | Interconnect decision and screening records |

The table classifies surfaces for research planning. Presence of a row is not evidence that any deployment is vulnerable on that surface.

## 9. Threat Model

Consider the three Alder Mobile reports as separate models. The registration spike model assumes an actor able to initiate ordinary access signaling; its objective is control-plane capacity; the asset is legitimate registration processing. The roaming alert model assumes a peer-position actor sending well-formed signaling the visited network accepted; the asset is the trust placed in partner assertions. The identifier claim model assumes a specific provisioning state; its asset is subscriber identity privacy. Each model has different preconditions, different defenders, and different falsifying evidence. Merging them into a single “attacker” would make all three investigations weaker.

## 10. Documented Vulnerabilities and Research

Public telecom security research spans several proof classes, and the classes must not be interchanged. The formal analysis of 5G AKA by Basin and colleagues is an academically demonstrated result about specified model assumptions in the specification release they analyzed; it is not an incident report and not a product vulnerability. European Union Agency for Cybersecurity (ENISA) threat-landscape reporting summarizes observed incident patterns at sector level; it supports prioritization, not product-specific claims. Older signaling research on SS7 and Diameter demonstrated, in published studies, that inter-operator trust assumptions could be abused where screening was absent; that history motivates interconnect monitoring in 5G roaming, but a legacy-protocol result does not by itself establish a 5G core defect. Where a lesson cannot attach a claim to a specific document and version, the claim is labeled theoretical or potential.

## 11. Red Team Research Perspective

Record the landscape position before recording the technique. For each candidate threat, write the actor’s position relative to the boundary, the capability that position implies, the objective, and the observation that would confirm or refute the model. Treat motive labels (“nation-state,” “criminal”) as hypotheses with low evidentiary weight; position and capability are observable in ways motive is not. A threat-model entry written this way survives contact with evidence: each field can be checked, revised, or discarded independently.

## 12. Detection and Defensive Controls

Defenders observe surfaces, not motives. Useful controls include per-attempt registration outcome monitoring separated by failure stage, alerting on authentication-failure patterns without retaining permanent identifiers, interconnect screening and anomaly detection on partner signaling, and producer-side logging of authorization decisions by operation. Correlation across these sources requires stated keys and export provenance; a spike in one source during a maintenance window is an operational event until evidence says otherwise.

## 13. Research Exercise

**Objective.** Classify three fictional reports by position, capability, objective and proof class. Use TS 33.501 clause 6 for authentication and identity mechanisms and TS 23.501 for architectural boundaries.

| Report | Claimed evidence | Classification task |
| --- | --- | --- |
| R1: registration failures tripled for one hour | AMF outcome export; maintenance window overlaps | Position? Proof class? What falsifies hostile interpretation? |
| R2: roaming partner sent accepted signaling at unusual volume | Interconnect decision log with partner reference | Which boundary? Which decision was trusted? |
| R3: SUPI exposure possible | Configuration excerpt showing concealment not provisioned on a test profile | Which configuration assumption? Design concern or confirmed exposure? |

Expected result: R1 is an operational observation with a competing benign explanation; R2 is a boundary-trust observation requiring partner-agreement context; R3 is a configuration-dependent potential weakness until authorized, scoped evidence shows real exposure. None of the three, as stated, is a confirmed vulnerability in a named product.

## 14. Example Scenarios

If R1’s failures concentrate in the authentication stage and coincide with a home-network policy change, the investigation moves to change control, not threat hunting. If R2’s unusual volume matches a partner’s disaster-recovery reroute, the finding becomes a notification-process observation. If R3’s test profile is the only profile without concealment and production profiles are provisioned, the report narrows to a provisioning-assurance observation. Same headlines, three different correct conclusions.

## 15. Important Terminology

*Capability* means the technical resources an actor can deploy. *Position* means the actor’s location relative to trust boundaries. *Proof class* is the evidence grade of a claim, as defined in RESEARCH-METHODOLOGY.md. *Interconnect trust* means the reliance an operator places on a partner network’s signaling assertions under agreement.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0, clauses 4.2 and 5.6. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- European Union Agency for Cybersecurity (ENISA), *ENISA Threat Landscape 2023*. Sector-level threat reporting; supports prioritization, not product-specific claims. [Publication page](https://www.enisa.europa.eu/publications/enisa-threat-landscape-2023)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. Author manuscript v4, 10 January 2020. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)
- National Institute of Standards and Technology (NIST), SP 800-30 Rev. 1, *Guide for Conducting Risk Assessments*, September 2012. General risk-assessment guidance. [Publication record](https://csrc.nist.gov/pubs/sp/800/30/r1/final)

## 17. Technical Interview Questions

1. Why is an actor’s network position more useful than a motive label when scoping an investigation?
2. A legacy signaling result is cited against a 5G core. What additional evidence would the transfer require?
3. Which fields of a threat model can be falsified by operational records, and which cannot?
4. How should a sector-level threat report influence, and not influence, a product-specific finding?

## 18. Knowledge Check

1. Does sector-level threat reporting establish that a named product is vulnerable? **No.**
2. Is a formal-analysis result the same proof class as a confirmed product vulnerability? **No; it is graded against its model and specification release.**
3. Does an actor-position entry in a threat model establish exploitability? **No; it establishes preconditions for investigation.**

## 19. Summary

The telecom threat landscape becomes actionable when actors are described by position, capability and objective, and claims are graded by proof class. The three Alder Mobile reports require three different investigations, three different evidence sets, and three different conclusions. Naming the boundary and the proof class is what keeps a landscape discussion from becoming speculation.
