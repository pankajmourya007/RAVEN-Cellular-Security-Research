# Lesson 04: Controlled Validation, Risk Assessment, and Retesting

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define controlled validation: executing the verification requests from Lesson 03 within scope, using artefacts, synthetic datasets, and documents only, with recorded method and results.
2. Write a validation record per request: hypothesis, artefact/measurement used, result, grade change, residual.
3. Perform risk assessment on validated findings using the course's severity vocabulary: impact classes (identity disclosure, linkage, session exposure, governance) x exposure conditions (path set, population, adversary class) x evidence grade - reported per finding, never blended.
4. Define retest criteria: what change, by whom, verified how, and what closes a finding.
5. Recognise validation anti-patterns: confirmation by assertion, scope escape, silent regrade, and evidence laundering.
6. Produce a fictional validation-and-risk summary table and a closure statement.

## 2. Introduction

Lesson 03 produced questions. Validation answers them with evidence. The governing idea is that in this course's professional context validation is almost always documentary: an operator's configuration summary, a provisioning QA record, a telemetry aggregate, a path inventory, or published research - not a live experiment. That is not a limitation to apologise for; it is where the evidence for the claims this course grades actually lives.

Risk assessment then combines validated results into prioritised findings, and retesting keeps the register honest over time.

## 3. Technical Background

### 3.1 Validation request types (from Lesson 03 handoff)

- **Artefact validation:** configuration summaries, allow-lists, retention schedules, provisioning QA, access models.
- **Telemetry validation:** aggregated operational metrics (request/paging rates, lifetime distributions, resolution failures).
- **Document validation:** plan extracts, authorisation registers, change records.
- **Synthetic validation:** constructed tables/traces testing analytical method (Module 11/10 disciplines) - validates the *method*, not the estate.
- **Literature validation:** published X/D classes assigned to matching rows.

Each type states what it can and cannot move a grade to: artefact -> I to verified; telemetry -> frequency statements; synthetic -> method only; literature -> X/D only where conditions match.

### 3.2 Validation record format

ID | linked finding | hypothesis | evidence used (type + reference) | result (supports/refutes/partial) | grade before/after | residual/open | reviewer.

### 3.3 Risk assessment vocabulary (per finding)

- **Impact class:** identity disclosure (permanent), linkage (pseudonymous), session exposure (legacy), governance (custody/policy), availability.
- **Exposure conditions:** path set and population; adversary class (A/B/C/D/E/F); frequency evidence or its absence.
- **Evidence grade:** S/I-verified/X/D/H.
- **Confidence:** Module 10 level with grounds.

Prioritisation: per finding, impact x exposure x evidence, stated in words (no invented composite score). Findings are ordered by explicit criteria the report lists (e.g., permanent disclosure on largest population with verified evidence first).

### 3.4 Retest criteria

A finding closes when: the owner artefact demonstrates the change (configuration updated / provisioning fixed / retention enforced), the original validation request re-executes with a documented result, and a reviewer confirms no residual. Partial closure records surviving residuals. Reopening triggers: path change, regime change, policy change.

### 3.5 Anti-patterns

- **Confirmation by assertion:** owner's statement accepted without artefact.
- **Scope escape:** validation on a different population/interface than the finding.
- **Silent regrade:** grade changed without record.
- **Evidence laundering:** synthetic results cited as estate evidence; literature classes cited as local findings.

## 4. Architecture and Internal Working

### 4.1 Validation pipeline

Request list (Lesson 03) -> request triage (type, owner, feasibility) -> evidence gathering under authorisation -> per-request records -> grade updates -> consolidated finding set -> risk assessment -> prioritised register -> retest cycle -> closure statements.

### 4.2 Worked example (fictional)

Finding: PR-7 "SUCI provisioning unverified" (I-grade). Validation request: personalisation QA summary + scheme policy statement. Result (fictional): QA summary supports correct home-key identity for the batch; scheme policy shows null-concealment prohibited except emergency. Grade: I -> verified for that population; residual: linkability rows remain (separate findings). Risk entry: impact = identity-disclosure prevention confirmed; exposure = SA population; evidence = verified; priority per report criteria - with the *separate* lifecycle findings retained.

### 4.3 Aggregation and privacy

Validation evidence is aggregated/minimised (Module 09 Lesson 04); record-level personal data is out of scope for this course's engagements; if encountered, stop conditions apply (Lesson 01).

### 4.4 Reporting interfaces

Validation records and the risk register feed Lesson 05's report structure (executive summary, method, findings with evidence, risk, retest plan, limitations, non-conclusions).

## 5. Architecture Diagram

```mermaid
flowchart LR
    REQ["Verification requests"]
    TRI["Triage<br/>(type, owner, feasibility)"]
    EVI["Evidence under authorisation<br/>(artefact / telemetry / document / synthetic / literature)"]
    REC["Per-request record"]
    GRD["Grade update"]
    RISK["Risk assessment<br/>(impact x exposure x evidence, words)"]
    REG["Prioritised register"]
    RET["Retest cycle"]
    CLO["Closure statements"]
    REQ --> TRI --> EVI --> REC --> GRD --> RISK --> REG --> RET --> CLO
```

*Figure 1 - Validation to closure; each stage artefact-backed.*

```mermaid
flowchart TB
    subgraph EVID["What evidence can move what"]
        direction TB
        A1["Artefact => I to verified"]
        A2["Telemetry => frequency statements"]
        A3["Synthetic => method only"]
        A4["Literature => X/D class only, conditions matched"]
    end
    NOTE["Nothing here raises an H to X about a live estate"]
    EVID ~~~ NOTE
```

*Figure 2 - Evidence-to-grade rules (§3.1).*

## 6. Cellular Technologies Involved

Validation contexts span the course's objects: SA provisioning/scheme policy (UDM), LTE request/paging policy (MME), legacy admission (planning), transport profiles (RAN/core), SBI governance (platform), temporary lifecycle (serving nodes), interworking inventories (translation functions).

## 7. Protocols and Interfaces

Evidence interfaces are documentary/telemetry surfaces tied to the verified protocol families; no protocol interaction occurs. Telemetry aggregates derive from S1AP/NGAP/Diameter/SBI record systems as described in Modules 06/11, accessed under authorisation per Lesson 01.

## 8. Authentication and Security Mechanisms

Validation verifies the *realisation* of mechanisms (AKA enforcement, SUCI provisioning, domain protections) rather than their specification. It is the answer to the recurring I-grade: mechanism specified (S) + realisation evidenced (I->verified) => a properly graded finding. Risk assessment then judges preventing properties (identity disclosure) against surviving residuals (linkage, path reachability), keeping registers separate.

## 9. Attack Surface Analysis

- VA-1 Assertion surface (no artefact).
- VA-2 Scope surface (mismatched population).
- VA-3 Regrade surface (silent changes).
- VA-4 Laundering surface (tier mixing).
- VA-5 Retest surface (no re-execution).
- VA-6 Privacy surface (record-level exposure during evidence handling).
Controls in §13.

## 10. Threat Model

- **Assessment object:** the estate's documented posture (Lesson 01/02 scope).
- **Error adversaries:** VA-1..VA-6 (validation quality) - the lesson's adversary.
- **Stakeholders:** operator owners (each finding's field 12 owner), auditors, users (residual privacy).
- **Assumptions under test:** request-to-record completeness; evidence type matched to grade rule; risk stated in words per finding; retest defined.

## 11. Documented Vulnerabilities and Research

- Specification facts (S) from the course's TS families; literature X/D only by citation (Module 15).
- Validation practice follows standard security-assessment methodology; telemetry-based verification is documented practice in operator security.
- Implementation-dependent: every estate-specific result.
- Negative: no validation type in this course's scope can demonstrate live-network adversary capability; none is claimed.

## 12. Offensive Security Research Perspective

Attack your own validation: is the evidence from the same scope? Does it really move the grade, or merely restate? What silent regrade or laundering could a careless reviewer accept? The four anti-patterns are the checklist.

## 13. Defensive Security Analysis

- VA-1: artefact reference mandatory per record.
- VA-2: population/interface fields copied from the linked finding.
- VA-3: before/after grades with reason in the record.
- VA-4: evidence-type tags enforced; synthetic/literature cannot fill estate-evidence fields.
- VA-5: retest re-executes the original request and records the result.
- VA-6: aggregated evidence only; PIA retention/access.

## 14. Detection and Mitigation

Detection: reviewer sampling of records against artefacts; regrade audit trails; retest spot checks. Mitigation: restore records, downgrade claim, or return finding. Closure requires reviewer sign-off (§3.4), not owner assertion.

## 15. Research Exercise

1. Take four findings from Lesson 03 Exercise 3 and write complete validation records with fictional evidence references.
2. Risk table: for each, impact class, exposure conditions, evidence grade, confidence, priority criterion - in words.
3. Define retest criteria for two of them, including the artefact that would reopen them.
4. Spot three anti-patterns in a flawed fictional validation summary you write yourself; then correct it.

## 16. Example Scenarios

### Scenario A - Artefact validation

PR-5 (request restraint assumed): MME configuration summary shows bounded retry policy; record: I->verified; residual: none for that row; separate paging finding remains. **Lesson:** one request, one row.

### Scenario B - Laundering rejected

A synthetic trace is offered as evidence that an estate's paging uses permanent identities. Rejected (VA-4): synthetic validates method; estate claim needs telemetry aggregate.

### Scenario C - Scope escape

Provisioning QA for a different batch is submitted; returned (VA-2); correct batch requested.

### Scenario D - Partial closure

Retention reduced but not technically enforced; closure recorded as partial with residual and reopen trigger.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Artefact validation | Evidence from operator/vendor documents and configurations |
| Closure statement | Reviewer-confirmed result after retest (full/partial + residual) |
| Evidence laundering | Using a lower-tier result for a higher-tier claim |
| Exposure conditions | Path set, population, adversary class, frequency evidence |
| Impact class | Identity disclosure / linkage / session / governance / availability |
| Validation record | Per-request structured result (ID, hypothesis, evidence, result, grade, residual) |

## 18. Technical Interview Questions

1. Why is documentary validation the primary mode in this course?
2. Which evidence types can move an I grade, and which cannot?
3. Distinguish validation from verification of a specification fact (S).
4. What does a risk entry contain and what does it explicitly avoid?
5. Define full vs. partial closure with an example of each.
6. Name and refute the four anti-patterns.
7. How does privacy apply to evidence handling in validation?

## 19. Knowledge Assessment

**Short answers:**

1. What is the evidence-to-grade rule for synthetic data?
2. What must every validation record link to?
3. Who signs a closure?
4. Which anti-pattern is "owner says it is fixed"?

**Applied:**

5. Grade: (a) telemetry shows paging mix corrected; (b) literature class cited to close a local H finding; (c) retest re-executes original request with recorded result.
6. Write the risk entry (words) for a verified permanent-presentation finding on a legacy fleet vs. a SUCI-provisioning residual on SA handsets.

**Answer-key outline:** (1) Method only. (2) Its finding (and register ID). (3) Reviewing assessor. (4) Confirmation by assertion (VA-1). (5) (a) Valid frequency evidence; (b) Invalid locally (VA-4) - only X/D class general; (c) Correct closure. (6) Separate entries: legacy-fleet permanent presentation (impact: identity disclosure; exposure: admitted column; evidence: verified) ranked above SA provisioning residual (impact: prevention assurance; exposure: whole SA population; evidence: verified) per stated criteria - order justified, not blended.

## 20. Summary

Controlled validation turns review questions into artefact-backed records under fixed evidence-to-grade rules; risk assessment then states each finding's impact, exposure, evidence, and confidence in words, with an explicit prioritisation criterion; retesting closes findings only by re-execution and reviewer sign-off. Anti-patterns (assertion, scope escape, silent regrade, laundering) are the failure modes controlled throughout. Lesson 05 now consolidates the module into professional reporting.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
2. 3GPP TS 33.401, *SAE Security architecture* - https://www.3gpp.org/ftp/Specs/html-info/33401.htm
3. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

4. Assessment-methodology practice and documented findings classes are reviewed at class level in Module 15. No estate-specific result is asserted here.

---
