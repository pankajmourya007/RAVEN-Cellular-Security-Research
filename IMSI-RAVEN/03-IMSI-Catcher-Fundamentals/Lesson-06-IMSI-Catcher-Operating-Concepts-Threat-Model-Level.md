# Lesson 06: IMSI Catcher Operating Concepts (Threat-Model Level)

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Enumerate adversary objective classes against cellular identity (identification, linkage, presence/location inference, session manipulation in legacy regimes, denial) and map each to the phase/achievement it requires.
2. State prerequisites abstractly per objective (campable environment, regime/path conditions, anchoring absence tolerated by design) at the precision defenders need for control design.
3. Explain capability ceilings and hard limitations per regime, including why mutual AKA and SUCI bound the model regardless of adversary sophistication within the false-cell class.
4. Distinguish false-cell objectives from passive-collection, infrastructure-compromise, and signalling-intrusion objectives that popular reporting merges into "IMSI catcher activity".
5. Build a complete threat-model statement (asset, adversary, prerequisites, phases, ceilings, defender assumptions) for a synthetic estate.

## 2. Introduction

"Operating concepts" in professional threat modelling means objectives, prerequisites, constraints, and ceilings — the structure that lets defenders decide what to configure, audit, and detect. It does not mean procedures. This lesson provides that structure for the false-cell adversary class across generations, completing Module 03's conceptual arc (definition → history → architecture → interaction → comparison → operating model).

Readers arriving from popular coverage should note what is absent by design: how any objective is pursued. The course's position, maintained since Lesson 01, is that defensive completeness requires the objective/prerequisite/ceiling structure and nothing more.

## 3. Technical Background

### 3.1 Objective classes (false-cell adversary)

| Objective | Required achievements | Identity yield | Regime availability |
| --- | --- | --- | --- |
| O-1 Permanent identification | (i)+(ii) | IMSI-class permanent value | GSM specified; UMTS/LTE conditional; SA blocked (SUCI); NSA as LTE |
| O-2 Episode linkage | (i) + repeated/observed presentations (temporary or SUCI-form metadata) | Pseudonym-level continuity | All regimes, lifecycle-graded (ID-2) |
| O-3 Presence/location inference | (i) camping events (+ genuine-network observations) | UE presence at place/time | All regimes (camping premise); precision varies |
| O-4 Legacy session exposure/manipulation | (i)+(ii)+(iii) | Session content/metadata in weak-cipher compositions | GSM columns historically; absent integrity |
| O-5 Local denial / forced re-selection | (i) + P4 termination effects | Service disruption, battery/dwell effects | Mutual regimes (failed camps); impact-graded in Module 08 |
| O-6 Downgrade-routed identification | Composition path into legacy column, then O-1 therein | Permanent value via weaker regime | Path-set-dependent (S-2) |

*Table 1 — Objective classes. Every documented false-cell result maps to one row with conditions attached; unmapped claims ("full compromise") are grading failures.*

### 3.2 Prerequisite abstraction (defender-usable precision)

For modelling, prerequisites are stated as *conditions on the environment and configuration*, never as actions:

- **E-1 Campable environment:** target UEs can discover and evaluate the false cell's broadcasts among genuine cells (radio-environment fact; intensifies with claim plausibility and measurement conditions — neither parameterised here).
- **E-2 Regime reachability:** target population's path set admits the regime column whose P3 conditions yield the objective (admission, anchoring, steering facts; Module 01 Lesson 07).
- **E-3 Bootstrap applicability (for O-1/O-6):** target UEs can be in states where permanent presentation conditions apply (temporary-invalid/foreign or first-registration contexts, per regime) — a serving-policy-dependent frequency, audited at the core.
- **E-4 (Legacy only) Continuation conditions:** ciphering/integrity states permitting (iii) compositions (GSM columns).

No prerequisite involves core credentials, home access, or network position — the class boundary vs. Adversaries C/D/E (Lesson 03).

### 3.3 Ceilings and hard limitations

- **AKA ceiling (UMTS/LTE/SA/NSA):** (iv) unavailable to the class by cryptography + anchoring absence. Sophistication inside R1/R2 does not raise this ceiling.
- **SUCI ceiling (SA):** (ii)-permanent unavailable on correctly provisioned SA paths regardless of camping success. Residuals require defect/composition evidence (ID-3/S-2), graded separately.
- **Yield locality:** elicitation yields are per-camp/per-episode values (identifiers presented then); no persistent network residency follows. Scale requires repeated presence — detection exposure grows with persistence (Module 10).
- **Identity-only yield (mutual regimes):** identifiers/metadata, not authenticated session content. Content claims require legacy (iii) compositions or different adversary classes.
- **Attribution exposure:** radio presence is observable; persistence and claim anomalies accumulate detection surface (Lesson 05 workflow). The model assumes competent defenders with current plan data and complete-enough logging — stated as defender assumptions to be audited, not as adversary guarantees.

## 4. Architecture and Internal Working

### 4.1 Objective-to-phase mapping

| Objective | P0 | P1 (i) | P2 | P3 branch | P4 | P5 |
| --- | --- | --- | --- | --- | --- | --- |
| O-1 Permanent ID | claims | camp | opening | permanent yield | irrelevant (yield banked) | irrelevant |
| O-2 Linkage | claims | camp (repeated) | opening | temporary/SUCI metadata | irrelevant | irrelevant |
| O-3 Presence | claims | camp event | — | — | — | — |
| O-4 Legacy session | claims | camp | opening | permanent yield | one-way pass | weak continuation |
| O-5 Denial | claims | camp | opening | any | termination repeats | service absent |
| O-6 Downgrade-routed ID | steering into legacy column | camp (legacy regime) | opening | legacy permanent yield | per legacy column | per legacy column |

*Table 2 — Phase requirements per objective. Note O-1's independence from P4: the LTE-era lesson in tabular form.*

### 4.2 Variant ceilings restated

- **Standalone:** Table 1 ceilings as written.
- **Relay-concept:** session-appearance artefacts differ; P3 yield conditions and P4/SUCI walls unchanged. Objectives O-1/O-6 availability is regime/path-determined, not topology-determined (Lesson 03 §3.3). Module 08 grades any stronger claims per-source.
- **Passive (A):** O-2/O-3 partial yields without (i); O-1 only where genuine operations emit cleartext presentations (legacy columns). No P-phases engaged.

### 4.3 Defender-side operating picture (mirror model)

Defenders operate the phase model inversely: guarantee P3 non-yield (SUCI/request restraint), shrink E-2 reachability (admission/anchoring/steering audits), keep P4 walls unweakened (interworking configuration review), and instrument P0–P4 telemetry for corroborated detection (Module 10). The threat model is complete only when both sides' assumptions are listed (§10).

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph ADV["Adversary B objectives (abstract)"]
        direction TB
        O1["O-1 Permanent identification"]
        O2["O-2 Linkage / O-3 Presence"]
        O4["O-4 Legacy session (GSM)"]
        O5["O-5 Denial effects"]
        O6["O-6 Downgrade-routed ID"]
    end
    subgraph COND["Necessary conditions (auditable)"]
        direction TB
        E1["E-1 Campable environment"]
        E2["E-2 Regime reachability (path set)"]
        E3["E-3 Bootstrap applicability"]
        E4["E-4 Legacy continuation (GSM)"]
    end
    ADV --> COND
    COND --> WALL["Walls: mutual AKA (P4), SUCI (P3-SA)<br/>ceilings regardless of sophistication"]
```

*Figure 1 — Objective/condition/wall structure. Every false-cell claim must instantiate this diagram with regime and evidence before grading.*

```mermaid
flowchart TB
    CLAIM["Capability claim received"]
    OBJ{"Which objective<br/>O-1…O-6?"}
    REG{"Regime + path set<br/>named?"}
    COND2{"Conditions E-1…E-4<br/>evidenced/audited?"}
    CEIL{"Within ceiling<br/>(AKA/SUCI walls)?"}
    GRADE["Gradeable finding<br/>(lane, owner, retest)"]
    RET["Return ungraded<br/>with missing-element list"]
    CLAIM --> OBJ --> REG --> COND2 --> CEIL --> GRADE
    OBJ -->|"none/vague"| RET
    REG -->|"unnamed"| RET
    COND2 -->|"unevidenced"| RET
    CEIL -->|"over ceiling"| RET
```

*Figure 2 — Operating-concept claim gate (course standard for Modules 05/08/10/15 submissions).*

## 6. Cellular Technologies Involved

- **Regime columns:** GSM (O-1/O-4 specified compositions), UMTS (O-1 conditional), LTE (O-1 demonstrated-lab under conditions), 5G SA (O-1 walled; O-2/O-3/O-5 residuals), NSA (LTE column). Path sets compose columns per population.
- **Selection/steering stack:** idle procedures (TS 36.304/38.304), PLMN selection (TS 23.122), broadcast steering — E-1/E-2 physical instantiation points, audited as configuration.
- **Identity stack:** Module 02 ladder states determine P3 yields per objective.
- **AKA stack:** Module 04 families determine P4 walls (Grade: standardised).

## 7. Protocols and Interfaces

Operating concepts touch TB-1 procedures only (broadcast, opening NAS/RRC, AKA-attempt relay). No anchored protocol (S1AP/NGAP/Diameter/SBI) participates in the false-cell model; their absence is the model's defining constraint and the forensic discriminator (Lesson 05). Protocol-security depth for genuine-network signalling is Module 06; nothing in this lesson depends on message-level detail beyond phase placement (Lesson 04).

## 8. Authentication and Security Mechanisms

- **Walls restated as model constraints:** mutual AKA verification (in-module, home-generated material) caps O-1/O-6 at presentation yield and forbids (iv); SUCI caps SA O-1 at concealed form. Both hold independently of adversary resources *within the class* — the model's strongest, most useful property.
- **Configuration-dependent softening:** interworking options, admission policy, request restraint, and provisioning quality move objectives between "blocked as specified" and "available by configuration" — precisely the auditable defender variables (§13).
- **Legacy exception:** GSM one-way authentication removes the P4 wall; O-4 compositions are specification-enabled, retired by path closure rather than by per-device defence.

## 9. Attack Surface Analysis

Objective-indexed surface register (extends Module 02 ID register):

| Surface | Objectives enabled | Primary conditions | Primary controls |
| --- | --- | --- | --- |
| OS-1 Cleartext P3 conditions (ID-1) | O-1, O-6 (legacy columns) | E-2+E-3 | SUCI/admission/request restraint |
| OS-2 Linkage emissions (ID-2 + metadata) | O-2, O-3 | E-1 (+ genuine-op emissions for A-lane) | Temporary lifecycle; paging hygiene |
| OS-3 SUCI realisation defects (ID-3) | O-1 (SA, defect-scoped) | E-2(SA)+provisioning failure | Provisioning QA; scheme policy |
| OS-4 Legacy continuation (GSM P5) | O-4 | E-2(GSM)+E-4 | Path closure/sunset |
| OS-5 Termination/denial effects | O-5 | E-1 (+ repetition) | Detection/response; coverage resilience |
| OS-6 Path composition (S-2) | O-6 → O-1 | E-2 via steering/admission/anchoring | Path-set audits (Module 12) |

Surfaces are reported per objective with conditions; blended "IMSI catcher risk" scores are prohibited (Lesson 05 §8 composition rule).

## 10. Threat Model

Consolidated statement template (instantiate per estate; Module 08 Lesson 05 formalises evidence grading):

- **Assets:** permanent subscription identity; episode unlinkability; presence confidentiality; (legacy) session confidentiality.
- **Adversary:** B-class false-cell operator (standalone or relay-concept ceiling), optionally composed with path-set weaknesses; A-class passive observer as paired lane. No C/D/E capabilities inside this model.
- **Prerequisites:** E-1…E-4 as applicable per objective (Table 1), each tied to an auditable artefact (plan/path audits, serving-policy telemetry, provisioning records).
- **Ceilings:** P4 AKA wall (mutual regimes); P3 SUCI wall (correct SA); yield locality; attribution exposure under persistence.
- **Defender assumptions:** path set enumerated per population; SUCI provisioning verified; request/paging/lifecycle policies enforced and metered; AKA enforcement unweakened; logging/plan currency sufficient for Lesson 05 correlation.
- **Impact grading:** per objective attained (O-1 permanent disclosure > O-2 linkage > O-3 presence; O-4 legacy-session criticality where applicable; O-5 availability-scoped), per population/path, with evidence class attached.

## 11. Documented Vulnerabilities and Research

- **O-1 (GSM):** standardised + demonstrated extensively. **O-1 (LTE):** demonstrated (lab) under initial-attach conditions; field prevalence deployment-dependent. **O-1 (SA):** blocked as specified; defect/composition residuals graded per evidence.
- **O-2/O-3:** passive/active linkage and presence research (paging, temporary lifecycle, metadata) across GSM/LTE; 5G residuals under study. Grade: demonstrated per studied deployment.
- **O-4:** GSM cryptanalysis/session-exposure literature (historical compositions). Grade: standardised weaknesses + demonstrated attacks in research settings.
- **O-5:** denial effects of failed camps documented qualitatively in detection/incident literature; quantified per-event evidence is incident-specific. Grade: documented class, per-case grading.
- **O-6:** downgrade-composition studies (selection steering × legacy columns). Grade: mechanisms standardised; exploitability per audited path set (Module 05).
- **Ceiling confirmations:** no peer-reviewed consensus of unanchored (iv) in mutual regimes or unanchored (ii)-permanent vs correct SA — reported as negative results bounding the model.

## 12. Offensive Security Research Perspective

The defensible research posture, stated plainly: this course models the adversary to build defences; it does not rehearse the adversary. Research tasks are therefore:

1. **Objective instantiation:** given a documented result, complete Figure 2 (objective, regime/path, conditions, ceiling check) and file the graded remainder.
2. **Condition auditing:** convert E-1…E-4 into configuration questions with artefacts (path inventories, provisioning QA summaries, serving-policy aggregates) for authorised assessment (Module 12).
3. **Ceiling policing:** reject over-ceiling claims in review (ID-6 duty), including vendor and media statements.
4. **Negative-result publication:** blocked-objective confirmations (SA walks, LTE P4 terminations) are findings that bound risk; report them with the same rigour as positive elicitation results (Module 15 standard).

Practical validation, where the profession performs it, occurs only in authorised isolated environments under legal/ethical frameworks (Modules 07/12). No part of this lesson substitutes for, or describes, such work.

## 13. Defensive Security Analysis

Controls by condition/objective targeted:

- **Break E-2 (reachability):** SA anchoring completion for claimed populations; admission scoping/sunset for legacy columns; steering minimisation. Highest leverage against O-1/O-4/O-6.
- **Break E-3 (bootstrap applicability):** serving request restraint; context-transfer reliability; temporary-identity lifecycle discipline (reduces both yield frequency and O-2 linkage).
- **Hold walls:** provisioning/scheme assurance for SUCI (OS-3); AKA-enforcement configuration review across interworking options.
- **Bound O-2/O-3 residuals:** paging hygiene, reallocation policy, metadata minimisation in records (Module 09 privacy engineering).
- **Detect persistence:** Lesson 05 workflow tuned per objective (plan diffs, P3-rate telemetry, P4-cluster analytics, path telemetry) with confounder accounting.
- **Govern R3-equivalents:** operator-side elicited-data analogues (logs/mappings) under retention/access discipline so defender custody does not recreate adversary yield (ID-5).

## 14. Detection and Mitigation

- **Detection mapping:** O-1/O-6 → P3-rate + P0-plan + path telemetry correlation; O-2/O-3 → lifecycle/paging audits (passive yields often undetectable in-event; prevention-weighted); O-4 → legacy-path telemetry (sunset progress); O-5 → P4-cluster + coverage-fault discrimination (Lesson 05 workflow).
- **Mitigation order:** E-2/E-3 breaks (configuration) → wall assurance (provisioning/AKA) → lifecycle hygiene → corroborated detection/response. Objective-level reporting prevents both under-reaction (single blended score) and theatre (detection without closure).
- **Retest:** per-objective regression audits after configuration change (Module 12): path-set diff, provisioning spot-verification artefacts, request/paging aggregates, detection-playbook exercise records.

## 15. Research Exercise

Using Table 1/Figure 2 and Modules 01–03 materials:

1. Instantiate the §10 threat-model template for fictional Operator Fictional-01 (SA handsets, NSA district, GSM legacy fleet): per population, list objectives available/blocked, conditions E-1…E-4 status, ceilings applied, audit artefacts requested.
2. Gate three claims through Figure 2: (a) "false cell decrypted LTE calls"; (b) "SA camping proves SUPI harvest"; (c) "downgrade composition exposes IMSI in estate with GSM fallback admitted". Return each with missing-element list or graded finding.
3. Draft E-2/E-3 audit questions (artefact-level) for serving-core and RAN-planning owners covering admission, steering, anchoring, request restraint, context transfer.
4. Explain why sophistication inside R1/R2 cannot raise the P4 ceiling, referencing anchoring/home-material absence (Lesson 03) in three sentences.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Objective instantiation (fictional estate)

SA handset population: O-1 blocked (SUCI wall, provisioning artefacts on file); O-2/O-3 residual via lifecycle audit; O-5 possible as availability effect. NSA district: O-1 conditional (LTE column, request-policy audit open). Legacy fleet: O-1/O-4 available by admitted GSM configuration — risk-accepted per fleet with sunset plan. **Lesson:** one estate, three objective matrices; filed separately.

### Scenario B — Over-ceiling claim gated (fictional review)

"Device impersonated 5G core and harvested SUPIs at scale (standalone unit)." Figure 2: objective O-1 claimed on SA path; ceiling check fails (SUCI + AKA walls; no home material possible in class). Returned ungraded with missing elements: anchoring provenance, provisioning evidence, path set, core-record correlation. **Lesson:** ceilings reject claims before methods are ever discussed.

### Scenario C — Composition finding (fictional)

Audit finds SA population retains GSM fallback steering (fictional). O-6 instantiated: E-2 satisfied for fringe geographies; E-3 frequency from serving telemetry (fictional aggregates); remediation scoped to steering/admission with coverage trade-off. **Lesson:** the finding is a configuration conjunction; the fix list writes itself per conjunct.

### Scenario D — Passive objective honestly bounded (fictional)

SA population, disciplined lifecycle: O-3 presence inference at area granularity remains possible for radio observers (camping is observable premise); O-2 weakened by reallocation evidence. Report credits neither "anonymous" nor "tracked fully". **Lesson:** residual objectives persist inside closed O-1 estates — privacy engineering continues (Module 09).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Ceiling | Architectural maximum yield for the adversary class (AKA/SUCI walls) |
| Claim gate (Figure 2) | Objective→regime→conditions→ceiling grading flow |
| Conditions E-1…E-4 | Campable environment, regime reachability, bootstrap applicability, legacy continuation |
| Objective classes O-1…O-6 | Identification, linkage, presence, legacy session, denial, downgrade-routed ID (Table 1) |
| OS-1…OS-6 | Objective-indexed surface register (§9) |
| Yield locality | Per-episode elicitation bound; scale requires repeated presence |

## 18. Technical Interview Questions

1. List O-1…O-6 with required achievements. Which objective needs (iv)? (None — explain why that matters.)
2. State E-1…E-4 abstractly and name the audit artefact evidencing each.
3. Why can't R1/R2 sophistication raise the P4 ceiling? Answer via absent roles.
4. Gate this claim through Figure 2: "Standalone false cell read LTE signalling content." Missing elements?
5. SA estate, O-1 blocked: which objectives remain, and which controls address each?
6. Downgrade composition: name the three defender-breakable conjuncts and their owners.
7. Why does persistence change the detection calculus even when per-episode yield is unchanged?

## 19. Knowledge Assessment

**Short answers:**

1. Which objective class requires legacy-(iii) compositions?
2. Name the two architectural walls bounding the model.
3. Which condition (E-1…E-4) does admission policy break?
4. In mutual regimes, what is the maximum content yield of the false-cell class?

**Applied:**

5. Complete Exercise 1's per-population objective matrix (available/blocked + conditions + artefacts).
6. Gate Exercise 2 claims (a)–(c) through Figure 2 with dispositions.

**Answer-key outline:** (1) O-4. (2) Mutual-AKA (P4) wall; SUCI presentation (P3-SA) wall. (3) E-2 (and E-4 via column closure). (4) Identifiers/metadata only (no authenticated session content). (5) SA-handsets: O-1 blocked (SUCI+provisioning), O-2/O-3 lifecycle-graded, O-5 possible; NSA: O-1 conditional (LTE P3 audit); GSM fleet: O-1/O-4 by admitted configuration. (6) (a) Over-ceiling/return ungraded (no anchored content path in class); (b) Category error returned (camping≠disclosure on SA); (c) Gradeable O-6 finding scoped to admitted-fallback population with conjunct audit list.

## 20. Summary

Operating concepts, defensibly stated, are objectives (O-1…O-6), abstract conditions (E-1…E-4), and architectural ceilings (mutual AKA; SUCI) — never procedures. Permanent identification concentrates in legacy presentation conditions and their downgrade compositions; linkage/presence residuals persist across eras under lifecycle governance; legacy session exposure belongs to GSM columns alone; denial is an availability side-effect graded per incident. Defenders break conditions (path reachability, bootstrap applicability), hold walls (provisioning, AKA enforcement), and detect persistence corroboratively. Lesson 07 now examines the underlying trust relationships these concepts exploit, and Lesson 08 consolidates threat models and limitations to close Module 03.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* (selection/path conditions) — https://www.3gpp.org/ftp/Specs/html-info/23122.htm
2. 3GPP TS 36.304, *UE procedures in idle mode* — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
3. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
4. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
5. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
6. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm

**Research context**

7. Objective-level primary literature (GSM/LTE elicitation demonstrations, linkage/paging measurements, downgrade-composition and SUCI-deployment studies, denial-effect incident records) is reviewed with full, verified citations in Modules 05, 08, 09, and 15. No prevalence claim beyond studied deployments is asserted here.

---
