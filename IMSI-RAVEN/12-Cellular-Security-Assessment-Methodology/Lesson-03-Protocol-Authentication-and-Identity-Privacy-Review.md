# Lesson 03: Protocol, Authentication, and Identity-Privacy Review

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Perform a protocol-security review from specifications and architecture artefacts using the five-item extraction (peer authentication, message protection, freshness, failure semantics, key custody) per protocol and interface.
2. Perform an authentication review: AKA directionality, home control, context separation, failure paths, and vector custody per generation.
3. Perform an identity-privacy review using the Module 02 registers: presentation forms per regime, temporary lifecycle, concealment realisation, and per-observer-class residuals.
4. Produce review findings in the standard format (statement, register ID, grade, status, owner, closing question) with strict separation of protocol, authentication, and privacy findings.
5. Detect the classic cross-cutting review errors: mechanism credited outside its scope, phase ordering inverted, generation label substituted for path set, and privacy row merged with AKA row.
6. Hand off to validation (Lesson 04): for each finding, the exact artefact or measurement that would verify or refute it.

## 2. Introduction

Module 12 Lesson 02 mapped the architecture. This lesson reviews three tightly coupled layers inside it: protocol security (what the messages can and cannot protect), authentication (who proves what to whom, with what home authority), and identity privacy (what a subscriber reveals, to which observer class, at which phase). The three are separate registers in this course, and the professional skill is keeping their findings separate while reading them from the same specifications.

The output is a finding set with verification requests - never a verdict. Validation, risk assessment, and retest are Lesson 04's subject.

## 3. Technical Background

### 3.1 Protocol-security review procedure

For each protocol/interface in scope (from Lesson 02's register): extract the five items from the specification text (Module 06 Lesson 06 method) - peer authentication, message protection, freshness, failure semantics, key custody. Record per item: what the specification provides, what is policy/deployment, and the TS family citing it. Grade S for specification facts; I for deployment-dependent ones pending artefact.

### 3.2 Authentication review procedure

Per generation column: AKA form (one-way/mutual/home-confirmed), keys and contexts (role names only), SQN/freshness roles, failure classes and permitted responses, vector custody points. Check for: unverified enforcement assumptions; interworking reversion paths; failure-policy privacy ordering; confirmation presence in 5G. Cite TS 33.102/33.401/33.501 and NAS families.

### 3.3 Identity-privacy review procedure

From Module 02: presentation form per phase/regime (IMSI conditions vs. SUCI), temporary lifecycle expectations (reallocation, paging, mapping retention), concealment realisation evidence status (provisioning artefacts requested, not assumed), equipment plane placement, and per-observer-class residual matrix (Module 09 Lesson 03 template). Findings cite ID/PSR/LS/SS register rows.

### 3.4 Standard findings (course templates)

- PR-1 Mechanism outside scope (e.g., ciphering credited against identity presentation; NAS integrity against false cell).
- PR-2 Phase inversion (post-activation protection claimed for pre-activation branch).
- PR-3 Generation label for path set (estate claim without per-population scoping).
- PR-4 Privacy/AKA row merge (concealment and authentication blended).
- PR-5 Policy assumed, not evidenced (request restraint/allocation/retention claimed without artefact).
- PR-6 Failure-path overreach (re-identification policy unexamined).
- PR-7 Realisation unverified (SUCI provisioning assumed correct).

Each finding: statement, register ID, grade, status, owner, closing question/artefact.

### 3.5 Review-to-validation handoff

## 4. Architecture and Internal Working

### 4.1 Review pipeline

Scope register (Lesson 02) -> protocol extraction (five items per interface) -> authentication column walk -> privacy register walk -> finding assembly with register IDs -> cross-error audit (PR-1..PR-7) -> verification-request list -> handoff.

### 4.2 Separation rules

Protocol findings describe message-level protection properties. Authentication findings describe proof/authority properties. Privacy findings describe observability/residuals per class. A finding citing rows from two registers must be split; merged findings are returned (PR-4).

### 4.3 Grading in review

S: TS-derived facts (e.g., SUCI concealment at registration; home-only resolution; NAS/AS split). I: deployment realisation (provisioning, request policy, retention) - each with the artefact requested. X/D only from cited literature (Module 15 classes), never asserted from the review itself. H: hypotheses converted to closing questions.

### 4.4 Review completeness check

Scope coverage: every Lesson 02 surface row addressed (reviewed / excluded with reason / open). Every generation column represented. Every PR template considered. Handoff list non-empty per open finding.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph LAYERS["Three coupled registers"]
        direction TB
        PROTO["Protocol review<br/>5-item extraction per interface"]
        AKA["Authentication review<br/>directionality, home control, failures, custody"]
        PRIV["Identity-privacy review<br/>presentation, lifecycle, concealment, residuals"]
    end
    FIND["Findings with register IDs<br/>(split, graded, owner, closing question)"]
    VAL["Validation request list<br/>(Lesson 04)"]
    LAYERS --> FIND --> VAL
```

*Figure 1 - The three registers converge into one finding set with per-row traceability.*

```mermaid
flowchart TB
    subgraph ERR["Cross-error audit (PR templates)"]
        direction TB
        E1["Outside-scope credit"]
        E2["Phase inversion"]
        E3["Label-for-path"]
        E4["Row merge"]
        E5["Policy assumed"]
        E6["Failure overreach"]
        E7["Realisation unverified"]
    end
    ERR --> OK["Findings that survive"]
```

*Figure 2 - The seven templates applied before acceptance.*

## 6. Cellular Technologies Involved

All generation columns in scope per engagement: GSM/UMTS legacy rows, LTE/EPS, 5G SA (SUCI/home confirmation), NSA anchoring, interworking. The review records each column's protocol, authentication, and privacy rows separately; path-set population scoping is mandatory.

## 7. Protocols and Interfaces

Specification families used: NAS (TS 24.008/24.301/24.501), RRC (TS 36.331/38.331 lineages), RAN-core (TS 36.413/38.413), security architecture (TS 33.102/33.401/33.501), SBI/service realisation (TS 29.500/33.310 context). No message contents are reproduced; the review cites families and property statements.

## 8. Authentication and Security Mechanisms

## 9. Attack Surface Analysis

Review-error surfaces (extension of the RV register):

- RV-5 Register blending (PR-4).
- RV-6 Scope credit error (PR-1).
- RV-7 Phase misorder (PR-2).
- RV-8 Unverified realisation cited as fact (PR-5/PR-7).

Controls in §13.
Controls in §13.

## 10. Threat Model

- **Assessment object:** the estate's protocol/authentication/privacy posture as documented (Lesson 02 scope).
- **Error adversaries:** the PR/RV templates (§3.4, §9) - review quality is the adversary here.
- **Stakeholders:** operator (remediation), auditor (traceability), users (privacy residuals).
- **Assumptions under test:** register IDs correct; grades attached; separation enforced; handoff complete.

## 11. Documented Vulnerabilities and Research

- Specification facts are the course's verified TS families.
- Literature classes (X/D) enter only by citation: false-cell demonstrations, paging/linkage measurements, SUCI analyses, interconnection incidents - all fully referenced in Module 15.
- Implementation-dependent rows are explicitly pending artefacts.
- Negative record restated: no consensus unanchored (ii)-permanent against correct SA; no ciphering/integrity credit against presentation.

## 12. Offensive Security Research Perspective

The adversarial skill is attacking the review's own findings: which register does this row really belong to? Is the mechanism inside its scope? Is the phase correct? Has the policy been evidenced? The seven PR templates are the checklist form of that attack.

## 13. Defensive Security Analysis

- RV-5: one register per finding; split on second citation.
- RV-6: scope sentence in every finding (mechanism, phase, boundary).
- RV-7: phase labels mandatory in statement fields.
- RV-8: status field (verified/assumed/unknown) with artefact or closing question.
- Handoff: verification request per open finding; empty handoff returned.

## 14. Detection and Mitigation

Detection: second-reviewer audit against PR templates and register IDs. Mitigation: split, regrade, request artefact, or return. Retest: findings rechecked after validation results (Lesson 04).

## 15. Research Exercise

1. For the fictional engagement (Module 12 Lesson 01), extract the five items for two interfaces (N1 NAS; S1-MME) with TS families.
2. Walk the SA column for authentication and privacy reviews; list every I-grade item with its requested artefact.
3. Assemble six findings across PR-1..PR-7 (at least one each of PR-1, PR-4, PR-7) from fictional drafts you write.
4. For each finding, write the verification request that Lesson 04 would execute.

## 16. Example Scenarios

### Scenario A - Outside-scope credit caught

Draft: "RRC integrity protects against false eNodeB." PR-1 finding: AS integrity is hop-scoped; no legitimate AS peer exists in a false-cell model. Corrected: presentation/attribution rows cited instead. **Lesson:** scope errors are the commonest review defect.

### Scenario B - Row merge split

Draft: "SUCI and 5G AKA protect identity." Split: PR-4 into concealment (P3) and authentication (P4) findings, separate register IDs and owners.

### Scenario C - Realisation unverified

Draft: "SUCI provisioned." PR-7: status unknown; requested provisioning QA summary and scheme policy statement.

### Scenario D - Phase inversion

Draft: "NAS integrity prevents the IMSI request." PR-2: the request precedes activation by procedure order; corrected to policy-restraint finding.

## 18. Technical Interview Questions

1. Name the five extraction items and one specification question each.
2. Which authentication row changed at 5G, and which privacy row changed, and why must they stay separate?
3. What makes a finding "I-grade", and what artefact usually moves it?
4. Why does every finding need a closing question?
5. How do the PR templates map to the course's repeated error classes?
6. Which review output feeds Lesson 04 directly, and in what form?
7. How is a privacy residual stated without an estate adjective?

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Five-item extraction | Peer authentication, message protection, freshness, failure semantics, key custody |
| Finding record | Statement + register ID + grade + status + owner + closing question |
| PR-1..PR-7 | Standard findings templates (scope credit, phase inversion, label-for-path, row merge, policy assumed, failure overreach, realisation unverified) |
| Register blending | Merging rows from two registers into one finding (prohibited) |
| Status | verified / assumed-protected / unknown (artefact-linked) |
| Verification request | The specific artefact or measurement that would settle a finding |

## 19. Knowledge Assessment

**Short answers:**

1. Which template covers row merging?
2. Which template covers assumed policy?
3. Which register ID family covers SUCI provisioning defects?
4. What is the result of a finding with two register IDs?

**Applied:**

5. Write the finding for: "Ciphering is enabled, so the subscriber is protected from tracking." (template, register, grade, correction)
6. Extract the five items for S1-MME in one table row set (families only).

**Answer-key outline:** (1) PR-4. (2) PR-5. (3) ID-3. (4) Returned - must split. (5) PR-1/RV-6; tracking rows (PSR/LS); correct statement: ciphering bounds content confidentiality per class, not linkage; lifecycle and concealment rows own tracking. (6) Per §3.1 table.

## 20. Summary

Protocol, authentication, and identity-privacy review is one procedure with three registers: extract five protocol items per interface, walk AKA columns, walk privacy rows, assemble split findings with register IDs and grades, audit against seven templates, and hand off a verification-request list. The output is disciplined questions, not verdicts. Lesson 04 now performs controlled validation of those requests, risk-assesses results, and manages retesting.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
2. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 33.401, *SAE Security architecture* - https://www.3gpp.org/ftp/Specs/html-info/33401.htm
5. 3GPP TS 33.102, *3G security; Security architecture* - https://www.3gpp.org/ftp/Specs/html-info/33102.htm
6. 3GPP TS 23.003, *Numbering, addressing and identification* - https://www.3gpp.org/ftp/Specs/html-info/23003.htm

**Research context**

7. The primary literature behind the graded rows is reviewed with full, verified citations in Module 15. No prevalence claim is asserted here.

---
