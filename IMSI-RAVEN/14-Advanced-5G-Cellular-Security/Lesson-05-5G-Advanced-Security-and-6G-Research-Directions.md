# Lesson 05: 5G-Advanced Security and 6G Research Directions

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Apply the course's four-way status vocabulary to forward-looking security topics: standardised capability, implementation-dependent behaviour, academic proposal, and future research direction.
2. Survey 5G-Advanced themes relevant to this course (identity/privacy evolution, AI/ML in network functions, network energy/automation, satellite/non-terrestrial integration, edge/cloud evolution) attaching the correct status to each.
3. Survey 6G research directions (privacy-by-design, post-quantum considerations, AI-native networks, integrated sensing/communication, non-terrestrial integration) at the same status discipline.
4. Explain the invariant method: ceilings and rows (silent on unbuilt systems; checked against every new claim), home anchoring as an architectural direction, and evidence tiers as the only currency.
5. Pose research questions in this course's format (question, row, artefact, falsifier) for one 5G-Advanced and one 6G topic.
6. Evaluate forward-looking claims in vendor and media material for status inflation.

## 2. Introduction

Standards evolve in releases; deployments lag; research runs ahead of both. The professional risk in forward-looking material is status inflation - reciting an academic proposal or a study item as a deployed capability (Module 08 Lesson 05's tier-inflation applied to the future). This closing lesson of Module 14 therefore does what every other lesson does with its subject: it grades.

## 3. Technical Background

### 3.1 Status vocabulary (four-way, applied)

- **S - Standardised capability:** present in a current published 3GPP specification (cite TS/TR).
- **I - Implementation-dependent behaviour:** exists but varies by deployment/device; requires artefacts.
- **A - Academic proposal:** research literature concept; no standardised or deployed status.
- **F - Future research direction:** open problem stated by standards bodies or research communities; no defined capability.

Every sentence in the survey below carries one; none is promoted.

### 3.2 5G-Advanced themes (status-tagged)

- **AI/ML in network functions (A/S-mixed):** 3GPP study and normative work on AI/ML for RAN and core functions exists across releases (specification-dependent); actual operation is I. Security reading: model supply chain, data used for training, decision authority - the C/D/E lanes again, with the row-preservation rule.
- **Identity/privacy evolution:** SUCI remains the SA baseline (S); further privacy enhancements (e.g., linkability mitigations) are A/F unless specified in current texts; the observer-class residual matrix remains the grading instrument.
- **Non-terrestrial networks (satellite) integration (S in architecture, I in deployment):** security rows are the same registers (TB-1 exposure at long range, registration policy, home anchoring); no new row is created by altitude.
- **Edge/cloud evolution (I):** Lesson 03's platform surfaces continue; claims remain artefact-graded.
- **Network automation/energy (S/I):** management-plane authority expands (the RIC lesson generalises); security is the same governance of policy authority.

### 3.3 6G research directions (A/F-tagged)

- **Privacy-by-design and unlinkability** as explicit design goals (F): would address ID-2/ID-3 residuals if realised; not yet capabilities.
- **Post-quantum considerations (F/A):** long-term key agility questions; the interesting research question is migration of long-lived credentials and vectors, not cipher-swapping.
- **AI-native networks (A/F):** model authority, explainability, and data-governance rows.
- **Integrated communication and sensing (A/F):** new observation classes with privacy implications - a natural extension of the observer-class table if ever standardised.
- **Non-terrestrial/heterogeneous access (A/F):** path-set complexity grows; the per-population rule remains the only honest reporting form.

### 3.4 What does not change

The course's invariants survive any release label: discovery precedes authentication; permanent-identity presentation is a procedure property; home custody is where authority lives; evidence tiers (S/I/X/D/H) are the only currency; and every claim names its row, population, and status. 6G will be analysable with the same instruments - that is the course's real forward-looking claim, and it is structural, not predictive.

## 4. Architecture and Internal Working

### 4.1 Status-discipline workflow for forward claims

Claim intake → locate the anchor (TS/TR, paper, white paper) → assign S/I/A/F → check for promotion by summary (tier inflation) → rewrite with status and scope → attach the row (which register it would move) or mark "no row" (returned).

### 4.2 Research-question format (course standard)

Question | relevant row/register | artefact that would answer | falsifier (what result would refute the hypothesis).

Worked example (5G-Advanced, fictional):

Question: do SUCI presentation residuals change under proposed linkability mitigations?
Row: ID-2/ID-3 (Module 02 register).
Artefact: conformance summary + scheme policy statement + measurement class from literature.
Falsifier: a measured result showing no change in presentation linkage under a claimed mitigation, or a specification showing the mitigation does not apply to presentation.

Worked example (6G, fictional):

Question: would sensing-derived observation classes add new rows to the observer taxonomy?
Row: observer-class table (Module 09 Lesson 01) - proposed extension, not authority.
Artefact: a standardised specification defining the sensed quantity and its exposure.
Falsifier: sensing data shown to be unlinkable to persons by design and measurement.

Both examples show the discipline: A/F status, named row, artefact, falsifier - no capability assertion.

### 4.3 Reading white papers and press releases

Check: what is specified (S)? what is studied (A)? what is envisioned (F)? Is a row named? Is a population named? Is evidence cited? The default for unanchored forward claims is return, as everywhere in this course.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph STATUS["Four-way status"]
        direction TB
        S["S standardised capability<br/>(current TS/TR)"]
        I["I implementation-dependent<br/>(artefact-graded)"]
        A["A academic proposal<br/>(literature concept)"]
        F["F future research direction<br/>(open problem)"]
        S --> I
        A --> F
    end
    NOTE["No promotion by citation chain"]
    STATUS ~~~ NOTE
```

*Figure 1 - Status discipline; arrows show legitimate future movement only via specification/deployment, not rhetoric.*

```mermaid
flowchart TB
    subgraph INVARIANT["Invariants across releases"]
        direction TB
        V1["Discovery precedes authentication"]
        V2["Presentation is a procedure property"]
        V3["Home custody holds authority"]
        V4["Evidence tiers S/I/X/D/H"]
        V5["Row + population + status per claim"]
    end
```

*Figure 2 - The transferable instrument.*

## 6. Cellular Technologies Involved

5G-Advanced release content (consult current 3GPP release indexes; property-level references only), 6G study activities (F/A), AI/ML function work (S/A mixed per release), non-terrestrial access (S architecture / I deployment), and the continuing 2G-5G estate whose rows remain the baseline.

## 7. Protocols and Interfaces

Forward-looking protocol topics are named only where they exist in current work: NAS/RRC evolution and SBI service extensions (S where specified; F otherwise). No protocol content from unfinished work is reproduced; the course cites the verified specification families for anything asserted as standardised.

## 8. Authentication and Security Mechanisms

Existing mechanisms' rows are the baseline (AKA lineage, SUCI, contexts). 6G proposals at A/F status are not mechanisms yet; the lesson records only their research questions. The one structural prediction defensible today: any future mechanism will be graded by the same five-item extraction (peer authentication, message protection, freshness, failure semantics, key custody) - the method is release-independent.

## 9. Attack Surface Analysis

Forward surfaces (as research directions, not capabilities):

- FW-1 AI/ML authority and data surface (C/D/E).
- FW-2 Sensing-data privacy surface (A/F).
- FW-3 Heterogeneous-path complexity surface (composition; existing register logic).
- FW-4 Status-inflation surface (claims).
- FW-5 Model/key-agility surface (long-lived credentials vs. post-quantum migration - F).
Each with a control in §13.

## 10. Threat Model

- **Actors:** standards bodies, vendors, operators, researchers, and the public relying on forward claims.
- **Failure adversaries:** status inflation (FW-4), authority creep (FW-1), privacy-blind sensing design (FW-2), path-set neglect (FW-3), migration neglect (FW-5).
- **Assumptions under test:** status labels anchored; rows named; artefacts attached; invariants checked.
- **Non-claim:** the lesson does not predict 6G capabilities; it fixes the grading discipline that any future claim will face.

## 11. Documented Vulnerabilities and Research

- Anchored today: the standardised baselines of Modules 01-14 (verified TS families).
- Academic/research tier: AI-native, sensing, post-quantum, privacy-by-design literature - cited by class only (Module 15 style).
- Implementation-dependent: current AI/ML and non-terrestrial deployments.
- Negative: no standardised 6G security architecture exists as an asserted capability in this course; any claim otherwise is F/A until anchored.

## 12. Offensive Security Research Perspective

The adversarial question for forward material: what would have to be true for this claim to become S? (A specification defining it, a deployment artefact, a row named.) Writing that condition down converts hype into a research agenda item - and agenda items are what an Advanced module should produce.

## 13. Defensive Security Analysis

- FW-1: AI/ML governance rows as C/D/E findings with authority maps.
- FW-2: any sensing proposal carries a PIA-shaped privacy analysis at A/F status.
- FW-3: per-population path inventories remain mandatory.
- FW-4: four-way status labels mandated in every forward sentence.
- FW-5: credential/vector agility questions recorded with custody owners.

## 14. Detection and Mitigation

Detection of status inflation: review against anchors (§4.1). Mitigation: relabel or return. For future systems: no detection is possible or claimed; the control is claim discipline until capabilities exist and are deployed.

## 15. Research Exercise

1. Label ten forward statements from any public material (yours to invent for exercise) as S/I/A/F with the anchor found or "none".
2. Write one 5G-Advanced and one 6G research question in the §4.2 format, with falsifier.
3. For each of FW-1…FW-5, name the row/register it would touch (or "no row" if none).
4. Draft the three-question check an executive could apply to any "6G security" vendor claim.

## 16. Example Scenarios

### Scenario A - Study item read as capability

"AI-driven security is part of 5G-Advanced." Corrected: AI/ML work status S/A per release content; deployed behaviour I; rows C/D/E with artefact requests. **Lesson:** status before sentence.

### Scenario B - 6G privacy claim

"6G will be unlinkable by design." Graded F (research direction); would move ID-2 rows if specified; falsifier: measured linkage properties. **Lesson:** direction ≠ capability.

### Scenario C - NTN altitude confusion

"Satellite access changes the IMSI-catcher model." Corrected: no new row by altitude; TB-1 range/geometry differences are conditions, not ceilings; path and presentation rows unchanged. **Lesson:** invariants transfer.

### Scenario D - Post-quantum framing

"Quantum migration is an AKA cipher swap." Corrected: F-status analysis of long-lived credential/vector migration with custody owners; no construction is taught.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| A / F status | Academic proposal / future research direction |
| Forward claim | Statement about unbuilt or undeployed capability |
| Invariants | Row-level facts independent of release labels (§3.4) |
| Research question format | Question-row-artefact-falsifier |
| S / I status | Standardised capability / implementation-dependent behaviour |
| Status inflation | Presenting A/F as S/I (or I as S) |

## 18. Technical Interview Questions

1. Apply the four-way vocabulary to AI/ML, NTN, and sensing in one sentence each.
2. Which invariants does every new release inherit, and why?
3. What does a research question need to be falsifiable?
4. How would a future mechanism be analysed with the five-item extraction?
5. Why is post-quantum migration framed as custody/agility rather than algorithm gossip?
6. What row would a standardised sensing capability potentially extend, and by whose authority only?
7. How do you detect status inflation in a vendor deck in under a minute?

## 19. Knowledge Assessment

**Short answers:**

1. Which status is "open problem"?
2. Which status requires an artefact?
3. Which invariant covers presentation?
4. Which surface covers claim inflation?

**Applied:**

5. Grade: (a) "3GPP specifies X"; (b) "vendors deploy Y"; (c) "researchers propose Z"; (d) "6G will solve privacy".
6. Write the falsifier for the question: "does a proposed mitigation reduce SUCI presentation linkability?"

**Answer-key outline:** (1) F. (2) I. (3) Presentation is a procedure property. (4) FW-4. (5) (a) S (anchor); (b) I (artefact); (c) A; (d) F/returned. (6) Measured result showing no reduction, or specification showing inapplicability to presentation.

## 20. Summary

Forward-looking security work is disciplined by a four-way status vocabulary (standardised / implementation-dependent / academic / future), a research-question format with falsifiers, and the course's invariants that no release label retires: discovery-before-authentication, presentation as procedure property, home custody, and evidence tiers. 5G-Advanced themes are tagged where they stand; 6G directions are recorded as directions; status inflation is the returned error. Module 14 completes the Advanced 5G module; Module 15's case studies now apply the whole course to the published record.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
2. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23501.htm
3. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

4. 5G-Advanced/6G security literature at proposal level is cited by class only and reviewed in Module 15. The course asserts no future capability; release content must be checked against current 3GPP documentation at use time.

---
