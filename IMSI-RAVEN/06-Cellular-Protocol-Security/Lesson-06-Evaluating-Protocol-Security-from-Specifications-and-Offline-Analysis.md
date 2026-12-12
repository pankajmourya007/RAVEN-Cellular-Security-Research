# Lesson 06: Evaluating Protocol Security from Specifications and Offline Analysis

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Read a 3GPP protocol specification defensively: scope, architecture clauses, procedure clauses, information elements, and security annexes, extracting testable property statements.
2. Construct property statements (peer, protection state, boundary, failure mode) from specification text and grade them (standardised / implementation-dependent / demonstrated / documented / hypothetical).
3. Design an offline analysis of a synthetic protocol trace set: hypothesis, observable fields at property level, controls, and evidence standards that avoid over-interpretation.
4. Apply lane discipline when a trace spans multiple boundaries (TB-1 presentation vs. TB-3 transport vs. TB-4 custody).
5. State the limits of offline evidence (what a capture can and cannot prove about the live network), including completeness/absence arguments.
6. Produce a protocol-security review note (one page) in the course's professional format.

## 2. Introduction

Modules 01–06 have repeatedly cited the same primitive: a specification sentence turned into a graded property. This closing lesson makes that primitive explicit and teaches the offline workflow by which protocol-security claims are built without touching live systems: read the specification, state the property, analyse a synthetic trace against it, and grade the result honestly. It is the methodology Module 08 (attack-surface research) and Module 11 (forensics) will assume.

## 3. Technical Background

### 3.1 Specification reading discipline

- **Scope first:** what the TS covers (Stage-2 architecture, Stage-3 procedures, security architecture) and what it does NOT cover (interworking, deployment, other domains). Scope statements prevent category errors.
- **Normative vs. informative:** shall/must clauses vs. descriptive text and examples. Only normative statements support "standardised" grades.
- **Procedure clauses:** state machines, message exchanges, and *conditions* (guards) under which behaviour occurs. Conditions are the analytic gold: they define when identity involvement, security activation, or failure paths happen.
- **Information elements:** field semantics at property level (identity types, tokens, flags). This course records existence and role, never encodings.
- **Security annexes and referenced TSs:** the actual protection profile often lives in a sibling TS (33.xxx alongside 24.xxx/38.xxx). Cross-reference chains (TS 33.501 ↔ TS 24.501 ↔ TS 23.501) are part of the reading map for every claim.

### 3.2 Property statement format

"Peer P, at phase/procedure X, sends/receives identity or protection class Y across boundary TB-n under condition C, with protection Z; failure mode F." Every field is sourceable: peer/boundary from architecture text, phase from procedure text, protection from security text, condition from guard text, failure from error-handling text.

### 3.3 Offline trace analysis (synthetic data only)

1. **Provenance:** state where the synthetic trace came from (constructed from specification structure), its fictional operator, and its known ground truth (so methodology is evaluated, not guessed).
2. **Hypothesis:** e.g., "the identity branch precedes security activation in regime R" or "integrity-failure handling increments independently per context".
3. **Observables at property level:** message class sequence, protection flags, identity type labels, counter roles, peer labels.
4. **Controls:** a second synthetic trace where the property should not hold; a confounder trace (fault/maintenance); a completeness control (records intentionally absent to test absence arguments).
5. **Evidence standard:** counts and sequences, never parameter values; conclusions graded and scoped; no extrapolation to live networks beyond what the specification already states.

### 3.4 Limits of offline evidence

An offline trace can demonstrate: that a specified message-class ordering exists in a captured (synthetic) instance; that protection flags/identity types co-occur as predicted; that failure handling follows policy variants. It cannot demonstrate: live-network prevalence; real adversary capability; or anything about unobserved segments (without a completeness argument). Absence claims must state which source would have recorded the event, which retention window applies, and which control trace validates the absence method.

## 4. Architecture and Internal Working

### 4.1 Review pipeline (defensive)

Claim intake → specification sourcing (peer/boundary/phase/protection/condition) → property statement → evidence request (artefact or synthetic trace) → lane assignment → grade → report.

### 4.2 Worked example (fictional, property level)

Claim: "In this fictional LTE deployment the initial attach exposes the permanent identity."

Reading: TS 24.301 attach procedure (identity involvement conditions); TS 33.401 (NAS security mode ordering); TS 36.304 (camping premise); Module 02 identity regimes.

Property: UE↔MME, pre-NAS-security, identity class permanent, TB-1, condition = no valid EPS context/identity request by serving policy, protection = none at NAS layer.

Evidence request: synthetic trace (ground truth: constructed) showing class sequence; test of context-valid variant; completeness control.

Grade: standardised condition + laboratory-demonstrated class (Module 15); deployment frequency implementation-dependent; no content claim.

### 4.3 Lane attribution in mixed traces

A trace line carrying an S1AP association is TB-3; a line carrying NAS identity before security mode is TB-1; a line carrying key delivery is custody. The reviewer labels each line before analysis; mixed-lane conclusions (one paragraph covering both) are rejected.

### 4.4 Reproducibility for a synthetic study

Record: trace generator description (fictional), seed policy, expected property, controls, and the grading rubric. Reproducibility in this course means another learner can rebuild the synthetic set from specification structure and reach the same graded conclusion.

## 5. Architecture Diagram

```mermaid
flowchart LR
    CLAIM["Claim intake"]
    SPEC["Specification sourcing<br/>peer, boundary, phase, protection, condition"]
    PROP["Property statement"]
    EVID["Evidence request<br/>(synthetic trace or artefact)"]
    LANE["Lane assignment"]
    GRADE["Grade + scope"]
    REPORT["Review note"]
    CLAIM --> SPEC --> PROP --> EVID --> LANE --> GRADE --> REPORT
```

*Figure 1 — Protocol-security review pipeline.*

```mermaid
flowchart TB
    subgraph TRACE["Synthetic trace (ground truth known)"]
        direction TB
        L1["Line class: pre-security NAS identity"]
        L2["Line class: AKA exchange"]
        L3["Line class: security mode activation"]
        L4["Line class: S1AP key delivery (TB-3)"]
    end
    L1 -->|"TB-1 presentation finding"| OUT1["Graded statement"]
    L4 -->|"custody finding"| OUT2["Separate graded statement"]
    NOTE["Control trace: context-valid variant (no permanent presentation expected)"]
    TRACE ~~~ NOTE
```

*Figure 2 — Lane attribution inside one trace.*

## 6. Cellular Technologies Involved

All already covered: GSM/UMTS (Lesson 01), LTE/5G NAS/RRC (Lessons 02–03), transport and service layers (Lessons 04–05). This lesson adds no new technology; it adds the method by which their specifications are converted into evidence-grade claims.

## 7. Protocols and Interfaces

Method applies to any interface in Module 01 Lesson 05's map. Reference families for sourcing: TS 24.007/24.008/24.301/24.501 (procedures), TS 25.331/36.331/38.331 (RRC), TS 36.413/38.413 (RAN-core), TS 33.102/33.401/33.501 (security architecture), TS 23.501/23.401 (system architecture).

## 8. Authentication and Security Mechanisms

Method-level reading of mechanisms: for each protocol under review, extract (1) peer authentication, (2) message protection, (3) freshness/replay, (4) failure semantics, (5) key custody. Grade each separately. This five-item extraction is the reusable instrument across all generations, including future ones.

## 9. Attack Surface Analysis

Method surfaces:

1. **EV-1 Over-claim surface:** conditions stripped, lanes merged, grades inflated.
2. **EV-2 Evidence-quality surface:** synthetic vs. measured vs. incident evidence mislabelled.
3. **EV-3 Absence-argument surface:** completeness unstated.
4. **EV-4 Reproducibility surface:** trace provenance unrecoverable.
5. **EV-5 Specification-freshness surface:** release mismatch (citing a clause from another release than the deployment's).

## 10. Threat Model

- The adversary in this lesson is *analytical error*, not a network actor: over-claiming, lane-merging, absence without completeness, unreproducible evidence, release mismatch (EV-1…EV-5).
- Network adversaries (A/B/C/D/E/F) appear only as the subjects of graded claims; the method's job is to keep them separate and correctly scoped.
- Assumptions under test: cited release matches deployment; trace provenance stated; controls included; absence arguments complete; grades attached per statement.

## 11. Documented Vulnerabilities and Research

- **Standardised:** the specification-reading obligations exist because Stage-2/Stage-3/security documents are separately owned (TS 23.xxx / 24.xxx / 33.xxx) and claims routinely cross them.
- **Documented class:** misgraded protocol-security claims (lane merges, capability-as-deployment, stripped conditions) recur in secondary literature; this course's gates are the corrective (Module 03 Lessons 07–08; Module 05 Lesson 06).
- **Demonstrated:** offline synthetic analysis can validate ordering and classification method; it cannot validate prevalence (stated limit, §3.4).
- **Negative:** no method based on a single trace line or single field supports a network-wide conclusion.

## 12. Offensive Security Research Perspective

This lesson's "perspective" is the method itself: source the specification, state the property, request evidence proportional to the claim, label lanes, grade, scope, and make it reproducible. It deliberately refuses any step that would require live interaction: the strongest claims reachable offline are exactly those the specifications already state, plus illustration from synthetic traces.

## 13. Defensive Security Analysis

Controls on the analyst side are process controls: review gates (§5 pipeline), templates (property statement, lane labels, grade vocabulary), provenance requirements, and peer review. Applied to an operator's protocol-security programme, they convert vague assurance statements into per-interface, per-mechanism, artefact-backed findings (Module 12 formalises reporting).

## 14. Detection and Mitigation

- **Detection of analytical defects:** peer review against the five-item extraction (§8) and EV register; reproducibility check by second analyst.
- **Mitigation:** restate with missing field supplied, regrade, or return ungraded (the course's standard return path).
- **No network detection content:** this is a method-control lesson; network-side detection belongs to Module 10.

## 15. Research Exercise

1. Take one sentence from each of TS 24.501, TS 38.413, and TS 33.501 scopes (titles/structures only) and extract a property statement (peer, boundary, phase, protection, condition, failure) with grade.
2. Build a synthetic 12-line trace (fictional operator) containing: pre-security identity, AKA exchange, security mode, key delivery, paging, and one fault line. Label lanes per line and mark the two findings that may be graded.
3. Write a half-page review note for one finding using the §5 pipeline, including evidence request, controls, grade, scope, and limit statement.
4. Identify all five EV defects in a deliberately flawed draft claim you write yourself (then correct it).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic identifiers only).

### Scenario A

A claim "the trace proves IMSI harvesting in this network" is returned: the trace is synthetic (illustration only), shows a specified ordering, and supports no prevalence claim. Corrected: "synthetic trace illustrates the specified pre-security identity branch; prevalence requires deployment evidence." **Lesson:** evidence tier stated.

### Scenario B

A custody line is graded inside a TB-1 finding. Review splits them. **Lesson:** lane labels before conclusions.

### Scenario C

An absence claim "no key delivery observed" omits retention and source. Returned until completeness argument supplied. **Lesson:** EV-3.

### Scenario D

A clause is cited from Release 18 while the deployment runs Release 15. The claim is regraded against the deployment release. **Lesson:** EV-5.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Absence argument | Completeness justification (source, window, control) for a negative observation |
| Evidence tier | Synthetic / measured / documented / standardised provenance label |
| Property statement | Peer-boundary-phase-protection-condition-failure formulation (§3.2) |
| Review pipeline | Claim → sourcing → property → evidence → lane → grade → report (§4.1) |
| Synthetic trace | Constructed trace with known ground truth used to test method, not prevalence |

## 18. Technical Interview Questions

1. Which specification families must be cross-referenced to source one identity-presentation property? Give an example chain.
2. Write a property statement for LTE NAS security-mode activation from memory of the format.
3. What distinguishes a synthetic trace finding from a measured deployment finding?
4. What three elements make an absence claim professional?
5. How do you lane-label a mixed trace line by line?
6. Why is reproducibility part of security quality in documentation research?
7. Which grades may never be assigned from offline analysis alone, and why?

## 19. Knowledge Assessment

**Short answers:**

1. Which items belong in the property statement format?
2. What does EV-5 name?
3. What must a synthetic trace state about provenance?
4. Which document families anchor NAS procedure placement for LTE and 5G?

**Applied:**

5. Grade: (a) "Synthetic trace shows identity before security mode" → ?; (b) "Absence of NGAP association proves rogue cell" → ?; (c) "Clause from Rel-18 applied to Rel-15 deployment" → ?.
6. Produce the one-page review note for the Exercise 2 trace's first gradable finding.

**Answer-key outline:** (1) Peer, procedure, protection, condition, failure, boundary. (2) Specification-release mismatch. (3) Fictional/constructed origin and known ground truth. (4) TS 24.301; TS 24.501. (5) (a) standardised ordering illustrated (synthetic); (b) returned: absence argument incomplete, lane merge; (c) returned: regrade against deployment release.

## 20. Summary

Evaluating protocol security is the disciplined conversion of specification sentences into property statements, then into evidence requests, then into lane-labelled, graded, scoped conclusions. Offline synthetic analysis tests method and illustrates specified structure; it never establishes prevalence or adversary capability. The five-item extraction (peer authentication, message protection, freshness, failure semantics, key custody) is the reusable instrument for every protocol and every future generation. This closes Module 06. Module 07 next turns to Software-Defined Radio and RF research as receive-only, offline, authorised laboratory practice.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
2. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
3. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38413.htm
4. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
5. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/23501.htm

**Research context**

6. Methodological practice follows the course's own evidence-grading conventions (Modules 03, 05, 08) and the published research record reviewed in Module 15. No new empirical claim is made in this lesson.

---
