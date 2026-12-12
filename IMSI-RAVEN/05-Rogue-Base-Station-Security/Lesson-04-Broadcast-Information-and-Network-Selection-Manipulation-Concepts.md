# Lesson 04: Broadcast Information and Network-Selection Manipulation Concepts

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Enumerate the selection inputs a UE consumes pre-authentication (PLMN lists, broadcast priorities/offsets, barred/reserved indicators, mobility-area context, RAT/frequency steering) at architectural level.
2. Explain the trust asymmetry: broadcast information is authoritative for *operation* yet unauthenticated for *adversary resistance* (Module 01 Lesson 06 premise restated for threat modelling).
3. Model selection manipulation abstractly as influence over inputs the UE is specified to obey, and state why the defender's question is about *consequences* (which column the UE lands in) rather than about the selection decision itself.
4. Distinguish three manipulation consequence classes: no movement, movement within the same regime, movement into a weaker regime (the identity-relevant one).
5. Identify the defensive levers that operate on the consequence (admission, steering alignment, concealment, lifecycle) versus those that cannot (authenticating broadcast pre-AKA).
6. Grade claims that broadcast information was "manipulated" for evidence quality (plan diff? receiver-side observation? consequence record?).

## 2. Introduction

Every cellular UE is, by specification, a rule-follower: given broadcast inputs and measurements, it selects. That design is what makes cellular networks work economically, and it is what makes selection a threat-modelling subject: an adversary's leverage is not to "hack the phone" but to occupy the role of a cell whose broadcast the phone is built to consider. This lesson explains the structure of that leverage formally and stops at exactly the point where parameter-level detail would begin.

The material builds on Module 01 Lesson 06 (cell selection as specified), Module 03 Lesson 04 (phases P0–P5), and Lesson 03 of this module (downgrade conjuncts K1–K3).

## 3. Technical Background

### 3.1 Selection inputs (architectural list)

- **PLMN-related:** HPLMN/ePLMN lists, forbidden PLMN lists with expiry, manual/automatic mode, RAT association per PLMN (TS 23.122 family).
- **Broadcast steering:** per-frequency and per-RAT priorities, cell-specific offsets/hysteresis, barring/reserved indicators, cell-status indications (TS 36.304 / TS 38.304 families; broadcast content in TS 36.331/38.331 families).
- **Measurements:** received level/quality conditions against suitability criteria.
- **Service context:** attach/voice/data triggers and interworking RAT support.

No values, thresholds, or encodings are given in this course; the list is the complete conceptual input set as published in the specifications' structure.

### 3.2 The trust asymmetry, stated once

Broadcast information must be obeyed for the system to function (there is no pre-authentication alternative), yet it carries no authenticated binding to its claimed operator until later events (if any) that are themselves peer-scoped (Module 04 synthesis). Therefore:

- For defenders, broadcast authenticity is not a reachable goal at TB-1; broadcast *consistency* (with planned values) is the reachable audit object.
- For threat models, manipulation means *the UE's inputs differ from the operator's intended ones during an episode*, whatever the mechanism that produced the difference.
- For consequences, only the landing column matters to identity exposure, and that is governed by admitted paths (K1) and presentation conditions (K3) as much as by any steering change.

### 3.3 Consequence classes

- **N-0 No movement:** inputs differ but selection outcome unchanged (robust due to hysteresis/availability of alternatives). Defensive value: none needed; evidence of manipulation still matters for attribution.
- **N-1 Same-regime movement:** UE moves between cells/frequencies of the same generation. Identity rows unchanged. Impact on availability/quality only.
- **N-2 Weaker-regime movement:** UE lands in a column with weaker identity rows (the D-2 downgrade sense). The only class materially linked to permanent-identity exposure. Requires K1 (admitted), the landing itself (K2), and presentation conditions (K3).

The professional claim "broadcast manipulation led to identity exposure" therefore requires N-2 *and* K3 evidence; N-0/N-1 observations are evidence of input divergence, not of exposure.

## 4. Architecture and Internal Working

### 4.1 Selection decision structure (conceptual)

The UE evaluates, per specification: (a) permissible PLMN/RAT context; (b) cell suitability (quality + status indicators); (c) reselection ranking under priorities/offsets; (d) service-trigger exceptions (emergency, voice fallback). Each stage consumes broadcast inputs. An episode's landing column is the deterministic result of these inputs plus measurement environment. Analysis records inputs, rules, and outcome; it does not craft inputs.

### 4.2 What divergence means evidentially

Divergence (observed broadcast ≠ planned broadcast) can arise from: legitimate change not yet reflected in plan data; temporary/authorised cells; misconfiguration; faults; or unauthorised presentation (threat model). Discrimination uses plan currency, authorisation registers, persistence, and corroborating records (Module 03 Lesson 05 workflow). Only the last cause is adversary-relevant, and only after the others are excluded.

### 4.3 Why K1 limits the consequence of any steering

If the weaker RAT is not admitted for the population (no multi-mode capability, admission policy restricted, anchoring consolidated), steering cannot produce N-2 for that population regardless of broadcast divergence. Conversely, where K1 stands, steering effort is nearly unnecessary: service triggers and normal reselection can land the UE in the weak column. This inversion (configuration dominates steering) is the lesson's central defensive conclusion.

## 5. Architecture Diagram

```mermaid
flowchart TD
    IN["Selection inputs<br/>PLMN lists, steering, status, measurements, service context"]
    RULES["Specified evaluation rules<br/>(TS 23.122 / 36.304 / 38.304 families)"]
    OUT{"Landing class"}
    N0["N-0 no movement"]
    N1["N-1 same-regime"]
    N2["N-2 weaker regime"]
    K3{"K3 presentation<br/>conditions yield?"}
    EXPOS["Permanent-identity exposure<br/>(weak-column rows)"]
    IN --> RULES --> OUT
    OUT --> N0
    OUT --> N1
    OUT --> N2 --> K3
    K3 -->|"yes"| EXPOS
    K3 -->|"no (valid context/SUCI)"| SAFE["No permanent disclosure"]
```

*Figure 1 — Inputs to consequence. Only the N-2 × K3 path is identity-relevant.*

```mermaid
flowchart LR
    subgraph DEF["Defensive levers by strength"]
        direction TB
        L1["Admission/path closure (K1)"]
        L2["Steering aligned with admission (K2)"]
        L3["Presentation closure (K3)"]
        L4["Plan currency + corroboration (evidence)"]
    end
    LIM["Not achievable at TB-1:<br/>authenticating broadcast pre-AKA"]
    DEF ~~~ LIM
```

*Figure 2 — Lever hierarchy; the unreachable goal is stated explicitly.*

## 6. Cellular Technologies Involved

- **TS 23.122:** NAS idle-mode PLMN selection (all generations).
- **TS 36.304 / TS 38.304:** suitable-cell evaluation and reselection rules (LTE/NR).
- **TS 36.331 / TS 38.331:** RRC broadcast message structures (system information).
- **TS 23.272 / TS 23.501:** interworking/service context where fallback or interworking paths exist.
- **Module 01 Lesson 07 estate context:** roaming and multi-generation path sets.

## 7. Protocols and Interfaces

Broadcast/system information on Um/Uu (TB-1) is the manipulated-input interface in the threat model; NAS selection logic consumes PLMN state; interworking procedures connect to TB-3/TB-4 paths for fallback. No message contents, parameters, or encodings are reproduced.

## 8. Authentication and Security Mechanisms

- Broadcast content: no authentication mechanism by design (selection premise).
- Post-selection protections: AKA (peer-scoped), SUCI (identity presentation), integrity (post-activation) — none retroactive to selection inputs.
- Plan/authorisation systems: organisational authentication of configuration truth (the defender's substitute for over-the-air proof).
- Device policy: which RATs/PLMNs a class accepts (T-7).

## 9. Attack Surface Analysis

1. **BC-1 Broadcast claim surface:** what cells assert (all generations; T-1 premise).
2. **BC-2 Steering-parameter surface:** priorities/offsets/lists as configuration (legitimate) and as threat-model input (unauthorised source).
3. **BC-3 Plan-currency surface:** defender's ability to detect divergence (stale data = both false positives and blind spots).
4. **BC-4 Service-trigger surface:** fallback for voice/emergency (K1-dependent).
5. **BC-5 Device-policy surface:** per-class acceptance behaviour (T-7).
6. **BC-6 Claim-grading surface:** N-class and K3 attribution in reports.

## 10. Threat Model

- **Adversary B:** presents claims (R1) that may influence selection; cannot authenticate as the claimed operator; consequence bounded by K1 (admitted paths) and K3 (presentation).
- **Adversary A:** observes selection outcomes and emissions passively.
- **Configuration adversary:** admitted legacy paths/steering that make N-2 routine; audit object, not malicious actor.
- **Benign confounders:** plan-lag, temporary cells, maintenance, refarming, indoor systems, coverage variation, device policy differences.
- **Assumptions under test:** plan currency; admission policy; per-episode telemetry availability; device-class scope; presentation closure per column.

## 11. Documented Vulnerabilities and Research

- **Standardised:** unauthenticated broadcast and selection rules (TS families §6).
- **Experimentally demonstrated:** camping on false claims in labs (all generations incl. SA); RAT-transition measurements in studied deployments.
- **Implementation-dependent:** steering configurations, plan currency, device acceptance classes, per-estate N-2 frequencies.
- **Negative record:** no mechanism authenticates broadcast pre-AKA; no consensus evidence of permanent-identity capture on correctly provisioned SA path solely via selection inputs (K3 closed).
- **Popular-claim tier:** "cell tower simulator steals everything" claims are graded per N-class/K3 evidence in Module 15.

## 12. Offensive Security Research Perspective

No inducement content. Analytical questions only:

1. Which selection inputs does the claim allege diverged, and against which authoritative source?
2. Which landing class (N-0/1/2) was evidenced, and by what record?
3. Which K1/K3 conjuncts stood during the episode?
4. Which benign explanation has not yet been excluded?

## 13. Defensive Security Analysis

- **K1:** admission restrictions/sunsets, anchoring consolidation, IMS voice.
- **K2:** steering aligned with admission; plan integrity; service-trigger inventory.
- **K3:** SUCI correctness (SA), request restraint, context hygiene, per-column presentation closure.
- **Evidence:** plan-diff pipeline, per-episode labels, device-class scope.
- **Residual:** N-0/N-1 manipulation (quality/availability effects) and A-lane metadata remain; state them.

## 14. Detection and Mitigation

- **Indicators:** broadcast-plan divergence (with currency), N-2 transition clusters without service cause, presentation events in weak episodes, device-class-specific behaviour.
- **Limits:** divergence ≠ illegitimacy; clustering ≠ attack; single indicators insufficient (Module 10 standards).
- **Mitigation order:** K1 → K3 → K2 polish → corroborated detection.

## 15. Research Exercise

1. Build the input inventory table with specification family and defensive owner per input (no values).
2. Given five synthetic observations (plan-mismatch broadcast with N-0; mass N-2 after steering change; N-2 by voice trigger only; per-class acceptance difference; SUCI-only presentations during N-2), classify N-class, K-conjuncts, and grade.
3. Rewrite three claims: (a) "broadcast manipulation forced phones onto 2G"; (b) "phones ignore fake broadcasts nowadays"; (c) "we saw the tower's signal, so it was manipulating selection". Each: N-class, K-attribution, evidence, grade.
4. State the residual privacy model after K1/K3 closure (N-0/N-1 + A-lane metadata) in ≤120 words.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Divergence without consequence

A fictional broadcast differs from plan (N-0; no UEs moved). Filed as plan-currency/attribution item; no privacy finding. **Lesson:** consequence class before severity.

### Scenario B — N-2 by service trigger

Voice call in an area without VoLTE → CSFB to GSM (N-2 by service trigger, K1 standing). Owner: voice continuity. **Lesson:** manipulation language would misdescribe a configured path.

### Scenario C — N-2 by steering change

Post-change reselection cluster into GSM (K2 event). Plan review identifies configuration error (fictional). Owner: steering/planning. **Lesson:** K2 attribution with artefact.

### Scenario D — Claim repair

"Fake tower forced 2G" → rewrite: N-class, K-conjuncts, device classes, records, grade. Ungraded until complete. **Lesson:** BC-6 discipline.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Broadcast divergence | Observed broadcast inputs differ from planned/authorised values |
| K1/K2/K3 | Admitted / lands / yields conjuncts (Lesson 03) |
| N-0/N-1/N-2 | No movement / same-regime / weaker-regime landing classes |
| Plan currency | Authority of the comparator used to judge divergence |
| Selection input | Broadcast/measurement/policy datum consumed by specified UE rules |

## 18. Technical Interview Questions

1. List the selection input classes and their specification families.
2. Why can broadcast never be authenticated before selection? What does the defender substitute?
3. Distinguish N-classes and their identity relevance.
4. How does K1 inversion (configuration dominates steering) shape defence?
5. What evidence distinguishes plan-lag from unauthorised claims?
6. Which claims about "forcing 2G" are gradable, and which are not?
7. State the residual privacy model after closure in one paragraph.

## 19. Knowledge Assessment

**Short answers:**

1. Which TS governs PLMN selection functions?
2. Which two TS families set LTE/NR idle-mode rules?
3. Which N-class is identity-relevant?
4. Which conjunct does SUCI protect?

**Applied:**

5. Classify Exercise 2 items by N-class, K-conjuncts, grade.
6. Write the 100-word evidence-graded statement for "Broadcast manipulation caused identity exposure in a fictional district" using only what could be evidenced.

**Answer-key outline:** (1) TS 23.122. (2) TS 36.304/TS 38.304. (3) N-2. (4) K3. (5) Per table: divergence→N-0/N-1 unless N-2+K3; steering→K2; service trigger→K1/K2; device class→T-7; SA presentations→K3 closed. (6) Statement must name N-class record, K-conjuncts, presentation evidence, confounders, and grade.

## 20. Summary

Broadcast and selection manipulation is analysed as inputs → specified rules → landing class → presentation conjunct. Only N-2 with K3 yields identity harm; K1 configuration limits N-2 reach independent of steering skills; broadcast authenticity is unreachable pre-AKA, so defenders audit consistency and consequence instead. Defensive order K1 → K3 → K2 → detection follows. Lessons 05–06 now examine RAN security/legacy dependencies and the LTE-vs-5G evidence-graded comparison, closing Module 05.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* — https://www.3gpp.org/ftp/Specs/html-info/23122.htm
2. 3GPP TS 36.304, *UE procedures in idle mode* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
3. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
4. 3GPP TS 36.331, *E-UTRA; Radio Resource Control (RRC); Protocol specification* — https://www.3gpp.org/ftp/Specs/html-info/36331.htm
5. 3GPP TS 38.331, *NR; Radio Resource Control (RRC); Protocol specification* — https://www.3gpp.org/ftp/Specs/html-info/38331.htm
6. 3GPP TS 23.272, *Circuit Switched (CS) fallback in EPS; Stage 2* — https://www.3gpp.org/ftp/Specs/html-info/23272.htm

**Research context**

7. Downgrade-composition research and RAT-transition measurement literature are reviewed with full, verified citations in Modules 08 and 15. No prevalence claim is asserted here.

---
