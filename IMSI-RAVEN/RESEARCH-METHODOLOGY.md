# Research Methodology - IMSI-RAVEN

> **Purpose:** How this course forms, grades, and reports claims. Every lesson's "Documented Vulnerabilities and Research" section is an application of this document.

## 1. Principles

1. **Normal operation first:** mechanisms are explained as designed before weaknesses are discussed.
2. **Per-claim discipline:** one claim per statement, with register ID, grade, scope, and condition.
3. **Statement-level evidence:** grades attach to statements, never to documents, products, or generations.
4. **Asymmetry:** analysis can *lower* a grade (ceiling arguments, negative results); only evidence can *raise* one.
5. **Synthetic and authorised data only:** examples are fictional; practical work is receive-only, offline, or authorised isolated laboratory (SAFETY-AND-ETHICS.md).

## 2. The Five-Grade Evidence Scale (normative)

| Grade | Meaning | Minimum support |
| --- | --- | --- |
| S - Standardised | Property stated in current 3GPP/ETSI/O-RAN specification | TS/TR number + release + clause-level check |
| I - Implementation-dependent | Outcome varies by deployment/device/configuration | Named artefact + scope (population, interface, regime) |
| X - Experimentally demonstrated | Published, reproducible under stated conditions | Source + quoted conditions + method class |
| D - Documented incident class | Public record attests the class | Advisories, regulator/operator/court records; per-case detail graded individually |
| H - Hypothetical/theoretical | Plausible from mechanism analysis, unverified | Explicit label; never reported as confirmed |

A statement may need several grades for its parts - split it before grading.

## 3. Specification Reading Method

- **Scope first:** what the document covers and does not cover (Stage 2 vs. Stage 3 vs. security architecture).
- **Normative vs. informative:** shall/must text supports S; examples do not.
- **Conditions are data:** the guards under which a procedure runs define exposure (bootstrap state, protection state, regime).
- **Cross-reference chains:** architecture (23.xxx) ↔ procedures (24.xxx/38.xxx) ↔ security (33.xxx) are read together for one claim.
- **Release matching:** cite the release applicable to the deployment under review; flag mismatches (EV-5).

## 4. Register System (traceability)

The course maintains named registers so every finding is traceable:

- **TB-1…TB-5:** trust boundaries (air, RAN-internal, RAN-core, core/home, inter-operator).
- **ID-n:** identity surfaces (Module 02).
- **T-n / P0-P5 / R1-R3:** technique records and phase model (Module 03/08).
- **PSR-n, LS-n, SS-n:** privacy surfaces (Module 09).
- **DS-n, indicator families:** detection surfaces (Module 10).
- **FA-n, RA-n:** forensic evidence surfaces (Module 11).
- **SB-n, SM-n:** rogue-base-station and security-mode surfaces.
- **CL-n, OR-n:** cloud-native and O-RAN surfaces.
- **FW-n, EV-n, HW-n, SW-n, SIM-n, OT-n:** forward-looking, evaluation, and tooling surfaces.

## 5. Adversary Catalogue and Lanes

A - passive observer (radio listening only); B - false-cell operator (radio presentation, no core credentials); C - legitimate-infrastructure compromiser; D - signalling/data intruder; E - subscriber-data insider/platform; F - device-side adversary; G - provisioning/supply-chain; class-c - visited-network insider. "IMSI catcher" means B (with A as paired passive lane) and nothing else. Findings never migrate between lanes without new evidence.

## 6. Claim Gates (review checklists)

- **Completeness gate:** path set named (anchoring SA/NSA/legacy), population, conditions, evidence grade, non-conclusions.
- **Ceiling check:** against P4 mutual AKA, P3-SA SUCI, and configuration bounds.
- **Lane check:** boundary (TB) and adversary lane stated before severity.
- **Condition check:** quoted circumstances travel with every demonstration.
- **Absence argument:** source coverage, retention window, filter logic, control query.

## 7. Offline Analysis Method (synthetic data)

State provenance and known ground truth; state hypothesis; list property-level observables; include controls (negative, positive, confounder, completeness); report counts/sequences not invented rates; freeze the processing description; grade conclusions with limits and non-conclusions.

## 8. Reporting Standard

One claim per finding; register ID; grade; status (verified/assumed/unknown); owner; evidence link; closing question/retest criterion. Summaries are derived from findings with the adjective-licensing rule (every adjective traceable to a finding). Audience variants may change depth, never grade.

## 9. Return-Ungraded Format

"Ungraded - missing [element(s)]; minimum evidence to grade: [list]." Applied to claims lacking path/regime, conditions, ceiling compliance, lane, or release match.

## 10. Research Question Format

Question | relevant row/register | artefact that would answer | falsifier (result that would refute the hypothesis).

## 11. Reproducibility

Frozen method descriptions, pinned tool versions, recorded seeds, hashed raw inputs, and peer replay. Evidence without reproducibility is an impression (Module 07 Lesson 02B; Module 11 Lesson 01).

## 12. Practical Boundaries

Receive-only and offline work in authorised settings; shielded authorised laboratory work is referenced at policy level only (L-C); never public-network interaction (L-D). All practical exercises in this course are documentation- and synthetic-data-based.

## 13. Using This Document

When a lesson's claim seems surprising, apply §6 gates in order: path/population, ceiling, lane, condition, absence. Most disputes resolve at the first gate; the rest at the second.
