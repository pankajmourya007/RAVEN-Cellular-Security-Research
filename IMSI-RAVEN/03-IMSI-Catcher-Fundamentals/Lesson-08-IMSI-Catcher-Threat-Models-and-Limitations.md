# Lesson 08: IMSI Catcher Threat Models and Limitations

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. State the consolidated course threat models (Adversaries A/B/C/D/E/class-c, F/G device-side) with assets, capabilities, boundaries, and non-capabilities for each.
2. Instantiate the standard threat-model statement (asset → adversary → objectives → conditions → ceilings → assumptions → evidence grade) for any synthetic estate/regime.
3. Enumerate explicit limitations: architectural ceilings, path-set dependencies, evidence limits (laboratory vs. field), detection limits, and analyst-side failure modes.
4. Distinguish residual risks that remain after correct specification deployment (paths, provisioning, lifecycle, governance) from specification weaknesses proper.
5. Apply Module 03 as a whole: definition, history, architecture, phases, attribution, objectives, trusts → graded assessment-ready model.

## 2. Introduction

Module 03 built the subject piece by piece: definition (L01), history (L02), architecture (L03), interaction (L04), attribution comparison (L05), operating concepts (L06), and trust ledger (L07). This closing lesson consolidates those pieces into final threat-model statements — the form in which the rest of the course (rogue-base-station security deep-dives in Module 05, attack-surface research in Module 08, detection in Module 10, case studies in Module 15) will cite them.

Equal weight goes to limitations. A threat model without explicit non-capabilities is marketing; this course's models state ceilings as prominently as capabilities.

## 3. Technical Background

### 3.1 Consolidated adversary catalogue

| ID | Adversary | Venue/boundaries | Core capabilities (ceiling) | Non-capabilities (explicit) |
| --- | --- | --- | --- | --- |
| A | Passive radio observer | TB-1 listening only | Harvests cleartext/linkable presentations; presence/metadata inference | No transmission; no induced presentation; no record access |
| B | False-cell operator (standalone/relay ceiling) | TB-1 active presentation | (i) camping premise; conditional (ii); legacy (iii) in GSM columns; O-5 denial effects | No (iv) mutual regimes; no SUPI recovery on correct SA; no core/data access |
| C | Legitimate-infrastructure compromiser | TB-2/TB-3 nodes, transport, O&M | Anchored manipulation; session-key exposure for attached UEs; trusted-relay abuse | No long-term subscriber credentials (module/home custody holds) |
| D | Signalling/data intruder | TB-4/TB-5 interfaces & interconnection | Identifier/location query & manipulation classes per reachability | No radio-edge elicitation by itself; no AKA forgery |
| E | Subscriber-data insider/platform | TB-4 stores & virtualisation platform | Bulk binding disclosure/linkage (retrospective) | No new radio compromise; bounded by governance/audit |
| class-c | Visited-network insider (legitimate serving) | TB-5 serving scope | Serving metadata; visited-scope temporaries | No SUPI (SA design); no home credentials |
| F | ME/device compromiser | UE platform (device-side) | Presentation/selection manipulation toward user; denial | No AKA forgery without module; no network-side powers |
| G | Provisioning/supply-chain adversary | Personalisation/provisioning chain | Planted wrong keys/policies at issuance scale | No runtime network powers; bounded by QA/attestation |

*Table 1 — Course adversary catalogue (synthesis of Modules 01–03). "IMSI catcher" denotes Adversary B (with A as paired passive lane) and nothing else.*

### 3.2 Standard threat-model statement (template)

For any estate/population, instantiate:

1. **Assets:** permanent identity, episode unlinkability, presence confidentiality, (legacy) session confidentiality — per plane (subscription/equipment).
2. **Adversaries in scope:** catalogue IDs with variant ceilings (standalone/relay for B).
3. **Objectives:** O-1…O-6 mapping with phases/trusts required (Lessons 04/06/07 joins).
4. **Conditions:** E-1…E-4 status per population from path/provisioning/configuration audits.
5. **Ceilings applied:** AKA wall, SUCI wall, yield locality, attribution exposure.
6. **Defender assumptions:** plan currency, logging completeness, lifecycle discipline, wall-enforcement configuration, custody governance — each with artefact or "unverified".
7. **Impact + evidence grade:** per objective/population (standardised / implementation-dependent / demonstrated-lab / documented-incident), with retest criteria.

Statements missing elements return ungraded (Module 03 Lesson 06 gate).

### 3.3 Limitation taxonomy (used in §9)

- **Architectural ceilings:** AKA/SUCI walls; anchoring absence; yield locality.
- **Path dependencies:** regime reachability (admission, anchoring, steering, continuity mechanisms).
- **Realisation variance:** provisioning, lifecycle, device-class, transport-profile implementation grades.
- **Evidence limits:** laboratory→field extrapolation rules; logging-completeness burdens; prevalence unknowns.
- **Detection limits:** passive-lane invisibility; single-indicator ceilings; confounder residua.
- **Analytical limits:** conflation lanes (ID-6), NSA/SA misclassification, era-stripped citations.

## 4. Architecture and Internal Working

### 4.1 Reference instantiations (per path set)

**Model M-GSM (legacy column estate / fallback population).** Assets: IMSI + legacy session confidentiality. Adversaries: A (full cleartext harvest), B (O-1/O-2/O-3/O-4 available by specification; O-6 n/a within column). Conditions: E-1 campable, E-2 admitted, E-3 routine at bootstrap, E-4 configuration-dependent. Ceilings: none at P4 (one-way); yield locality only. Defender assumptions: essentially none available at UE layer — path closure/sunset is the model exit. Evidence: standardised + demonstrated.

**Model M-LTE (EPS-anchored population, incl. NSA).** Assets: IMSI (bootstrap episodes), episode unlinkability. A: harvests bootstrap/paging/lifecycle emissions. B: O-1 conditional (E-3 frequency × serving policy), O-2/O-3/O-5 available; (iv) walled. Conditions audited: request restraint, context validity, steering/admission. Evidence: standardised conditions + lab demonstration; field grade per audit.

**Model M-SA (correctly provisioned 5G SA population, closed paths).** Assets: SUPI (home-only), unlinkability residuals. B: O-1 blocked (SUCI ceiling), O-2/O-3 graded by lifecycle, O-5 possible. A: metadata/linkage residuals only. Conditions: provisioning artefacts, closed fallback set. Evidence: standardised capability; residuals implementation-dependent.

**Model M-COMP (mixed estate — the realistic default).** Per-population union of M-GSM/M-LTE/M-SA rows with weakest-column rule for shared populations (Module 01). Objectives available to B are the union over reachable columns; reporting remains per-population. Most professional assessments instantiate M-COMP.

**Infrastructure models (paired, not merged):** M-INFRA-C (node/transport compromise), M-INFRA-D (signalling reachability), M-INFRA-E (data custody), M-VISIT (class-c serving minimisation). Each with own ceiling non-capabilities (Table 1). Joint incidents (e.g., C+B correlation) are handled by Module 11 correlation discipline, not by model blending.

### 4.2 Worked statement (fictional, abbreviated)

*Estate:* Operator Fictional-01 — SA handsets (provisioning verified, fallback closed by policy version X), NSA district, GSM legacy fleet (admitted, sunset planned). *B-model:* handsets O-1 blocked/O-2 lifecycle-graded/O-5 possible; district O-1 conditional on serving audit; fleet O-1/O-4 by admitted configuration. *Paired lanes:* A residuals per lifecycle telemetry; C/D/E under separate infra models with owners named. *Assumptions unverified:* district request-restraint aggregates pending. *Retest:* path diff + provisioning spot artefacts + paging/lifecycle distributions after remediation.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph MODELS["Threat-model catalogue"]
        direction TB
        MG["M-GSM<br/>walls absent"]
        ML["M-LTE / NSA<br/>P4 wall; P3 conditional"]
        MS["M-SA<br/>P3+P4 walls"]
        MC["M-COMP<br/>union by path set"]
        MI["M-INFRA (C/D/E/c)<br/>separate lanes"]
        MG ~~~ ML ~~~ MS ~~~ MC ~~~ MI
    end
    EST["Estate audit<br/>paths, provisioning,<br/>lifecycle, logs"]
    MC --> EST
    EST --> OUT["Per-population graded<br/>findings + owners"]
```

*Figure 1 — Model selection follows the audited path set, never the marketing generation label.*

```mermaid
flowchart TB
    STMT["Threat-model statement<br/>(§3.2 seven elements)"]
    Q1{"All elements<br/>instantiated?"}
    Q2{"Ceilings respected?<br/>(no over-claim)"}
    Q3{"Evidence grade<br/>attached per objective?"}
    ACC["Accepted for<br/>assessment use"]
    RET["Returned ungraded<br/>(missing-element list)"]
    STMT --> Q1 --> Q2 --> Q3 --> ACC
    Q1 -->|"no"| RET
    Q2 -->|"no"| RET
    Q3 -->|"no"| RET
```

*Figure 2 — Statement quality gate (extends Lesson 06 claim gate to full models).*

## 6. Cellular Technologies Involved

Synthesis reference (detail in Modules 01–02): regime columns GSM/UMTS/LTE/SA/NSA with identity forms (IMSI/TMSI, GUTI, SUPI/SUCI/5G-GUTI), AKA directionality (one-way → mutual → home-confirmed), and anchoring (EPC vs. 5GC). Model selection (§4.1) is their joint function. Interworking/translation custody and virtualisation platforms enter via M-INFRA lanes (Modules 06/14).

## 7. Protocols and Interfaces

Models reference, without reproducing, the Module 06 protocol set: TB-1 broadcast/opening procedures (B-lane venue), AKA families (walls), NAS identity branches (P3 conditions), S1AP/NGAP anchoring records (attribution), Diameter/SBI/MAP governance (D-lane), UDM/SBI custody (E-lane). Interface absence/presence patterns per adversary are fixed by Lesson 05 Table 1 and Lesson 03 negative list.

## 8. Authentication and Security Mechanisms

Mechanism-to-model binding (summary):

- **Mutual AKA + home confirmation:** installs P4 ceilings in M-LTE/M-SA/M-COMP mutual columns; absent in M-GSM by specification.
- **SUCI concealment:** installs P3 ceiling in M-SA (provisioning-conditional).
- **Temporary lifecycle + serving restraint:** frequency/quality modulators in all models (T-4).
- **Domain/peer authentication + SEPP/governance:** M-INFRA lane controls; no credit transferred to B-lane models.
- **Admission/sunset policy:** model-selection control (removes M-GSM rows; shrinks M-COMP unions).

## 9. Attack Surface Analysis

Limitations register (each entry: limit → consequence for modelling → handling):

| ID | Limitation | Consequence | Course handling |
| --- | --- | --- | --- |
| L-1 | AKA ceiling (mutual regimes) | B cannot complete (iv) or obtain authenticated content | Grade content claims as lane errors (§3.1) |
| L-2 | SUCI ceiling (correct SA) | B cannot obtain SUPI via presentation | Require provisioning/path artefacts for any SA O-1 claim |
| L-3 | Yield locality | Per-episode harvest only; scale needs persistence | Persistence ⇒ detection exposure (Lesson 05/10) |
| L-4 | Path dependence | Estate label never grades exposure | M-COMP per-population instantiation mandatory |
| L-5 | Lab→field gap | Lab (ii) ≠ field prevalence | Conditions + deployment audits required (Module 12) |
| L-6 | Logging/plan incompleteness | Absence evidence weakened | Completeness arguments attached (Lesson 05) |
| L-7 | Passive invisibility | A-lane harvest leaves no adversary transmission | Prevention-weighted (SUCI/lifecycle), detection disclaimed |
| L-8 | Device variance (T-7) | UE behaviour claims are class-scoped | Per-class evidence; no universal handset claims |
| L-9 | Custody concentration (home/serving stores) | B-lane closure coexists with D/E bulk risk | Paired infra models; retention governance |
| L-10 | Analytical conflation (ID-6) | Over/under-claiming distorts investment | Claim gates (Lessons 05–08 figures) in review |

Residual-risk statement form: after correct specification deployment, B-lane residual = {weakest reachable column's P3 conditions} ∪ {ID-3 defect scope} ∪ {ID-2 linkage residuals} ∪ {O-5 availability effects}; infra-lane residuals assessed separately. Any estate sentence omitting the union braces is incomplete.

## 10. Threat Model

This lesson *is* the consolidated threat model (§3–§4); this section fixes its audit semantics:

- **Completeness:** §3.2's seven elements instantiated per population; Figure 2 gate passed.
- **Assumption ownership:** every defender assumption names an owner and an artefact (path inventory, provisioning QA summary, lifecycle telemetry aggregates, log-completeness statement, custody inventory).
- **Review triggers:** anchoring/path changes, provisioning-batch changes, serving-policy changes, sunset milestones, logging/plan-system changes — each reopens affected model rows (Module 12 retest discipline).
- **Non-goals (explicit):** the model does not assess lawful-interception governance merits, spectrum-enforcement process, or device-platform exploitability beyond T-7 variance scoping. Boundaries are stated so adjacent professions' models can join without overlap confusion (Module 11).

## 11. Documented Vulnerabilities and Research

- **Specification tier:** GSM weaknesses; UMTS/LTE mutual-AKA properties with LTE P3 conditions; 5G SUCI/home-confirmation. Grade: standardised (TS 33.102/33.401/33.501 families).
- **Laboratory tier:** GSM (i)/(ii)/(iii) compositions; LTE (ii)-under-conditions with (iv) blocked; passive-collection measurements. Grade: experimentally demonstrated in stated setups.
- **Field/incident tier:** rogue-cell and compromised-cell incident classes via regulator/operator/court records; detection-method field evaluations. Grade: documented class; per-case grading in Module 15.
- **Negative tier:** no consensus unanchored-(iv) (mutual) or unanchored-SA-(ii) demonstrations; single-indicator detection refuted repeatedly. Grade: bounding absences, reported as such.
- **Implementation tier:** provisioning/scheme, lifecycle, transport-profile, device-class findings — each deployment-scoped. Grade: implementation-dependent until artefacts attach.

## 12. Offensive Security Research Perspective

Consolidated research stance for the module (no procedures anywhere):

1. **Model first, claim second:** every capability sentence instantiates §3.2 or is returned.
2. **Ceilings are results:** walls and negative findings are publishable, investment-directing knowledge (Module 15 standard).
3. **Conditions are data:** bootstrap/path/provisioning conditions extracted from reports become defender audit items.
4. **Lanes stay separate:** B-lane elegance never borrows C/D/E evidence; correlations are final, evidenced steps (Module 11).
5. **Isolation ethics:** practical validation only in authorised shielded laboratory frameworks (Modules 07/12); this course's exercises remain synthetic/specification-based.

## 13. Defensive Security Analysis

Control catalogue by model row (synthesis; owners in parentheses):

- **Presentation closure:** SUCI provisioning assurance (O-1/SA), serving request restraint + context validity (O-1/LTE), admission/sunset (O-1/GSM, O-6) — *serving-core + planning owners*.
- **Wall assurance:** AKA-enforcement and interworking configuration review (all mutual models) — *core configuration owners*.
- **Lifecycle discipline:** reallocation/paging/mapping-retention programme with telemetry (O-2/O-3, T-4) — *serving-node owners*.
- **Custody governance:** binding minimisation, expiry engineering, access audit (D/E/class-c lanes) — *data-governance owners*.
- **Attribution readiness:** plan currency, logging completeness, playbooks (Lesson 05 A-1…A-5) — *security-operations owners*.
- **Device-scope honesty:** T-7 class scoping in every UE-behaviour claim (detection/assessment owners).

## 14. Detection and Mitigation

- **Detection limits restated as design inputs:** passive lane prevention-weighted (L-7); active-lane confidence accrues only through Lesson 05 correlation (L-6); persistence is the B-lane's tax (L-3) that corroborated detection collects.
- **Mitigation sequencing:** close P3-yield paths → assure walls/provisioning → discipline lifecycle/custody → operate corroborated detection. Reordering is a finding in itself during assessments (Module 12).
- **Residual-risk communication:** §9 union-brace statement per population; no estate-wide adjectives; retest triggers listed (§10).

## 15. Research Exercise

Using Modules 01–03 tables (synthetic estate only):

1. Instantiate §3.2 fully for fictional Operator Fictional-01 (SA/NSA/GSM-fleet paths): catalogue rows in scope, objectives per population, E-conditions with artefacts, ceilings, assumptions with owners, grades, retest triggers.
2. Limitation audit: take three draft claims (estate immunity; LTE content decryption by standalone cell; SA camping = SUPI harvest) and rewrite each citing L-IDs refuted/opened.
3. Draft the paired infra-model headers (C/D/E/class-c) for the same fictional estate, stating non-capabilities and governance artefacts — explicitly unmerged from the B-model.
4. Write the residual-risk paragraph (union-brace form, §9) for the fictional estate, per population, without estate-wide adjectives.

## 16. Example Scenarios

Fictional **Operator Fictional-01** (SA handsets, NSA district, GSM legacy fleet); fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Full statement accepted (fictional)

The §4.2 worked statement passes Figure 2: catalogue rows scoped, objectives per population, conditions artefacts attached (one district audit honestly marked pending → grade withheld for that row only), ceilings cited, owners/retest named. Filed as the module-exit assessment artefact. **Lesson:** partial grading with explicit pendings is professional; blanket verdicts are not.

### Scenario B — Over-ceiling estate claim returned (fictional)

Vendor deck: "Standalone unit harvests SUPIs and decrypts SA sessions." Gate: L-1/L-2 violations (no anchored content path; SUCI wall) + missing path/provisioning elements → returned ungraded with L-ID list. **Lesson:** limitations do the rejecting; no method debate required.

### Scenario C — Paired-lane incident (fictional)

Radio anomaly window (B-lane observation) coincides with unusual TB-5 query volumes (D-lane telemetry). Filed as two models with a single correlation question (core-record join) owned by Module 11 process; neither model borrows the other's evidence meanwhile. **Lesson:** consolidation without blending.

### Scenario D — Sunset changes the model (fictional)

Legacy fleet migrates; GSM column exits path set. M-COMP union shrinks; report reissues with new residual braces and retest evidence (admission diff, steering diff). NSA district remains the open O-1 row. **Lesson:** models are living documents keyed to path audits.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Adversary catalogue | Table 1 (A/B/C/D/E/class-c/F/G with ceilings + non-capabilities) |
| L-1…L-10 | Limitations register (§9) |
| M-COMP / M-GSM / M-LTE / M-SA | Per-path-set model instantiations (§4.1) |
| M-INFRA | Paired infrastructure-lane models (C/D/E/class-c) |
| Residual union-brace | §9 residual-risk statement form per population |
| Statement gate (Figure 2) | Seven-element completeness + ceiling + grade checks |

## 18. Technical Interview Questions

1. Reproduce Table 1's B-row capabilities and non-capabilities from memory. Which non-capability most often falsifies popular claims?
2. Instantiate §3.2 for an NSA-only district in seven lines.
3. Map L-1…L-10 to the model element each constrains (ceiling/condition/evidence/analysis).
4. Why must infra models remain paired-but-unmerged? Give the correlation discipline that joins them safely.
5. Write the residual union-brace sentence for a mixed estate (SA closed, NSA conditional, GSM admitted).
6. A claim passes objectives/conditions but ignores logging completeness. Which L-ID returns it, and what artefact cures it?
7. Which defender assumptions in §10 are most often missing in vendor material? Name the artefacts.

## 19. Knowledge Assessment

**Short answers:**

1. Which adversary IDs belong to TB-1 radio-edge venue?
2. Name the two walls bounding B-lane models.
3. Which model instantiation is the realistic default for mixed estates?
4. What does L-7 (passive invisibility) imply for detection investment?

**Applied:**

5. Complete Exercise 1's seven-element statement for the fictional estate (condensed but complete).
6. Rewrite Exercise 2's three claims citing L-IDs, ending each with the correct gradeable remainder.

**Answer-key outline:** (1) A (listening) and B (false cell); F device-side adjacent. (2) Mutual-AKA P4 wall; SUCI P3-SA wall. (3) M-COMP. (4) Prevention-weighted; detection disclaimed for passive harvest. (5) Catalogue-scoped, per-population objectives/conditions/ceilings/assumptions/grades/retest per §4.2 pattern. (6) Estate immunity→L-4/L-2 return (per-path grading); LTE decryption→L-1 lane error (identifiers/metadata ceiling); SA camping harvest→L-2 category error (SUCI presentation; provisioning evidence required).

## 20. Summary

Module 03 closes with consolidated, ceiling-bounded threat models: passive and false-cell radio adversaries graded by regime/path/conditions; infrastructure/data/insider lanes paired but never blended; device/provisioning adversaries scoped honestly. Limitations L-1…L-10 convert ceilings, path dependencies, evidence gaps, and analytical failure modes into review gates. The residual-risk union-brace — weakest reachable column, SUCI-realisation scope, linkage residuals, denial effects, plus separately-governed infra lanes — is the course's canonical closing statement form. Module 04 now opens the authentication machinery (GSM, UMTS, EPS, 5G AKA) whose walls this module presupposed, generation by generation.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.102, *3G security; Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
2. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
5. 3GPP TS 23.003, *Numbering, addressing and identification* — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
6. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

7. Model-calibrating primary record (GSM/LTE laboratory and field studies, paging/linkage measurements, downgrade/SUCI-deployment analyses, documented rogue/compromised-cell incident classes) is reviewed with full, verified citations in Modules 05, 08, 09, 10, 14, and 15. No prevalence claim beyond studied deployments is asserted here.

---
