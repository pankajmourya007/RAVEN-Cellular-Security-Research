# Lesson 05: Professional Reporting for Telecom Security Research

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Structure a professional telecom security report: executive summary, scope and authority, method, findings (with register IDs, grades, status), risk view, retest plan, limitations and non-conclusions, references, appendices.
2. Write evidence-first findings: one claim per finding, artefact citation, condition preservation, lane label, and a closing question or retest criterion.
3. Calibrate confidence language to evidence (verified / assumed / unknown / demonstrated-class / documented-class / hypothesis) without invented probabilities.
4. Tailor the same evidence to audiences (technical team, executive, regulator/auditor) by changing depth and emphasis, never by changing the grade.
5. Apply review gates: self-check against the course's templates, second-reviewer pass, and redaction/minimisation review before external release.
6. Recognise report anti-patterns (adjectives over artefacts, merged lanes, stripped conditions, capability-as-deployment, sensational summary versus cautious body) and repair them.

## 2. Introduction

Every discipline in this course culminates in a document someone will rely on: an operator deciding investment, an auditor checking claims, a regulator reading a submission, a researcher citing a result. The report is the product. Its quality is measured by whether a competent reader can trace each claim to evidence, understand its scope and conditions, and know what would change it. That is the professional standard this closing lesson of Module 12 - and the entry to Module 15's case-study standards - teaches.

## 3. Technical Background

### 3.1 Report skeleton (course standard)

1. **Executive summary:** findings at a stated level, each one sentence with grade and population; no adjectives unsupported below.
2. **Scope and authority:** what was assessed, under which authorisation, with exclusions verbatim (Lesson 01).
3. **Method:** registers and procedures used (architecture review, three-register review, validation), data sources and their tiers.
4. **Findings:** per finding - statement, register ID, grade, status, owner, evidence artefact, closing question/retest.
5. **Risk view:** per-finding entries in words (§Lesson 04), ordered by the stated criterion; no composite score.
6. **Retest plan:** criteria, owners, triggers.
7. **Limitations and non-conclusions:** what was not assessed and what the evidence cannot establish (mandatory).
8. **References:** specification families and literature classes (verified IDs only).
9. **Appendices:** registers, traces, synthetic datasets, validation records.

### 3.2 Finding-writing rules

One claim per finding; condition quoted; lane label; identity classes named; grade and status attached; owner named; evidence cited by register/appendices; no adjectives beyond evidence; the closing question makes it actionable. A finding that cannot be retested is a narrative - move it to limitations or drop it.

### 3.3 Confidence language ladder

verified fact (artefact) > standardised specification fact > demonstrated class (cited, conditions) > documented incident class (cited) > implementation-dependent (artefact pending) > hypothesis (explicit). Sentences use the ladder's exact vocabulary; percentages appear only when a cited source provides them for that exact claim.

### 3.4 Audience calibration

Same grade, different depth: the executive reads population-scoped statements and decisions requested; the technical team reads register IDs and appendices; the regulator/auditor reads authority, method, limitations, and traceability. Calibration changes *explanation length and emphasis*, never the grade, the conditions, or the non-conclusions.

### 3.5 Review gates

Gate 1 (self): templates PR/VA, register IDs, conditions, lanes.
Gate 2 (peer): independent reviewer re-derives two findings from appendices.
Gate 3 (release): redaction/minimisation (no subscriber-level data; aggregation thresholds; regime provenance), audience rights, publication rules (Module 11 Lesson 05).
Gate 4 (post-release): retest cycle and correction policy.

### 3.6 Report anti-patterns (register)

- RP-1 Adjective-inflation (summary stronger than findings).
- RP-2 Lane merge (infrastructure finding inside false-cell narrative).
- RP-3 Condition stripping ("demonstrated" without its circumstances).
- RP-4 Capability-as-deployment.
- RP-5 Untraceable claim (no register/evidence).
- RP-6 Uncertainty dump (limitations hiding rather than stating).
- RP-7 Privacy over-disclosure in the report itself.

## 4. Architecture and Internal Working

### 4.1 Assembly workflow

Findings register -> per-finding template completion -> risk view -> summary derivation (each summary sentence traced to findings) -> limitations -> audience variants -> review gates -> release -> retest tracking.

### 4.2 Summary derivation rule

Each executive sentence must be a paraphrase of one or more findings with the same or weaker claim strength. The test: for every adjective, point to the finding row that licenses it. Unlicensed adjectives are removed (RP-1 repair).

### 4.3 Worked finding example (fictional)

"F-07 (ID-3, I-grade, status: verified for SA handset population): SUCI home-key provisioning was evidenced correct for the audited batch; null-scheme acceptance is prohibited by policy except in emergency contexts (artefact: provisioning QA summary, scheme policy statement). Residual: presentation-linkability and 5G-GUTI lifecycle rows remain open under F-08/F-09. Owner: home provisioning. Closing question: does batch QA cover all active batches?"

Read it for the rules: register ID, grade, status + population, two artefacts, named residual findings, owner, closing question, zero adjectives.

### 4.4 Risk-view example (fictional, words)

"Ordered by the report's criterion (verified findings affecting the largest population first): F-07 above F-08 (lifecycle, I-grade pending telemetry) above F-09 (legacy fleet, path-scoped). No scores are assigned; ordering follows the stated criterion."

## 5. Architecture Diagram

```mermaid
flowchart LR
    REG["Findings register"] --> TPL["Per-finding template"]
    TPL --> RISK["Risk view (words)"]
    TPL --> SUM["Summary (derived, licensed)"]
    TPL --> LIM["Limitations / non-conclusions"]
    SUM --> AUD["Audience variants"]
    RISK --> AUD
    LIM --> AUD
    AUD --> GATES["Review gates 1-4"]
    GATES --> REL["Release"]
    REL --> RET["Retest tracking"]
```

*Figure 1 - Report assembly; every output traces to the register.*

```mermaid
flowchart TB
    subgraph GATES["Gates"]
        direction TB
        G1["G1 Self-check (templates, IDs, conditions)"]
        G2["G2 Peer re-derivation from appendices"]
        G3["G3 Redaction / rights / publication rules"]
        G4["G4 Post-release retest + correction"]
        G1 --> G2 --> G3 --> G4
    end
```

*Figure 2 - Quality gates.*

## 6. Cellular Technologies Involved

The lesson is technology-neutral but its examples reference the course's objects: identity presentation rows, AKA walls, lifecycle, custody - the reader of a telecom report is expected to know which register a sentence belongs to. Reports about SA, LTE, GSM, roaming, or infrastructure differ in population labels, not in reporting rules.

## 7. Protocols and Interfaces

Report citations use the verified TS families per claim (NAS, RRC, RAN-core, security architecture, SBI). The report itself is an interface: between evidence and decision-maker; its format is the protocol (this skeleton), its integrity rules are the gates.

## 8. Authentication and Security Mechanisms

Not applicable as network mechanisms; the report's analogue is *claim authentication*: every statement carries its evidence link (register/appendices), so readers can verify provenance - the reporting equivalent of hashing evidence. No cryptographic content is introduced.

## 9. Attack Surface Analysis

- RS-1 Summary surface (RP-1).
- RS-2 Lane surface (RP-2).
- RS-3 Condition surface (RP-3/RP-4).
- RS-4 Traceability surface (RP-5).
- RS-5 Limitations surface (RP-6).
- RS-6 Privacy surface (RP-7).
Controls in §13.

## 10. Threat Model

- **Reader adversaries (error classes):** the anti-patterns RP-1..RP-7, which mislead regardless of author intent.
- **Stakeholders:** technical team, executive, regulator/auditor, public (for published work), and the data subjects whose privacy the report must not worsen.
- **Assumptions under test:** traceability of every sentence; grade preservation across audience variants; release rights and redaction; retest ownership.

## 11. Documented Vulnerabilities and Research

- Specification facts per course TS families; literature X/D only by citation (Module 15).
- Reporting methodology follows standard professional practice (structured findings, evidence linkage, limitations).
- Documented failure classes: sensational summaries vs. cautious bodies, lane merging, and capability-as-deployment recur in public security reporting - the RP register is the corrective.
- Implementation-dependent: every audience and organisational context.
- Negative: no report in this course asserts a live-network finding.

## 12. Offensive Security Research Perspective

Write adversarially against your own summary: a hostile grader asks "prove that adjective". The professional posture is that the *weakest* sentence in the report determines its credibility - so the summary is the highest-risk surface, reviewed hardest.

## 13. Defensive Security Analysis

- RS-1: summary-derivation rule (§4.2).
- RS-2: lane labels in every finding.
- RS-3: condition quotes mandatory.
- RS-4: register ID per claim.
- RS-5: non-conclusions section mandatory.
- RS-6: redaction/minimisation gate.
- All: gates 1-4 (§3.5).

## 14. Detection and Mitigation

Detection of report defects: gate 2's independent re-derivation of sample findings; audience-variant diff (same grades?); privacy review. Mitigation: rewrite to evidence, split lanes, restore conditions, or drop claim. Post-release: corrections log under gate 4.

## 15. Research Exercise

1. Write two findings for the fictional engagement (one TB-1 presentation, one TB-4 custody) in the §4.3 template; mark every field.
2. Derive a five-sentence executive summary from your findings, then annotate each adjective's licensing finding.
3. Produce the same two findings in technical and executive variants; diff them for grade/conditions (must be identical).
4. Repair a flawed fictional summary you write containing at least three RP anti-patterns; list repairs by RP ID.

## 16. Example Scenarios

### Scenario A - Summary inflation caught

Draft: "5G identity is secure, though some areas need work." Findings: SA presentation verified for a population; lifecycle I-grade open; legacy fleet path-scoped. Repair: three sentences, one per finding, same grades. **Lesson:** RP-1.

### Scenario B - Lane merge caught

Draft: "The catcher's core intrusion was severe." Repair: split - TB-1 presentation observation vs TB-4 SBI governance finding, separate owners. **Lesson:** RP-2.

### Scenario C - Audience variant preserved grade

Executive and technical versions of F-07 both say "verified for the SA handset population" with the same residual list; depth differs. **Lesson:** calibration without regrade.

### Scenario D - Privacy over-disclosure

Appendix proposed a subscriber-level excerpt for illustrative value: removed at gate 3; aggregated equivalent substituted. **Lesson:** RP-7.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Audience variant | Depth/emphasis-adjusted version with identical grades |
| Confidence ladder | Exact vocabulary mapping statements to evidence |
| Executive summary derivation | Paraphrase rule keeping claim strength ≤ findings |
| Finding template | Statement/register/grade/status/owner/evidence/closing question |
| Gate | Review stage (self, peer, release, post-release) |
| RP-1..RP-7 | Report anti-pattern register |
| Traceability | Every claim linked to a register ID and appendix artefact |

## 18. Technical Interview Questions

1. What does the report skeleton's section order optimise for, and for whom?
2. Apply the adjective test to a summary sentence of your own.
3. How are audience variants produced without regrading?
4. Which gate can a technical author not perform alone, and why?
5. What makes a finding retestable, and what happens if it is not?
6. Which anti-patterns are privacy harms rather than accuracy harms?
7. How does the reporting standard connect Module 12 to Module 15's case studies?

## 19. Knowledge Assessment

**Short answers:**

1. Name the four gates.
2. Name three mandatory finding fields.
3. Which RP covers capability-as-deployment?
4. What must limitations include besides what was not assessed?

**Applied:**

5. Grade: (a) summary "critical breach" over a moderate finding; (b) executive and technical variants with identical grades; (c) report appendix with per-subscriber rows.
6. Write the closing question for a finding "retention schedule exists but enforcement unverified".

**Answer-key outline:** (1) Self, peer, release, post-release. (2) Any three: statement, register ID, grade, status, owner, evidence, closing question. (3) RP-4. (4) What the evidence cannot establish (non-conclusions). (5) (a) RP-1 repair; (b) correct; (c) RP-7 removal. (6) "Does the technical expiry job demonstrate enforcement, and what is its audit record?"

## 20. Summary

Professional reporting is the course's final discipline: findings as templated, register-linked, graded statements; summaries derived under the licensing rule; confidence in exact ladder vocabulary; audience variants that never regrade; mandatory limitations; and four review gates. The RP register names the failure modes that public telecom-security reporting repeatedly exhibits. Module 12 is now complete; Module 15's case-study standards apply these rules to the published record one final time.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
2. 3GPP TS 23.003, *Numbering, addressing and identification* - https://www.3gpp.org/ftp/Specs/html-info/23003.htm
3. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

4. Published telecom-security reporting practice and documented case-study standards are reviewed in Module 15. No live-network claim is asserted in this lesson.

---
