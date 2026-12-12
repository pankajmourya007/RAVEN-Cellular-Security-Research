# Lesson 03: Simulated Core and RAN Platforms (Open5GS, free5GC, UERANSIM, srsRAN)

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Evaluate four laboratory platform classes by role: open-source 5G core implementations (Open5GS, free5GC), UE and RAN simulators (UERANSIM), and open-source RAN stacks (srsRAN).
2. State what each class is for in defensive research (e.g., studying registration/authentication flows, SBI interactions, radio protocol behaviour, interworking) and what it is not for (public network operation; real subscriber data).
3. Analyse laboratory governance: isolation, test credentials, spectrum/shielding rules, logging and evidence discipline, and the authorisation boundary this course does not cross.
4. Compare platform classes on documentation-level axes: scope (core/RAN/UE), standards alignment claims, observability, resource needs, and known limitations.
5. Grade claims that a simulator result proves something about a commercial network, applying the course's deployment-scoping rule.
6. Explain the role of these platforms in supporting Modules 04–06 and 12 findings without asserting any live-system result.

## 2. Introduction

Laboratory platforms let researchers instantiate the specifications this course analyses - a 5G core, a simulated UE and RAN, or an open RAN stack - in isolated environments with test identities, and observe the resulting flows. They are the professional counterpart of the "authorised isolated laboratory" row (L-C) every module has referenced. Their evaluation is a documentation exercise like all others: purposes, limits, governance; no setup.

## 3. Technical Background

### 3.1 Platform register (documentation level)

| Platform class | Examples | Research role | Typical limits | Governance boundary |
| --- | --- | --- | --- | --- |
| Open-source 5G/4G core | Open5GS, free5GC | Study of AMF/SMF/UPF/AUSF/UDM behaviours, SBI flows, registration/auth procedures in controlled settings | Partial feature coverage per release; standards-alignment varies by feature; not carrier-grade | Isolated lab; test subscriptions; no real subscriber data |
| UE + RAN simulator | UERANSIM | Simulated UE/gNB for NAS/RRC and core interaction studies | Simulated radio (not over-the-air by default); limited physical-layer fidelity | Isolated lab; paired with test core |
| Open-source RAN stack | srsRAN (Project) | RAN-side protocol and interoperability study with test cores/UEs | Hardware and feature dependencies; per-release capability differences | Shielded/authorised environment if any RF is used; test credentials |

*Table 1 - Platform classes at documentation level. Feature matrices are read from each project's current documentation (not reproduced).*

### 3.2 Laboratory governance (normative for this course)

- Isolation: laboratory network/subscriptions only; no public-network attachment.
- Test credentials: provisioned test USIM/identities in the platform's own subscriber store - never copies of real subscriber data.
- RF discipline: Module 07 Lesson 03 (L-C only with authorisation; often no RF at all when the simulator's radio is virtual).
- Evidence: logs, traces, and configuration baselines captured with provenance (Module 11 Lesson 01 templates).
- Purpose: conformance/behaviour study, detection-method validation, protocol property illustration - never operation against people or networks.

### 3.3 What simulated results can and cannot support

Can: illustrate specified flows (e.g., NAS security-mode ordering, SUCI handling in a test core), validate analytical methods (parsers, detection heuristics against known ground truth), support training environments.

Cannot: establish commercial-network prevalence, adversary capability, or field behaviour. Extrapolation requires separate deployment evidence (the since-Module-01 rule). Simulator success is method evidence, not estate evidence.

## 4. Architecture and Internal Working

### 4.1 Laboratory topology (conceptual)

Simulated UE (UERANSIM) ↔ simulated RAN (virtual gNB) ↔ test core (Open5GS or free5GC) ↔ test UDM/AUSF subscriber data; optional open RAN stack (srsRAN) for RAN-side studies; all inside an isolated host/network segment. If any RF stage is required, it is shielded/authorised per Module 07 Lesson 03 - otherwise the radio is virtual and no RF is emitted.

### 4.2 Observability and evidence

Each platform exposes logs and protocol traces (SBI HTTP/2 exchanges, NGAP/NAS messages in test form, core logs) that map directly to the property-level lessons of Modules 04/06. Evidence discipline: capture traces, hash them, record platform version and test configuration baseline alongside any finding (Module 11 register).

### 4.3 Research questions these platforms suit

- Reconstructing registration/security-mode ordering on an SA test core (Module 04 Lesson 04).
- Examining SUCI handling with test provisioning (including deliberately wrong test keys to study detection artefacts - no real key material involved).
- Validating parser/dissector or detection heuristic behaviour against known ground truth (Module 10 method controls).

## 5. Architecture Diagram

```mermaid
flowchart LR
    UE["Simulated UE<br/>(UERANSIM)"] --> GNB["Simulated RAN<br/>(virtual gNB)"]
    GNB --> CORE["Test core<br/>(Open5GS / free5GC)"]
    CORE --> SUB["Test subscriber store<br/>(synthetic identities, test keys)"]
    SRAN["Open RAN stack<br/>(srsRAN)"] -.->|"optional RAN-side study"| CORE
    BOX["Isolated host/network segment<br/>(no public attachment)"]
    subgraph RF["RF discipline"]
        SHIELD["Shielded/authorised only<br/>(Module 07 Lesson 03)<br/>or virtual radio (no RF)"]
    end
    CORE -.-> RF
```

*Figure 1 - Laboratory topology with the isolation and RF boundary shown explicitly.*

```mermaid
flowchart TB
    SIM["Simulator/testbed result"] --> SCOPE{"What is claimed?"}
    SCOPE -->|"Specified flow illustration / method validation"| OK["Supported (method-grade)"]
    SCOPE -->|"Commercial-network prevalence / adversary capability"| RET["Returned: deployment evidence required"]
```

*Figure 2 - The deployment-scoping rule applied to simulator outputs.*

## 6. Cellular Technologies Involved

5G SA core functions (AMF/SMF/UPF/AUSF/UDM/NRF), NG-RAN protocol stack (simulated), NAS/RRC procedures (test instances), SBI service operations, and (optionally) EPS interworking features offered by a given core release. LTE-era variants exist within the same class (4G test cores) and follow identical governance.

## 7. Protocols and Interfaces

In test form: N1/N2/N3/N4 and SBI reference points, NGAP/SCTP, HTTP/2 over TLS, NAS/RRC message classes - all at property level and all in the isolated environment. Protocol semantics are Module 06 subjects; this lesson assigns their laboratory study role only.

## 8. Authentication and Security Mechanisms

Test AKA with synthetic credentials (test keys in the platform store), TLS between core NFs where configured, and the platform's own access controls. No real subscriber material is involved; the distinction between test credentials and production credentials is absolute (Module 04 custody model). Test-core findings about "authentication behaviour" are statements about the test configuration, not about any operator's deployment.

## 9. Attack Surface Analysis

- SIM-1 Isolation failure (public attachment).
- SIM-2 Credential contamination (real data in test store).
- SIM-3 RF authorisation failure (if an RF stage is used).
- SIM-4 Evidence surface (unhashed traces).
- SIM-5 Extrapolation surface (method evidence as estate evidence).
- SIM-6 Platform version drift (capability changes across releases).
Controls in §13.

## 10. Threat Model

- **Actor:** authorised researcher in an isolated lab; the "adversaries" are process failures (SIM-1..SIM-6) and the extrapolation temptation.
- **Assets:** isolation integrity, credential purity, RF compliance, evidence integrity, claim accuracy.
- **Assumptions under test:** isolation documented; test store contains only synthetic identities; RF (if any) authorised; traces hashed; claims scoped.

## 11. Documented Vulnerabilities and Research

- Established: these platforms are widely documented open-source ecosystems for education and research; their feature matrices are release-dependent (documentation at source).
- Standardised structure: the procedures they implement are the verified TS families of Modules 02-06.
- Implementation-dependent: every platform release's fidelity and every laboratory configuration.
- Negative: no simulator result establishes a commercial-network property; test cores are not carriers.

## 12. Offensive Security Research Perspective

The research value is controlled ground truth: known configuration, logged flows, synthetic identities. Adversarial self-review asks whether the finding is about the specification (illustrated), the platform (implementation), or the lab (configuration) - three different statements a careless report merges into one.

## 13. Defensive Security Analysis

- SIM-1: isolated segment; documented no-public-attachment rule.
- SIM-2: test-store policy; no production data ingestion; audit of subscriber store contents.
- SIM-3: Module 07 Lesson 03 authorisation for any RF.
- SIM-4: hash+provenance for traces.
- SIM-5: scope statement in every result.
- SIM-6: platform version pinned in records.

## 14. Detection and Mitigation

Detect lab-governance failures via configuration audits, store-content review, and claim scoping in review. Mitigate by isolation fixes, data removal, or claim downgrade. No live-network detection is involved.

## 15. Research Exercise

1. Build the platform comparison table for Open5GS, free5GC, UERANSIM, srsRAN with a documentation citation per row (no figures).
2. For a fictional study ("NAS security-mode ordering on SA test core"), write the laboratory plan header: isolation, test identities, observables, evidence artefacts, scope statement.
3. Grade five claims: (a) "Open5GS behaves like a carrier core"; (b) "UERANSIM traces illustrate N1 flows"; (c) "srsRAN result proves gNodeB hardening"; (d) "test core with wrong test key imitates provisioning error"; (e) "simulator detection-heuristic validation is method evidence".
4. List six governance artefacts requested in an authorised lab review (no procedures).

## 16. Example Scenarios

Fictional laboratory of Operator Fictional-01 (test environment only).

### Scenario A - Method validation accepted

A fictional series of test registrations validates a parser's handling of SUCI-concealed registration traces against known ground truth. Result: method-grade, scope-stated, no estate claim. **Lesson:** simulators validate methods.

### Scenario B - Carrier-equivalence overclaim

"Open5GS proved the operator's AMF behaviour" returned: test configuration ≠ operator deployment; request deployment artefact instead.

### Scenario C - Credential contamination caught

A real-subscriber record found in a test store: SIM-2 incident, removal, audit. **Lesson:** purity is absolute.

### Scenario D - RF boundary

An experiment wants over-the-air testing with srsRAN: requires Module 07 Lesson 03 authorisation and shielding; the course records the boundary only.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Test core | Open-source core in isolated lab with synthetic subscribers |
| Test subscription/credentials | Laboratory identity and key, never production material |
| Virtual radio | Simulated radio path emitting no RF |
| Ground truth (lab) | Known synthetic state enabling method validation |
| Isolation segment | Network/host boundary with no public attachment |

## 18. Technical Interview Questions

1. Which platform class serves NAS/SBI flow study, and which serves RAN-side study?
2. What makes a laboratory "authorised" in this course's terms (policy level)?
3. Why can a simulator never establish a carrier property?
4. Which governance artefact proves the test store is synthetic?
5. How are test traces made evidence-grade?
6. Where does RF discipline attach if the simulator uses a virtual radio?
7. Which research questions from Module 10 are best validated on these platforms?

## 19. Knowledge Assessment

**Short answers:**

1. Which platform is a UE/RAN simulator?
2. Name two open-source core implementations.
3. What kind of radio does a default simulator use?
4. Which surface covers extrapolation?

**Applied:**

5. Classify: (a) NGAP trace from test core; (b) real IMSI in test store; (c) srsRAN over-the-air attempt; (d) heuristic validated against synthetic ground truth.
6. Write the two-sentence scope statement for a simulator-derived finding.

**Answer-key outline:** (1) UERANSIM. (2) Open5GS, free5GC (also srsRAN for RAN). (3) Virtual/simulated (no RF). (4) SIM-5. (5) (a) method evidence; (b) SIM-2 violation; (c) requires Lesson 03 authorisation; (d) supported method validation. (6) "Observed on a test core with synthetic subscribers: [result]. This is method evidence; it does not establish behaviour or prevalence in commercial networks, which require separate deployment evidence."

## 20. Summary

Simulated core and RAN platforms (Open5GS, free5GC, UERANSIM, srsRAN) are isolated-laboratory instruments providing controlled ground truth for specification illustration and method validation. Their governance (isolation, test credentials, RF discipline, evidence, scoping) is the professional boundary this course states and never crosses. With Lesson 04's offline analysis tools, the tool register completes.

## 21. Research References

**Standards and technical specifications**

1. Project capabilities are documented by each project's own documentation (not reproduced). The procedures implemented are the verified 3GPP TS families of this project (e.g., TS 24.501, TS 38.413, TS 33.501).

**Research context**

2. Laboratory methodology follows Module 07 Lesson 03 boundaries and Module 12 assessment governance; simulator-based validation literature is reviewed at class level in Module 15. No live-network result is asserted.

---
