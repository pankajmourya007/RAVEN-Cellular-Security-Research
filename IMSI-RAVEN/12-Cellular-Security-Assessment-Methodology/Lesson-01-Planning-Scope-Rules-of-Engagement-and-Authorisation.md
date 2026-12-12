# Lesson 01: Planning, Scope, Rules of Engagement, and Authorisation

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define an authorised cellular security assessment and distinguish it from penetration testing of IT systems, from lawful interception, and from unauthorised activity.
2. State the elements of scope: systems, interfaces, populations, data classes, time windows, and the explicit exclusions (public network interaction, subscriber targeting, content).
3. List the contents of rules of engagement (RoE) and the authorisation artefacts (sponsor, authority reference, legal/DP review, contacts, escalation, stop conditions).
4. Analyse an authorisation package for completeness and for common defects (scope creep, absent stop conditions, unclear data handling, vague deliverable limits).
5. Explain why "we are researchers" is not authorisation, and how the course's L-C laboratory context (Module 07 Lesson 03) differs from field settings.
6. Draft a fictional assessment plan skeleton: objectives, scope, RoE, authorisation, data handling, schedule, deliverables, and retest criteria.

## 2. Introduction

Every technical discipline in this course - identity analysis, false-cell modelling, detection, forensics - becomes professionally usable only inside a governed engagement: someone with authority asks specific questions about specific systems, with defined limits, and receives defensible answers. This lesson builds that governance layer. It is deliberately the first lesson of Module 12 because scope and authorisation determine which later methods are even applicable.

## 3. Technical Background

### 3.1 Definitions

- **Cellular security assessment:** a structured, authorised evaluation of a defined cellular environment (operator estate, laboratory, device family, standards implementation) against stated security questions, producing evidence-based findings.
- **Penetration testing (contrast):** an authorised adversary-simulation against agreed targets and rules. In cellular contexts, its legitimate extent is bounded by spectrum law and public-service protection: this course models only isolated laboratory interaction (L-C) and non-interactive analysis; no live-network testing is taught.
- **Lawful interception (contrast):** statutory acquisition by authorities (Module 11 Lesson 05) - not an assessment.
- **Unauthorised activity:** everything without authority - including "research" that interacts with public networks. The authority, not the motive, defines the category.

### 3.2 Scope elements

In scope (examples): named interfaces and record families; named device classes for conformance analysis; saved synthetic or authorised samples; published specifications and research; fictional or aggregated data.

Out of scope by course boundary: transmission into public networks; targeting of any person; content acquisition; interference; any activity requiring spectrum authority the engagement does not hold.

### 3.3 Rules of engagement (RoE) contents

Objectives and questions; scope incl. exclusions; authorised methods classes; environments and locations; data handling (collection, storage, retention, sharing, publication); stop conditions and escalation; points of contact; timeline; deliverable formats; retest criteria; sign-offs.

### 3.4 Authorisation artefacts

Sponsor ownership and delegation; written authority reference (institutional, contractual, and - for any radio work - spectrum/venue basis); legal/data-protection review record; named competent personnel; insurance/escalation per institution. Verification question set: who signed, for what, until when, with which exclusions, and who can revoke?

### 3.5 Common defects in authorisation packages

Vague scope ("the operator's network"); absent stop conditions; unclear data handling; unclear publication rights; missing regime labels (which generations/paths involved); scope creep via "related systems"; authorisation stale at execution; deliverable with no retest language.

## 4. Architecture and Internal Working

### 4.1 Engagement lifecycle

Intake (sponsor questions) -> scoping (questions to systems to methods classes) -> authorisation assembly (artefacts §3.4) -> planning (plan skeleton §4.2) -> execution under RoE -> evidence handling (Module 11 standards) -> findings drafting (Module 12 Lesson 05 formats) -> review/handover -> retest per criteria -> closure/retention.

### 4.2 Plan skeleton (course template)

Sections: (1) Background and sponsor; (2) Objectives as answerable questions; (3) Scope table (in/out, environments, populations, data classes); (4) Methods classes permitted (analysis of specifications/records/samples; no field interaction); (5) RoE (§3.3); (6) Authorisation reference and validity; (7) Data handling and PIA link; (8) Schedule and resources; (9) Deliverables and audiences; (10) Retest criteria; (11) Stop conditions.

### 4.3 Method-to-scope binding

Each technique/method from earlier modules carries its own scope conditions (regime, boundary, data class, vantage). The plan binds them explicitly: which are applicable here, which are excluded, and why. Method imports without their conditions (the recurring failure this course has graded everywhere else) become plan defects.

### 4.4 Data handling and publication

Records and samples under the PIA (Module 09 Lesson 04), retention schedules, access lists; publication rights and minimisation (aggregation thresholds); regime provenance labels (Module 11 Lesson 05). Deliverables state non-conclusions explicitly (Module 10 vocabulary).

## 5. Architecture Diagram

```mermaid
flowchart LR
    IN["Sponsor questions"] --> SC["Scoping<br/>(systems, populations, data)"]
    SC --> AU["Authorisation artefacts<br/>(sponsor, basis, legal/DP review)"]
    AU --> PL["Plan skeleton<br/>(RoE, methods, handling)"]
    PL --> EX["Execution under RoE"]
    EX --> EV["Evidence handling<br/>(Module 11)"]
    EV --> FD["Findings + deliverables"]
    FD --> RT["Retest per criteria"]
    RT --> CL["Closure, retention"]
```

*Figure 1 - Engagement lifecycle; every stage has an owner and an artefact.*

```mermaid
flowchart TB
    subgraph SCOPE["Scope table (template)"]
        direction TB
        S1["In: interfaces/records/samples/classes/regimes"]
        S2["Out: public-network interaction, person targeting, content"]
    end
    subgraph AUTH["Authorisation check"]
        direction TB
        A1["Who signed? For what? Until when?"]
        A2["Which exclusions? Who can revoke?"]
    end
    SCOPE --> AUTH --> GO["Engagement may begin"]
```

*Figure 2 - Scope and authority verification before execution.*

## 6. Cellular Technologies Involved

The assessment objects span the course: regime columns and path sets (Module 01), identity registers (02), false-cell models (03), AKA/SUCI walls (04), rogue-broadcast models (05), protocol surfaces (06), SDR/offline workflows (07), T-records (08), privacy classes (09), detection methods (10), forensic records (11). Module 12 assesses *these* - the plan names the rows and the methods, nothing operational.

## 7. Protocols and Interfaces

Interfaces in scope are documentary and data interfaces: specifications, record families, sample files, plan data, and synthetic datasets. No live protocol interface is part of an assessment taught in this course; authorised metadata review is governed by Module 11.

## 8. Authentication and Security Mechanisms

Authority functions as credential (Module 07/11 model): written, scoped, time-bounded, revocable. Identity of the authorising party and the assessed party must be unambiguous (who is the sponsor, who owns the estate) - the governance analogue of mutual identification. No technical authentication mechanism is introduced; this section exists to state that no cryptographic claim is made.

## 9. Attack Surface Analysis

- P-1 Authority surface (invalid/stale/creeping authorisation).
- P-2 Scope surface (undefined systems, populations, regimes).
- P-3 Method surface (methods imported without conditions).
- P-4 Data surface (handling/retention/publication).
- P-5 Evidence surface (custody/provenance).
- P-6 Deliverable surface (claims beyond evidence).
- P-7 Safety/legal surface (stop conditions, escalation).
Each with a control (§13).

## 10. Threat Model

- **Actors:** sponsor, assessor, data custodian, legal/DP reviewer, reviewers, affected users (subjects of records where any).
- **Failure adversaries (in the governance sense):** scope creep (P-1/P-2), method drift (P-3), data mishandling (P-4), evidence loss (P-5), overclaiming (P-6), unsafe continuation (P-7).
- **Assumptions under test:** current written authority; unambiguous scope; regime-labelled data; custody discipline; stop conditions known and rehearsed.
- **Non-assumption:** that good intentions substitute for any of the above.

## 11. Documented Vulnerabilities and Research

- **Established practice:** RoE/authorisation frameworks are standard professional practice across security assessment disciplines; their telecom instantiation adds spectrum/venue authority and public-service protection.
- **Documented failure classes:** assessments overrunning scope, stale authorisations, and publication overreach appear in professional post-mortems and audit findings across industries - the classes listed in §3.5.
- **Standardised technical references:** the object systems are the course's verified TS families; the engagement governance itself is not 3GPP-standardised (institutional/legal practice instead).
- **Negative:** no authorisation language in this course enables any public-network activity; the L-C laboratory regime (Module 07 Lesson 03) is the only interaction context referenced.

## 12. Offensive Security Research Perspective

The adversarial skill in planning is to attack the engagement itself: find the scope hole, the stale basis, the method whose conditions are unmet, the deliverable that would overclaim, the data path nobody owns. A plan that survives this is defensible; a plan that does not is a liability regardless of the assessor's technical skill.

## 13. Defensive Security Analysis

- P-1: written authority verified at execution, validity checked, revocation route known.
- P-2: scope table (§4.2) with exclusions explicit and regime labels.
- P-3: method-scope binding (§4.3).
- P-4: PIA + retention + access + publication rules (§4.4).
- P-5: evidence register (Module 11 Lesson 01).
- P-6: deliverable templates with non-conclusions.
- P-7: stop conditions + escalation contacts rehearsed.

## 14. Detection and Mitigation

Detection of planning defects: peer review of the package against §3.5 and P-1…P-7; sponsor confirmation; legal/DP sign-off. Mitigation: re-scope, re-authorise, or stop. Retest of the *plan* is the review step itself; retest of findings is §4.2 item 10.

## 15. Research Exercise

1. Draft the eleven-section plan skeleton for a fictional engagement: "assess subscriber-identity protection posture of Operator Fictional-01's SA population using documentary and synthetic evidence only". Include exclusions verbatim.
2. Review a deliberately flawed fictional authorisation package (write it yourself: vague scope, stale date, no stop conditions, missing regime labels) and produce a defect list mapped to P-1…P-7.
3. Build the authorisation verification question set and answer it for your fictional engagement.
4. Bind five methods from earlier modules (name them) to your scope with their conditions; mark any that your scope excludes and why.

## 16. Example Scenarios

### Scenario A - Well-governed engagement (fictional)

Sponsor: fictional operator security team; basis: written agreement + SA population scope; methods: documentary + synthetic records; data: aggregated only; stop conditions: any real subscriber data, any live interaction. The assessment proceeds and its findings are per-population statements. **Lesson:** narrow scope makes strong claims possible.

### Scenario B - Scope creep detected (fictional)

A request to "check the NSA district too" arrives mid-engagement without amended authority. The assessor stops that thread, requests an amendment, and documents it. **Lesson:** P-1/P-2 control in action.

### Scenario C - Stale authorisation (fictional)

Execution is delayed beyond validity; the team re-verifies and re-signs before proceeding. **Lesson:** authority is current-state, not historical.

### Scenario D - Method without conditions (fictional)

A draft plan cites "false-cell analysis" without regime labels or data classes. Returned for method-scope binding. **Lesson:** P-3.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Authorisation package | Sponsor, basis, review, validity, exclusions, revocation record |
| L-C laboratory context | Authorised shielded RF environment (Module 07), referenced only |
| Method-scope binding | Explicit mapping of each method to applicable conditions |
| RoE | Rules of engagement: objectives, scope, methods, handling, stop conditions |
| Scope table | In/out inventory with environments, populations, data classes |
| Stop condition | Pre-agreed circumstance requiring halt and escalation |

## 18. Technical Interview Questions

1. Distinguish assessment, penetration test, and lawful interception in one sentence each.
2. Why is "we are researchers" not authorisation? Cite the L-A/L-D taxonomy's role.
3. List the RoE contents and the item most often missing in drafts.
4. What does the authorisation verification question set establish?
5. How does method-scope binding prevent the course's most-graded error?
6. Which artefacts prove data handling was governed, and who reviews them?
7. What reopens a plan after a scope change, and what stops execution?

## 19. Knowledge Assessment

**Short answers:**

1. Name three scope-table columns.
2. Name two stop conditions for any course-type engagement.
3. What validates an authorisation at execution time?
4. Which register covers data handling?

**Applied:**

5. Grade: (a) "agreement signed last year for all systems"; (b) "synthetic records only, aggregated outputs, stop on real subscriber data"; (c) "assess whatever is reachable".
6. Write the scope-table row for the SA population of Scenario A with data classes and exclusions.

**Answer-key outline:** (1) Systems/interfaces; populations; data classes (plus environments, regimes, exclusions). (2) Real subscriber data encountered; any need for live-network interaction. (3) Current written basis, validity window, revocation check, scope match. (4) PIA (Module 09 Lesson 04) plus the engagement data-handling section. (5) (a) Stale/overbroad - returned; (b) compliant; (c) unbounded - refused. (6) SA population: interfaces/records named; aggregated data; exclusions (NSA district, GSM fleet, live interaction, person targeting).

## 20. Summary

Authorisation is the gate: written, scoped, time-bounded, revocable authority; a plan binding methods to their conditions; RoE covering objectives through stop conditions; data handling under the PIA; deliverables with non-conclusions and retest criteria. An assessment is defensible when every artefact exists and every claim stays inside it. Lesson 02 now applies this frame to the first technical phase: architecture, trust-boundary, and attack-surface review.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (assessment object) - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
2. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23501.htm
3. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

4. Professional assessment methodology (RoE practice, authorisation governance) follows established security-assessment practice; cellular-specific methodology literature and documented incident records are reviewed at class level in Module 15. Jurisdiction-specific legal bases remain with counsel.

---
