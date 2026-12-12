# Lesson 01: Rogue and False Base Station Concepts

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define a five-category taxonomy of base-station concepts: legitimate, rogue/false, compromised-legitimate, relay-concept, and authorised test equipment.
2. State the discriminating property for each category pair (anchoring, authority, conduct, credentials) and why radio appearance alone never decides.
3. Apply the taxonomy to ambiguous descriptions ("a base station that wasn't in the plan") and produce the decision tree needed to classify.
4. Explain why "rogue" is a relation (to operator authority and subscriber interest) rather than a technical property of a radio.
5. Identify the terminology hazards in media/vendor usage ("fake tower", "stingray-type", "IMSI catcher") and restate them in course terms.
6. Map each category to its correct adversary class, response owner, and evidence sources.

## 2. Introduction

"Rogue base station" names a family of possibilities, not one object. A base station absent from planning data may be a temporary event cell, a misrecorded legacy site, a genuinely illicit transmitter, or a compromised legitimate node. Each has different prerequisites, capabilities, victims, and responses. Investigations that skip taxonomy produce the field's most common professional failure: attributing behaviour and severity of one category to another.

This lesson builds the taxonomy once, precisely, with the discriminating questions ordered so that evidence decides category rather than narrative.

## 3. Technical Background

### 3.1 Why "rogue" is relational

Legitimacy is defined by an operator's authorisation (planning, anchoring, operations) and by subscribers' interests under law. A radio transmitter is not "rogue" in itself: the same hardware could be authorised test equipment in a shielded lab, a legitimate site, or an illicit emitter depending on authority and conduct. Researchers therefore classify by relations:

- **Authority:** is the transmitter operated under a licence, plan entry, and core relationship the operator acknowledges?
- **Anchoring:** is it attached to the serving core with issued contexts?
- **Conduct:** does it serve subscribers' traffic normally, manipulate it, or impersonate for collection?
- **Credentials:** does it hold legitimate network material or only radio-presentation capability?

Four questions, four evidence sources (plan, core records, behaviour, key custody) — the same fork discipline as Module 03 Lesson 05, now generalised beyond a single cell.

### 3.2 The taxonomy (normative for this course)

| Category | Authority | Anchoring | Conduct | Credentials |
| --- | --- | --- | --- | --- |
| L — Legitimate | Operator-acknowledged (planned, licensed, operated) | Yes | Normal service | Legitimate held |
| R — Rogue / false | Unauthorised (no acknowledged relationship) | No | Impersonation/presentation for collection (threat model) | Absent (or relayed, no core material) |
| C-LegitComp — Compromised legitimate | Acknowledged (real site/plan identity) | Yes (real) | Manipulated/malicious inside | Legitimate (misused) |
| Relay-concept | Unauthorised | None of its own (fronting path, no operator-issued contexts) | Presentation + possible session appearance |
| T-Eq — Authorised test equipment | Authorised (lab/licence/venue), often non-public | Isolated test core (not public service) | Conformance/measurement | N/A (test vectors/credentials) |

*Table 1 — Five categories. R and Relay share the anchoring deficit; C-LegitComp shares anchoring with L but not conduct; T-Eq shares radio behaviour with R but not authority nor target (no public subscribers).*

### 3.3 Pairwise discriminants

- **L vs. R:** plan/authority/core records (anchoring). Radio appearance may be identical.
- **L vs. C-LegitComp:** behaviour analytics + O&M/platform forensics (conduct, not anchoring).
- **R vs. C-LegitComp:** the records-exist fork (Module 03 Lesson 05 Figure 2) — the costliest misclassification to reverse.
- **R vs. Relay:** capabilities at the margin (session appearance artefacts); presentation conditions unchanged; both in B-lane for identity yields.
- **R vs. T-Eq:** authority/target set (public subscribers vs. test subscriptions) + spectrum/venue authorisation; laboratory equivalence of mechanisms is the reason the course's practical boundary is shielded authorised testing.
- **A vs. all:** passive observation is none of these (no transmitter); keep it in its own lane.

## 4. Architecture and Internal Working

### 4.1 Classification decision tree (evidence-ordered)

1. **Is the observation a transmitter at all?** No → Adversary A (passive) lane, not a base-station category.
2. **Does the claimed cell identity exist in authoritative planning (or an authorised temporary register)?** This is the authority question and always comes before conduct.
3. **Do core associations/contexts for that identity exist in the event window (with logging-completeness argument)?** Anchoring question: yes + normal conduct → L; yes + anomalous conduct → C-LegitComp; no → R/Relay candidate.
4. **For R-candidates: is there a relay-path appearance without operator contexts?** → relay-concept ceiling analysis (Module 03 Lesson 03 §3.3); otherwise standalone.
5. **Is the regime an authorised test environment (shielded lab, licensed venue, test subscriptions)?** → T-Eq (research context), not R.

The tree is evidence-ordered deliberately: plan and records before behaviour, behaviour before narrative.

### 4.2 Identity and content ceilings per category

- L: full service; not a B-lane adversary (its own security is Module 01/06 subject matter).
- R/Relay: camping premise (i); conditional (ii) per column; (iv) blocked in mutual regimes; (iii) only in legacy GSM compositions. No core or subscriber-data access.
- C-LegitComp: real contexts (AS keys for attached UEs) and a trusted relay position; manipulation within node powers; no long-term subscriber credentials.
- T-Eq: whatever the authorised test environment permits, by design, with no public-subscriber exposure as an authorisation condition.

### 4.3 Classification artefacts and owners

| Question | Artefact | Owner |
| --- | --- | --- |
| In plan/authorised? | Plan database + temporary register extracts | Radio planning/security |
| Anchored? | Core association/context records + completeness statement | Core operations/security |
| Normal conduct? | Behaviour analytics, O&M, platform forensics | SOC/infrastructure IR |
| Authorised test? | Licence, venue/shielding authorisation, test-regime records | Research institution/regulator |

## 5. Architecture Diagram

```mermaid
flowchart TD
    OBS["Base-station-like observation/claim"]
    TX{"Transmitter at all?"}
    PASS["Adversary A (passive) lane"]
    PLAN{"In authoritative plan<br/>or authorised register?"}
    REC{"Core records in window<br/>(completeness argued)?"}
    TEST{"Authorised test regime?"}
    BEH{"Conduct normal?"}
    L["L — Legitimate"]
    CL["C-LegitComp<br/>(infra IR owner)"]
    RR["R / Relay concept<br/>(B-lane ceiling)"]
    TEQ["T-Eq (authorised research)"]
    OBS --> TX
    TX -->|"no"| PASS
    TX -->|"yes"| PLAN
    PLAN -->|"yes"| REC
    PLAN -->|"no"| TEST
    TEST -->|"yes"| TEQ
    TEST -->|"no"| RR
    REC -->|"yes"| BEH
    BEH -->|"yes"| L
    BEH -->|"no"| CL
    REC -->|"no"| RR
```

*Figure 1 — Five-category decision tree. Every branch cites an evidence source; none cites signal strength.*

```mermaid
flowchart LR
    subgraph RADIO["Indistinguishable at radio layer"]
        L2["L"]
        R2["R/Relay"]
        C2["C-LegitComp"]
    end
    subgraph AUTHZ["Evidenced only off-air"]
        PLAN2["Plan/authority"]
        CORE2["Core records"]
        CONDUCT2["Conduct analytics"]
    end
    RADIO --> AUTHZ
```

*Figure 2 — Attribution asymmetry, generalised: three categories look alike on spectrum; only off-air evidence separates them.*

## 6. Cellular Technologies Involved

- **All generations (2G–5G/NSA):** the taxonomy is generation-agnostic; category behaviours instantiate in each regime's procedures (Module 03 registers).
- **Planning systems:** cell identity databases and temporary authorisation processes.
- **Core record systems:** S1/NG associations, contexts, paging, handovers (Module 01 Lesson 05 families).
- **Spectrum regulation:** licensing authority practically distinguishes R from T-Eq in many jurisdictions.
- **Research environments:** shielded/authorised test regimes (Modules 07/12) as the only lawful setting where R-like mechanisms are exercised professionally.

## 7. Protocols and Interfaces

Category-relevant interface facts (no messages): L and C-LegitComp generate records across anchored interface families; R/Relay exercise only TB-1 procedures; T-Eq operates in isolated test topologies (test-core interfaces; no public Uu exposure by authorisation). Evidence therefore attaches to interface families, not device labels: the presence/absence pattern mapped in Module 03 Lesson 05 Table 1 is the classifier's raw material.

## 8. Authentication and Security Mechanisms

- **L:** mutual AKA completes; contexts issued; that is *why* it is distinguishable in records.
- **C-LegitComp:** AKA completes legitimately; the adversary is inside (misuse, not forgery) → detection by conduct/forensics, not authentication.
- **R/Relay:** cannot complete mutual AKA; no contexts; the wall is architectural (Module 04 synthesis).
- **T-Eq:** uses test credentials/vectors in isolated environments; outside public-subscriber authentication security.

Authentication therefore separates R from L reliably, does not separate C-LegitComp (it authenticates), and separates T-Eq only by context. This ordering explains why the B/C fork is the hardest and why taxonomy must precede evidence collection.

## 9. Attack Surface Analysis

Category-indexed surfaces:

- **RS-1 R/Relay identity presentation surface:** per-column P3 conditions (Module 03).
- **RS-2 C-LegitComp anchored-manipulation surface:** node/transport/O&M (Module 01 R2).
- **RS-3 L normal-service surface:** ordinary cellular security (Modules 01/06 subject) — included so categorisation never equates "legitimate" with "secure".
- **RS-4 Test-environment surface:** laboratory configuration/authorisation governance (Modules 07/12) — the safety boundary for mechanism study.
- **RS-5 Classification/evidence surface:** plan, records, conduct, custody artefacts (analyst lane) — failure here causes all documented misattributions.

## 10. Threat Model

- **Categories are not adversaries by themselves.** Each adversary class (Module 03 Lesson 08 catalogue) maps to categories with evidence: B → R/Relay; C → C-LegitComp; A → passive lane; D/E → infrastructure models; F/G → device/provisioning lanes. A category label without an adversary mapping is incomplete.
- **Assets by category:** R/Relay → permanent identity, episode linkability at TB-1; C-LegitComp → session confidentiality/integrity of attached UEs, core signalling integrity; L → ordinary service security; T-Eq → none in scope (authorisation governance instead).
- **Assumptions under test:** plan currency; record completeness; conduct baselines; test-regime authorisation; custody of evidence.
- **Benign confounders:** temporary cells, optimisation, refarming, indoor systems, faults, shared-RAN presentations, emergency cells.

## 11. Documented Vulnerabilities and Research

- **Laboratory record:** false-cell mechanisms demonstrated against test setups in research settings (GSM/LTE classes; Module 15 record). The category studied is R/Relay mechanisms, inside T-Eq-like environments under authorisation.
- **Field/incident record:** documented rogue-cell and compromised-cell incident classes in regulator/operator/court records (Module 15), attributed via records correlation, not radio alone.
- **Negative record:** no documented case in this course's record is asserted where primary evidence is unavailable; popular claims of a device "decrypting 4G/5G calls" are graded as over-ceiling claims per Module 04 synthesis unless an anchored-content path is evidenced.
- **Taxonomy literature:** telecom-security research and standards practice (legitimate vs. false BS distinction) support the five-category structure; exact citations consolidated in Module 15.

## 12. Offensive Security Research Perspective

Analytical use only (no procedures):

1. **Classify before alleging:** apply Figure 1 to every observation set; record evidence per branch.
2. **State ceiling per category:** R/Relay vs. C-LegitComp vs. T-Eq capability sentences differ; blending is the documented error class.
3. **Scope T-Eq appropriately:** mechanism study of R-like behaviour is a laboratory activity (Modules 07/12); the taxonomy's T-Eq row exists precisely so professional research has a lawful category.
4. **Record the unknowns:** incomplete evidence → "unresolved candidate", not a default label.

## 13. Defensive Security Analysis

- **Operator:** maintain plan/register currency (L/R discriminant), record completeness (anchoring evidence), conduct baselines and infra IR (C-LegitComp), and public-claim hygiene per Lesson 05 of Module 03.
- **Regulator:** spectrum/authority evidence (R vs. T-Eq), incident correlation frameworks.
- **Researcher:** cite categories exactly; never launder one category's result into another's severity; respect authorisation boundaries.
- **Subscriber-facing guidance:** reports about devices/networks use category-correct language (Module 03 Lesson 01 discipline).

## 14. Detection and Mitigation

- **Detection:** plan-diff (L/R), core-record correlation (anchoring), conduct analytics (C-LegitComp), authorisation verification (T-Eq). Confidence per completed branch (Module 03 Lesson 05 workflow).
- **Mitigation by category:** R → P3/path closure + regulatory/operator process; C-LegitComp → infrastructure IR; L → ordinary security programmes; T-Eq → authorisation governance. No mitigation transfers across categories.

## 15. Research Exercise

1. Classify five synthetic observations through Figure 1, recording evidence per branch: (a) cell absent from plan, no core records, persistent; (b) cell in plan with authorised temporary register entry and core records; (c) planned cell with anomalous signalling; (d) shielded-lab emission with test subscription; (e) NR indicator with EPS-anchored registration.
2. Write the pairwise discriminant table (L/R, L/C, R/C, R/Relay, R/T-Eq, A/all) with evidence source per pair.
3. Terminology repair: restate "fake tower", "stingray-type device", "IMSI catcher" for each: category, adversary, evidence needed.
4. Explain why T-Eq is a necessary category for a lawful research course, and what authorisation artefacts separate it from R.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Plan-absent, record-absent, persistent (fictional)

A cell claiming a real identity appears outside planned geography for hours; no associations/contexts in verified logs. Classification: R candidate (branch 2–3 negative), pending confounder exclusion. **Lesson:** the label follows branches, not adjectives.

### Scenario B — Plan-present, records-present, odd signalling (fictional)

Planned site shows unusual signalling volumes. Classification fork: C-LegitComp hypothesis if conduct anomalies persist after fault exclusion; owner infra IR. **Lesson:** anchoring alone does not clear conduct.

### Scenario C — Temporary authorised cell (fictional)

Register entry explains the "mystery" cell; records exist. Classification: L (temporary). **Lesson:** plan/register currency is a classification control.

### Scenario D — Laboratory study correctly scoped (fictional)

A shielded-lab false-cell experiment with test subscription studies R-mechanisms inside an authorised regime. Classification for the activity: T-Eq environment; findings about R mechanisms. **Lesson:** categories describe authority/target, not just physics.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Anchoring question | Do core-issued records exist for the claimed identity? |
| Authority question | Is the transmitter operated under acknowledged licence/plan? |
| C-LegitComp | Compromised legitimate base station (real identity, malicious conduct) |
| Category ceiling | Identity/content capability bound per category |
| L / R / Relay / T-Eq | Legitimate / rogue-false / relay-concept / authorised test equipment |
| Records-exist fork | B vs. C discrimination step |

## 18. Technical Interview Questions

1. Define the five categories by the four questions (authority, anchoring, conduct, credentials).
2. Why is "not in the plan" insufficient for R? List three benign explanations and their artefacts.
3. Which pairwise distinctions require behaviour analytics rather than records?
4. How does T-Eq differ from R in authority and target, and why does the distinction matter for research ethics?
5. Map categories to adversary classes and owners.
6. A device shows NR capability while registration is EPS-anchored: which generation's category rules apply to identity handling?
7. What does "unresolved candidate" mean, and why is it preferable to a default label?

## 19. Knowledge Assessment

**Short answers:**

1. Name the discriminating property between L and R.
2. Which category authenticates legitimately yet may be malicious?
3. Which lane owns passive observation?
4. What evidence source decides T-Eq status?

**Applied:**

5. Classify Exercise 1 (a)–(e) fully (category, evidence per branch, confidence).
6. Rewrite a media claim "a fake 5G tower stole users' messages" into category-exact, ceiling-respecting language.

**Answer-key outline:** (1) Anchoring/authority (plan + core records). (2) C-LegitComp. (3) Adversary A passive lane. (4) Authorisation artefacts (licence, venue, test regime). (5) (a) R candidate; (b) L; (c) C-LegitComp candidate; (d) T-Eq; (e) NSA/EPS identity regime + NR radio classification nuance. (6) Category, generation/anchor, achievement decomposition, evidence grade; no content claim beyond ceiling.

## 20. Summary

Base-station concepts classify by four relational questions into five categories (L, R, Relay, C-LegitComp, T-Eq), each with its own adversary mapping, ceiling, owner, and evidence sources. Radio appearance is shared across categories; off-air evidence separates them. The taxonomy is the prerequisite for every later Module 05 claim: downgrade evidence, broadcast-manipulation concepts, and LTE-vs-5G comparisons all presuppose that the subject is classified before it is graded.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.102, *3G security; Security architecture* (GSM/UMTS base-station authentication context) — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
2. 3GPP TS 33.401, *SAE Security architecture* (EPS anchoring/context semantics) — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (SA anchoring/SUCI) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 36.304, *UE procedures in idle mode* (selection premise) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
5. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* (selection premise) — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
6. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* (anchoring/record relationships) — https://www.3gpp.org/ftp/Specs/html-info/23501.htm

**Research context**

7. Documented rogue/compromised-cell incident classes and laboratory false-cell research are reviewed with full, verified citations in Modules 10, 11, and 15. No incident is asserted specifically in this lesson.

---
