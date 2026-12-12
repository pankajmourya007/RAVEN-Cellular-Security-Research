# Lesson 05: Evidence Grading — Theoretical vs. Demonstrated vs. Documented

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Apply the course's five-grade evidence scale (S/I/X/D/H) precisely, including the rule that grades attach to statements, not to documents or products.
2. Distinguish evidence that *raises* a grade (reproducible conditions, primary artefacts, deployment measurements) from evidence that *lowers* or *bounds* it (negative results, ceiling arguments, confounders).
3. Grade the Module 08 technique families (T01–T22) consistently and defensibly.
4. Execute the return-ungraded path: identify missing elements in a claim and specify the minimum evidence that would make it gradeable.
5. Detect the five canonical grading defects (capability-as-deployment, condition-stripping, lane-merge, tier-inflation, absence-without-completeness) in a draft.

## 2. Introduction

Every record in Module 08 carries an evidence status field. This closing lesson makes that field's discipline explicit, because the difference between a research-grade telecom-security statement and folklore is almost always a grading decision: what was shown, under which conditions, by whom, and what was not shown at all.

The method is deliberately conservative. Grades can be lowered by analysis alone (a ceiling argument), but raised only by evidence (a demonstration, a measurement, a document). This asymmetry is what keeps the course's claims honest in both directions.

## 3. Technical Background

### 3.1 The five grades (normative definitions)

- **S - Standardised:** the property is stated in current specifications (cite TS family + clause-level check).
- **I - Implementation-dependent:** the outcome varies with deployment/device/configuration, so the claim requires named artefacts and scope.
- **X - Experimentally demonstrated:** published, reproducible under stated conditions (lab or controlled measurement), with the conditions quoted.
- **D - Documented incident class:** public record (advisories, court/regulator records, peer-reviewed measurement of real deployments) attests the class; per-case details are graded individually.
- **H - Hypothetical/theoretical:** plausible from mechanism analysis, unverified by any of the above. Never reported as confirmed.

A single statement may carry several grades for different parts (for example, "conditions are S; field prevalence is I; lab elicitation is X"). Splitting the statement is mandatory before grading.

### 3.2 Grades attach to statements

Grading errors frequently come from grading a *noun* rather than a sentence: "5G is secure" (ungradeable as written) versus "SUPI is concealed as SUCI in SA initial registration as specified" (S). The method: rewrite to a property statement (peer, boundary, phase, protection, condition, failure - Module 06 Lesson 06) and then grade.

### 3.3 What raises and lowers a grade

Raises: primary specification clause match; peer-reviewed/public reproducible demonstration; measured deployment data with method; documented incident record.

Lowers/bounds: negative results (no consensus demonstration); ceiling argument (architectural impossibility within adversary class); confounder identification (the observation could be benign); condition stripping (the demonstration depended on circumstances the claim omits).

Neither direction requires an adversary; both require evidence and reasoning.

## 4. Architecture and Internal Working

### 4.1 Grading workflow

1. **Split** the statement into single-property claims.
2. **Format** each as a property statement with lane and boundary.
3. **Search** for the best available evidence tier (specification / demonstration / measurement / incident / none).
4. **Assign** the grade with scope (population, path, conditions).
5. **Attach** the ceiling/bounds from the course's wall analyses.
6. **Record** the residue: what evidence would change the grade.

### 4.2 Worked grading of the T-families

| Family | Core statement | Grade | Bounds/residual |
| --- | --- | --- | --- |
| T01/T08 | IMSI presented at initial access under legacy conditions to a false cell | S conditions + X lab; I field | SUCI wall on SA; path set |
| T02-T04/T16 | Temporary/metadata linkage when lifecycle undisciplined | X measured + I | Prevention-weighted; per deployment |
| T05 | SUCI defects reopen disclosure | I | Provisioning artefacts; no general defect |
| T06/T21 | Custody-based association | D class + I | Governance lane only |
| T07 | Camping on false claims | S premise + X lab | Universal premise; privacy-inert without yield |
| T09 | Negotiation downgrade acceptance | I (+legacy crypto classes documented) | Policy/device scoped |
| T10/T11 | Regime/interworking downgrade reach | S mechanisms + I reach + D class downgrade research | K-conjuncts |
| T12 | Availability effects | H to D per incident | Quantified only per case |
| T13/T14 | Pre-security classes; failure policy | S structure; I policy; X lab class | P4 wall |
| T15 | UE counter defects | I per class | No product asserted |
| T17 | Broadcast inference | S premise; X measurement studies | No permanent identity |
| T18-T22 | Infrastructure assurance | S options; I realisation; D for interconnection class | C/D/E lanes only |

*Table 1 - Grading summary. Every cell is defensible from the course's cited specification families and deferred literature.*

### 4.3 The return-ungraded path

A claim returns ungraded when: (a) no regime/path is named; (b) conditions are not stated; (c) it exceeds a ceiling (adversary-class mismatch); (d) it merges lanes; (e) it asserts prevalence from lab evidence; (f) it cites a release not matching the deployment.

Return format: *ungraded - missing [element(s)]; minimum evidence to grade: [list]*. Example: "Ungraded - missing path anchoring and presentation record; minimum evidence: SA-vs-NSA classification, provisioning audit summary, per-episode identity form."

### 4.4 Canonical grading defects

- **Capability-as-deployment:** spec/lab capability reported as field reality.
- **Condition-stripping:** demonstrated conditions omitted.
- **Lane-merge:** C/D/E finding inside a B-lane claim.
- **Tier inflation:** H or I promoted to X/D without a source.
- **Absence-without-completeness:** "no records, therefore rogue" without logging-completeness argument (Module 03 Lesson 05).

## 5. Architecture Diagram

```mermaid
flowchart TD
    CL["Claim"]
    SPL["Split into single-property statements"]
    FMT["Format: peer-boundary-phase-protection-condition"]
    EV{"Best evidence tier?"}
    S["S - Specification"]
    X["X - Demonstration"]
    D["D - Documented"]
    I["I - Implementation-dependent"]
    H["H - Hypothetical"]
    BOUND["Attach bounds/ceiling"]
    RES["Record residue: what would change grade"]
    CL --> SPL --> FMT --> EV
    EV --> S
    EV --> X
    EV --> D
    EV --> I
    EV --> H
    S --> BOUND
    X --> BOUND
    D --> BOUND
    I --> BOUND
    H --> BOUND
    BOUND --> RES
```

*Figure 1 - Grading workflow. The exit edge (residue) makes every grade reviewable and falsifiable.*

## 6. Cellular Technologies Involved

The method is technology-generic; it is applied here to GSM/UMTS/LTE/5G SA/NSA records as cited.

## 7. Protocols and Interfaces

Grading references the protocol families of the records (TS 24.008/24.301/24.501 NAS; 36.331/38.331 RRC; 36.413/38.413 RAN-core; 33.102/33.401/33.501 security). The method adds no protocol content.

## 8. Authentication and Security Mechanisms

Grades of identification/presentation mechanisms must cite the AKA/SUCI walls as bounds (S and ceiling). Grades of infrastructure mechanisms cite domain-security options. No grade overrides a wall without new primary evidence - the discipline that keeps the course's negative results intact.

## 9. Attack Surface Analysis

Grading-defect surfaces: EV-1 (over-claim), EV-2 (tier mix), EV-3 (absence), EV-4 (reproducibility), EV-5 (release mismatch) from Module 06 Lesson 06, plus the five canonical defects (§4.4). Each has a review control: split, condition quote, lane label, source check, completeness argument.

## 10. Threat Model

- The "adversary" is analytical error and, secondarily, deliberate misrepresentation in vendor/media material.
- Assets: accuracy, reproducibility, and calibrated confidence of security statements.
- Assumptions under test: sources are primary and release-matched; conditions accompany demonstrations; lanes are labelled; absence arguments are complete.
- Consequences of failure: misdirected investment (over- or under-protection), credibility loss, and policy error - the reason this closing lesson treats grading as a technical control, not an editorial nicety.

## 11. Documented Vulnerabilities and Research

- **Standardised:** the specification facts referenced by S grades exist in the TS families cited throughout the course (each earlier lesson cites its own).
- **Demonstrated:** X grades rest on the published research record reviewed in Module 15 (false-cell studies, measurements, SUCI analyses).
- **Documented:** D grades rest on advisories/incident reporting for interconnection and infrastructure classes.
- **Negative record:** the course's bounding absences (no consensus unanchored (iv) in mutual regimes; no consensus cleartext SUPI vs. correct SA; single-indicator detection refuted) are themselves graded results and are preserved by this method.
- **Implementation-dependent:** I grades require named artefacts per deployment.

## 12. Offensive Security Research Perspective

Grading symmetrically is the professional adversarial skill: attack your own claims with the same instruments you would apply to an adversary's narrative. Write the strongest version of the counter-claim, find its best evidence tier, and only then fix your grade. This habit - applied by the course itself to its own sufficiency claims - is what distinguishes research from advocacy in both directions.

## 13. Defensive Security Analysis

- Enforce the return-ungraded format (§4.3) in every artefact.
- Require the residue line (§4.1 step 6) for every grade.
- Apply the canonical-defect checklist (§4.4) at review.
- Keep per-family registers (Table 1) as living references; regrade when primary literature is verified in Module 15.

## 14. Detection and Mitigation

Detection of grading defects is peer review against the checklist; mitigation is rewrite (split/condition/lane/source/completeness). Programme-level detection: sample audits of published artefacts against Table 1 expectations; mitigation: templates and reviewer sign-off. No network telemetry is involved - this is a documentation-security control.

## 15. Research Exercise

1. Take five statements from earlier lessons (any module) and regrade them from memory with scope and bounds; then check against the lesson and record discrepancies.
2. For three draft claims - (a) "IMSI catchers work on 5G", (b) "SUCI is unlinkable", (c) "SS7 access means subscriber tracking in our network" - produce either a graded finding or a return-ungraded note with the minimum evidence list.
3. Classify five defects by canonical type: capability-as-deployment; condition-stripping; lane-merge; tier-inflation; absence-without-completeness (use invented examples).
4. Write the residue line for T05's SA-provisioning grade and T10's reach grade.

## 16. Example Scenarios

Synthetic operator Fictional-01; all claims fictional.

### Scenario A - Raising a grade with evidence

A claim "temporary-identity reuse enabled linkage in Operator Fictional-01" starts at H. A published measurement with method and scope raises it to X (one studied network), and remains I for other deployments. **Lesson:** evidence raises grades locally; scope prevents universalisation.

### Scenario B - Lowering with a ceiling

A claim "false cell extracted SUPI from SA" starts at H; the SUCI wall argues it cannot hold within class B without another defect. Without primary evidence it stays H (and is typically returned as over-ceiling). **Lesson:** analysis bounds; only evidence raises.

### Scenario C - Splitting a compound statement

"5G is more private than LTE" splits into row-cited sub-statements (presentation S; lifecycle I; paths I). Two sub-grades survive; the adjective does not. **Lesson:** split before grade.

### Scenario D - Return path in operation

A vendor deck claims "fully 5G-secure identity" with no anchoring statement. The reviewer returns: missing path/regime, provisioning evidence, presentation form. **Lesson:** the return is the professional output.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Bounding absence | Negative result that caps a claim's grade |
| Canonical defects | The five grading errors (§4.4) |
| Evidence tier | Specification / demonstration / measurement / incident / none |
| Grade | S/I/X/D/H attached to a statement |
| Residue | What evidence would change the grade |
| Return-ungraded | Formal rejection with missing-element and minimum-evidence list |

## 18. Technical Interview Questions

1. Why do grades attach to statements rather than documents?
2. Give one example each of evidence raising and lowering a grade.
3. What distinguishes X from D?
4. Why is H still worth publishing, and how must it be labelled?
5. What five elements convert a vague claim into a gradeable one?
6. How do ceilings interact with grading (which direction can they move a grade)?
7. What is the residue line for and who uses it?

## 19. Knowledge Assessment

**Short answers:**

1. Define S, X, D in one line each.
2. Which defect type is "lab result reported as field reality"?
3. Which direction can specification analysis alone move a grade?
4. Name two elements of the return-ungraded format.

**Applied:**

5. Grade: (a) "SUPI not presented in SA initial registration as specified"; (b) "paging-based linkage found in three studied LTE networks"; (c) "false cell decrypted VoLTE content in isolation."

**Answer-key outline:** (1) S: in current specifications; X: published reproducible demonstration under conditions; D: attested incident class. (2) Capability-as-deployment. (3) Downward/bounding only. (4) Missing element list; minimum evidence to grade. (5) (a) S; (b) X (measured, scoped) + I elsewhere; (c) rejected/returned - no mechanism path in class B; grade H at best without primary evidence.

## 20. Summary

Evidence grading is the module's central instrument: split claims into property statements, find the best evidence tier, assign a grade with scope, attach architectural bounds, and record what would change the grade. Grades are raised only by evidence and lowered only by evidence or analysis; return-ungraded is a first-class output. Applied across T01-T22, the method yields the course's consistent picture: specified legacy presentation conditions, laboratory-demonstrated elicitation without AKA bypass, measured lifecycle linkage, and infrastructure classes kept in their own lanes. Module 08 is now complete; Module 09 next examines subscriber tracking and privacy threat models.

## 21. Research References

**Standards and technical specifications**

1. This lesson's S-grade anchors are the TS families cited by the records it grades (Modules 02-06 lessons; index pages verified in this project). No new specification is cited.

**Research context**

2. The X/D evidence behind the worked examples is reviewed with full, verified citations in Module 15. Exact bibliographic details are consolidated in `REFERENCES.md` when completed.

---
