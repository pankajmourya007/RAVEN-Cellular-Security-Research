# Lesson 04: Privacy Impact Assessment for Cellular Research

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define a Privacy Impact Assessment (PIA) for cellular research: purpose, necessity, privacy risks, mitigations, residual risk, decision.
2. Apply a PIA workflow to a fictional research proposal: data inventory by identity type (Module 02 Lesson 05), observer/adversary classes (Module 09 Lesson 01), properties affected (unlinkability/transparency/intervenability), and controls with owners.
3. Distinguish privacy from security analysis: a PIA asks what data relate to whom, why, for how long, and with what lawful basis - independent of the threat-mitigation lenses.
4. Use the course's evidence discipline inside a PIA: no unconditional claims, per-class residuals, named artefacts for every mitigation.
5. Evaluate a PIA for completeness against a checklist and produce the decision record format (approve/re-scope/deny with conditions).
6. Recognise the PIA's place in institutional research governance (ethics review, data protection officer, legal basis) without reproducing legal text.

## 2. Introduction

Every module so far has stated privacy limits per mechanism. A PIA assembles those statements into a decision instrument for a concrete research activity: given this proposal, these data classes, and these observers, is the privacy impact acceptable, with which controls, and under whose accountability? It is the professional bridge between this module's threat models and Module 12's authorised assessment framework.

## 3. Technical Background

### 3.1 PIA definition and triggers

A PIA is a structured analysis documenting: the activity's purpose and necessity; the personal-data inventory (direct identifiers, temporary/pseudonymous values, equipment identifiers, location/metadata, sample data, records); the observer/adversary classes; the privacy properties at stake; mitigations; residual risk; and the decision with conditions and review date.

In cellular research, PIAs are triggered by any handling of real subscriber-derived data, even pseudonymous; by sample-file retention (incidental third-party content, Module 07 Lesson 02B); by record access under lawful process; and by any assessment whose output could describe identifiable persons or small populations.

### 3.2 Method (seven steps)

1. Describe the research question and why personal data are (or are not) necessary.
2. Inventory data by identity type and custody (Module 02 Lesson 05 table; Lesson 06 custody map).
3. Name observer/adversary classes and intended recipients (Module 09 Lesson 01 table).
4. Assess properties per class (Table 1 of Lesson 03; tracking pipeline of Lesson 01).
5. List mitigations as technical controls (minimisation, retention, aggregation, lifecycle, access) each with an artefact.
6. State residual risk per class, graded (Module 08 Lesson 05 vocabulary), with explicit limits.
7. Decide: approve / re-scope / deny, with conditions, owner, and review date.

### 3.3 PIA vs. security risk assessment

Security assessment asks "what can an adversary do to the system?" PIA asks "what does the system do to people?" Both are required and neither substitutes. A research activity may be security-sound (hardened lab, authorised spectrum) yet privacy-questionable (over-retention of incidental third-party content) or vice versa (minimal data yet weak custody). This module supplies the privacy half; Modules 12/13 supply the security half.

### 3.4 Lawful basis and governance references (concept level)

Institutional ethics review, data-protection frameworks (purpose limitation, minimisation, storage limitation, integrity, accountability), and operator agreements for record access. The lesson states the concepts and their roles; it is not legal advice, and jurisdiction-specific text stays with counsel (Module 11 boundaries).

## 4. Architecture and Internal Working

### 4.1 Decision-record structure

Each PIA ends in a record: activity, data classes, classes of observers, property assessment, controls + artefacts, residual grades, decision (approve/re-scope/deny), conditions (e.g., retention 90 days, aggregation threshold, access roles), owner, review date, and change triggers (new data source, path change, retention change).

### 4.2 Data-class inventory template (fictional example)

| Class | Example (fictional) | Sensitivity rationale | Controls requested |
| --- | --- | --- | --- |
| Direct identifier | synthetic SUPI `000000000000000` (never real in course) | person-linkable if real | hash/tokenise at rest |
| Temporary/pseudonym | fictional 5G-GUTI labels | linkable across episodes | short window, aggregate |
| Equipment value | fictional IMEI-class label | device linkage | separate store |
| Location/metadata | fictional TAU series | presence inference | area-level only, retention cap |
| Sample files | fictional I/Q (synthetic) | incidental content risk in real use | access list, expiry |

### 4.3 Aggregation threshold thinking

Reports must not re-identify small populations through detail combinations (rare cell + time + device class). PIA controls: minimum aggregation thresholds, cell/area rounding, suppression rules, and review of any per-case narrative. This is privacy engineering, not censorship: it preserves analytical value while removing singling-out risk.

### 4.4 Residual risk grading

Reuse the five-grade scale: S facts (specified limits), I (deployment-dependent controls), X (demonstrated residual classes from literature), D (documented incident classes), H (hypothetical). A PIA decision cites which grades its approval accepts.

## 5. Architecture Diagram

```mermaid
flowchart TD
    Q["Research question"] --> INV["Data inventory<br/>(identity types, custody)"]
    INV --> OBS["Observer/adversary classes"]
    OBS --> PROP["Property assessment<br/>(per class)"]
    PROP --> MIT["Mitigations + artefacts"]
    MIT --> RES["Residual grades"]
    RES --> DEC{"Decision"}
    DEC -->|"approve"| COND["Conditions + review date"]
    DEC -->|"re-scope"| Q
    DEC -->|"deny"| END["Recorded denial"]
```

*Figure 1 - Seven-step PIA workflow with decision branches (re-scope loops back to the question).*

```mermaid
flowchart LR
    subgraph TWO["Two assessments, never substitutes"]
        direction TB
        SEC["Security risk assessment<br/>adversary vs. system"]
        PIA["PIA<br/>system vs. people"]
    end
    SEC -- independent --> PIA
```

*Figure 2 - Orthogonal assessment families (Module 12 pairs them).*

## 6. Cellular Technologies Involved

Any generation's data artefacts: identity presentations (Module 02), selection/broadcast context (Module 05), records and mappings (Module 02 Lesson 06), samples (Module 07). The PIA is technology-agnostic but cellular-parameterised by these artefacts.

## 7. Protocols and Interfaces

Not protocol-level: the PIA's "interfaces" are data-handling interfaces (storage, access, sharing, publication) and governance interfaces (ethics committee, DPO, operator agreement). The inventory references protocol artefacts only to name data classes (e.g., NAS messages produce registration records).

## 8. Authentication and Security Mechanisms

The PIA's "authentication" analogue is accountability: named owner, documented basis, auditable controls, review triggers. Its "security mechanisms" are the mitigation artefacts (tokenisation, retention jobs, access control, aggregation thresholds) - each verifiable, each listed. No cryptographic design is introduced.

## 9. Attack Surface Analysis

PIA-relevant surfaces: PI-1 over-retention; PI-2 re-identification via detail combination; PI-3 incidental third-party data; PI-4 custody/access failure; PI-5 publication singling-out; PI-6 scope creep (new data sources without review). Each has a PIA control and an artefact (retention schedule, aggregation rules, access matrix, publication checklist, change-trigger register).

## 10. Threat Model

- **Data subjects:** subscribers, device users, bystanders (incidental).
- **Data handlers:** researchers, institutions, storage/cloud providers.
- **Observers/recipients:** publication audiences, collaborators, regulators, lawful authorities.
- **Failure actors:** careless handling (PI-1/PI-3), inference attackers (PI-2/PI-5), custodial intruders (PI-4), scope drift (PI-6).
- **Assumptions under test:** lawful basis documented; controls realised; review triggers honourable; publication rules followed.

## 11. Documented Vulnerabilities and Research

- **Established practice:** privacy-by-design and PIA methodologies are well developed (regulatory and academic); this lesson adapts the standard shape to cellular research.
- **Demonstrated risk classes:** re-identification through combined innocuous details is well documented across data domains; small-population singling-out in telecom-adjacent reporting is a recognised concern.
- **Documented incidents:** data-custody breaches at TB-4 across industries establish the PI-4 class.
- **Implementation-dependent:** organisational adherence; the PIA's value is process evidence (decision records), not assertion.

## 12. Offensive Security Research Perspective

The "adversary" of a PIA is often the well-meaning analyst: combining detail for narrative richness until the report identifies someone. Adversarial PIA review means attacking your own output: could this table single out one person? Could this retention outlive its purpose? Could a new collaborator inherit access by default? The method is self-adversarial, symmetric to Module 08 Lesson 05's grading stance.

## 13. Defensive Security Analysis

Controls per PI surface, with owners: retention jobs (data owner), aggregation thresholds (publication owner), access matrix (platform owner), publication checklist (research lead), change-trigger register (principal investigator), decision record (institutional governance). Every control has an artefact and a retest.

## 14. Detection and Mitigation

Detection of PIA failure in practice: retention-audit mismatches, access-review findings, publication pre-review flags, new-source registration gaps. Mitigation: technical enforcement wherever possible (expiry, thresholds) rather than a policy sentence alone; review dates honoured as triggers. No tooling is specified.

## 15. Research Exercise

1. Draft a one-page PIA for a fictional research activity: analysis of saved synthetic SA traces (no real subscribers) with a collaborator sharing an aggregation threshold of your proposal. Complete all seven steps and the decision record.
2. Re-grade this proposal fragment: "we will retain all captured files indefinitely to support future research". Rewrite with controls and grades.
3. Classify five issues by PI surface: report table showing one device in one cell for one hour; access list unchanged after project end; new data feed added without review; sample file with bystander content; publication naming a rural area with two subscribers.
4. Write the change-trigger register (minimum five triggers) that would force PIA re-review of your draft.

## 16. Example Scenarios

### Scenario A - Approved with conditions

Fictional proposal analysing synthetic traces with 90-day retention, tokenised stores, aggregate-only publication: approve with conditions (review at project end; threshold ≥ k). Grades: I controls, no real data.

### Scenario B - Re-scope

Fictional proposal wants per-case narratives from real record excerpts: re-scope to aggregate summaries; singling-out risk (PI-5) unresolved otherwise.

### Scenario C - Deny

Fictional request to retain intercepted content: deny - outside course scope and no lawful basis.

### Scenario D - Post-approval drift

Fictional project adds a new feed without review: change-trigger breach; PIA reopened; access and retention audited.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Aggregation threshold | Minimum group size before reporting a statistic |
| Change trigger | Event forcing PIA re-review (new source, path, retention) |
| Decision record | Formal approve/re-scope/deny outcome with conditions and owner |
| Incidental third-party data | Data about persons outside the study purpose (bystanders) |
| PIA | Privacy Impact Assessment for a research activity |
| Tokenisation | Replacing direct identifiers with controlled surrogates |

## 18. Technical Interview Questions

1. What does a PIA ask that a security risk assessment does not (and vice versa)?
2. Walk the seven steps for a saved-sample analysis proposal.
3. Why do aggregation thresholds belong in a PIA for cellular research specifically?
4. Which controls must be technically enforced rather than documented, and why?
5. How are residual grades attached to a decision?
6. Which change triggers would reopen an approved PIA?
7. Distinguish data-subject, data-handler, and observer roles in the threat model.

## 19. Knowledge Assessment

**Short answers:**

1. Name four data classes in the inventory template.
2. Which surface covers indefinite retention?
3. What must every mitigation carry?
4. What are the three decision outcomes?

**Applied:**

5. Grade: (a) "90-day technical expiry on sample files"; (b) "retain indefinitely for future research"; (c) "publish per-cell counts with k-threshold".
6. Write the two-line change trigger for adding a new collaborator with store access.

**Answer-key outline:** (1) Direct identifier; temporary; equipment; location/metadata (or samples). (2) PI-1. (3) An artefact proving realisation. (4) Approve; re-scope; deny. (5) (a) control, verifiable; (b) rejected: purpose/minimisation; (c) adequate with suppression rules. (6) Access-review trigger + PIA reopen condition.

## 20. Summary

A PIA converts Module 09's threat models into an accountable decision record for a specific research activity: data classes by identity type, observer classes, per-class property assessment, artefact-backed controls, graded residuals, and an explicit decision with conditions and review triggers. It complements - never substitutes for - security assessment, and it operationalises the course's central privacy discipline: per-class honesty, aggregation ethics, and technical enforcement over paperwork. Module 09 is now complete; Module 10 next turns these methods toward IMSI-catcher detection research.

## 21. Research References

**Standards and technical specifications**

1. This method lesson cites no new 3GPP specification; its data-class vocabulary derives from the verified identity specifications of Module 02 (TS 23.003; TS 24.501) and the security families already cited (TS 33.401/33.501) at concept level.

**Research context**

2. Privacy-by-design and PIA methodology follow established regulatory and academic practice; cellular-specific measurement literature and the Pfitzmann-Hansen privacy vocabulary tradition are reviewed in Module 15. Exact bibliographic details are consolidated in `REFERENCES.md` when completed.

---
