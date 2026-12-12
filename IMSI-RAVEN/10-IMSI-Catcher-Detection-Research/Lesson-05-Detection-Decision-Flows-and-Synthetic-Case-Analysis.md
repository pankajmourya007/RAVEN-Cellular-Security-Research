# Lesson 05: Detection Decision Flows and Synthetic Case Analysis

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Execute the module's decision flow from observation to disposition, producing for each station the artefact that justifies proceeding or stopping.
2. Analyse five synthetic cases spanning benign resolution, unresolved anomaly, attribution-capable combination, composition finding, and lane mis-file - stating per case the confidence level and the controls required.
3. Apply symmetric attack to each case (confounder-first and evasion-first) and revise the disposition accordingly.
4. Produce a detection case record in the course's professional format (observation set, baseline, metrics, alternatives, confidence, non-conclusions, retest).
5. Summarise Module 10's synthesis: detection as graded, layered, prevention-complementary science with explicit blind scope.

## 2. Introduction

Lessons 01-04 built: the method (claims, sources, metrics), the indicator register with limits, the error/confidence discipline, and the vantage comparison. This final lesson assembles them into the operational artefact - a decision flow exercised on fully synthetic cases whose ground truth is known (they are fabricated by design). The value is not the cases; it is the flow's insistence that every step leave evidence.

## 3. Technical Background

### 3.1 The decision flow (course standard)

Observation intake (source, provenance, regime) → indicator match (Lesson 02 register) → baseline comparison (plan, history, peers) → alternative-explanation round (FP register; confounder-first) → records correlation (anchoring presence/absence with completeness argument) → confidence assignment (Lesson 03 levels) → disposition:

- **Stop - legitimate explanation** (record with excluded alternatives).
- **Monitor - unresolved** (record with open alternatives and retest conditions).
- **Escalate - anomaly attribution candidate** (hand to Module 03 Lesson 05 workflow / regulatory-operator process; never a verdict at this stage).
- **Re-file - wrong lane** (infrastructure finding to Module 05 lane; passive-only to privacy lane).

Each arrow requires an artefact; the flow is an evidence pipeline, not a decision tree for intuition.

### 3.2 What synthetic cases can and cannot teach

They teach the flow's discipline and the grading language because their ground truth is stipulated. They cannot teach real prevalence, real adversary capability, or real detector performance - no conclusion about any live network or product follows from a fabricated case, and this lesson asserts none.

## 4. Architecture and Internal Working

### 4.1 Case record template

Case ID | fictional context | observation set (sources) | baseline | indicator(s) matched | alternatives considered/excluded (artefact) | records correlation (result + completeness) | confidence | disposition | non-conclusions | retest.

### 4.2 The five synthetic cases

**CASE-01 - Legitimate explanation (stop).** Observation: plan-mismatched broadcast in District Q during a fictional event window. Alternatives: temporary-cell register entry found (artefact); core records show the identity active. Disposition: stop - legitimate (temporary cell). Confidence in explanation: high. Retest: none; plan-currency note.

**CASE-02 - Unresolved (monitor).** Observation: best-server discontinuity + two P4 terminations, no plan mismatch. Alternatives: propagation anomaly plausible; core telemetry shows a coincident fault ticket (fictional). Disposition: monitor - fault hypothesis pending; retest after ticket closure. Confidence of anomaly: low-moderate.

**CASE-03 - Attribution-capable combination (escalate as candidate).** Observation: persistent plan-mismatch cell (two receivers), duplicated identity geography (fictional), and verified absence of core associations for the claimed identity in the window (completeness argument), temporary register excluded. Disposition: escalate - anomaly attribution candidate (B-lane), moderate-high confidence; hand to workflow. Non-conclusions: no content claim; no prevalence claim.

**CASE-04 - Composition finding (path owner).** Observation: SA→EPS transition cluster after a fictional steering change; presentation records in EPS column follow. Disposition: composition finding - path owner; identity exposure graded per EPS rows, not from transition volume. Confidence: moderate (change record + presentation correlation).

**CASE-05 - Lane mis-file (re-file).** Observation: SBI certificate expiry flagged as "IMSI catcher indicator". Disposition: re-file - TB-4 platform finding (Adversary E-adjacent); no TB-1 evidence. Confidence: high for the platform finding; none for a rogue claim.

### 4.3 Symmetric attack on the cases

Confounder-first: CASE-03's strongest remaining benign explanation is shared-plan lag across both receivers - excluded only by the register artefacts; without them it would be CASE-02. Evasion-first: CASE-03's FN scope includes ephemeral presence and mimetic parameters; its disposition says "candidate", never "confirmed". CASE-04's FN scope: no-transition strategies. CASE-01's lesson: legitimate explanations must be recorded with the same evidence rigour as anomalies.

### 4.4 Aggregation of the module's results

Detection results accumulate as (a) indicators with metrics, (b) error structure, (c) vantage ceilings, (d) case records. No composite score is defined; professional output is the record set plus a narrative that cites records, exactly as Module 05 Lesson 06's row-citation discipline requires.

## 5. Architecture Diagram

```mermaid
flowchart TD
    O["Observation intake<br/>(provenance, regime)"]
    I["Indicator match<br/>(Lesson 02 register)"]
    B["Baseline comparison"]
    ALT["Alternative-explanation round<br/>(confounder-first)"]
    REC["Records correlation<br/>(anchoring + completeness)"]
    CONF["Confidence assignment"]
    D{"Disposition"}
    S1["Stop - legitimate"]
    S2["Monitor - unresolved"]
    S3["Escalate - attribution candidate"]
    S4["Re-file - other lane"]
    O --> I --> B --> ALT --> REC --> CONF --> D
    D --> S1
    D --> S2
    D --> S3
    D --> S4
```

*Figure 1 - The decision flow; every arrow carries an artefact (§3.1).*

```mermaid
flowchart LR
    subgraph ACC["Accumulating results (no composite score)"]
        direction TB
        A1["Indicator records + metrics"]
        A2["Error structure (FP/FN)"]
        A3["Vantage ceilings"]
        A4["Case records"]
    end
    OUT["Professional output:<br/>record set + narrative citing records"]
    ACC --> OUT
```

*Figure 2 - Module 10 output form.*

## 6. Cellular Technologies Involved

All regimes as case contexts: LTE bootstrap (CASE-02/03 structure), SA concealment (CASE-04 baseline rows), legacy columns (path owner rows), platform interfaces (CASE-05 lane guard). SUCI's presence changes CASE-03's expected presentation form (concealed on SA) without changing the flow.

## 7. Protocols and Interfaces

Same observation surfaces as Lessons 01-04 (NAS/RRC opening, broadcast, paging, S1AP/NGAP records, plan systems). The lesson reproduces no message contents; cases are described at property level.

## 8. Authentication and Security Mechanisms

The flow's records step depends on the regime's mechanisms (§6): mutual-AKA terminations are the observable, SUCI determines presentation form, and anchoring absence is the decisive records result. No case credits ciphering or integrity with false-cell resistance; no case asserts AKA was broken. This is the module-wide mechanism discipline in five worked examples.

## 9. Attack Surface Analysis

Case-derived surfaces (each already registered; the cases show them operating):

- CASE-02: baseline/confounder surface (DS-1/DS-2) - correct response is monitor, not escalation.
- CASE-03: evidence surface (DS-3) - register artefacts carry the case.
- CASE-04: scope surface (DS-5) - composition not identity.
- CASE-05: lane surface - platform finding re-filed.
- CASE-01: currency surface - plan lag manufactures anomalies.
- All: claim surface (DS-4) - none escalates beyond its metric set.

## 10. Threat Model

- **Observed adversary B:** appears in CASE-03 as candidate, in CASE-04 as composition, absent in CASE-01/02/05 - the normal reality that most anomalies are not rogue.
- **Evasion:** each case's FN scope stated; "candidate" never upgraded by narrative.
- **Analyst error:** the five cases deliberately include one false escalation risk (CASE-02 fault), one lane error (CASE-05), and one genuine combination (CASE-03) - training discrimination, not confirmatory bias.
- **Assumptions under test:** plan currency, register completeness, records completeness, regime labels, confidence grounds.

## 11. Documented Vulnerabilities and Research

- **Method basis:** cases exercise the methods documented across the course's verified specification families and the published detection research record (Module 15, scoped).
- **Standardised structure:** phases, walls, and records semantics per Modules 01-06.
- **Implementation-dependent:** every real-world instantiation of these cases.
- **Negative:** no case concludes a live-network fact; none is presented as evidence about any real event.

## 12. Offensive Security Research Perspective

The synthetic method is the professional analogue of a tabletop exercise in security operations: ground truth known, decisions forced, evidence recorded. The research-grade skill is the *symmetric attack* (§4.3) - keeping the case honest under both benign and evasion assumptions - which transfers directly to real casework without any procedure for causing events in real networks.

## 13. Defensive Security Analysis

- Use the case record template for all detection analyses (consistency across teams).
- Require the register artefact at every escalation (CASE-03 standard).
- Refuse lane merges (CASE-05).
- Treat "monitor" as an outcome with retest conditions, not indecision (CASE-02).
- Keep plan data current to shrink CASE-01-class noise.
- Re-grade after any baseline/regime change.

## 14. Detection and Mitigation

Detection of case-record defects: peer review against the template and the three metrics. Mitigation: correct the record's class or level, complete the missing artefact, or return it. Module-level mitigation of the underlying exposure remains Module 01's closure programme; this lesson's contribution is the auditable case discipline that supports response without overclaiming.

## 15. Research Exercise

1. Complete the case record template for all five synthetic cases in your own words, preserving dispositions and non-conclusions.
2. Construct a sixth synthetic case of the "passive-only harvest" type and walk it to the correct disposition (expected: re-file, privacy lane).
3. Symmetric attack CASE-04: list two benign explanations to exclude and two evasion behaviours for FN scope.
4. Aggregate the five cases into a records table and a five-line narrative citing records only (no adjectives).

## 16. Example Scenarios

The five cases of §4.2 are this lesson's scenario set; each is restated here with its one-sentence teaching:

- CASE-01: plan-currency artefacts turn an alarming observation into a documented legitimate explanation.
- CASE-02: a plausible fault keeps an anomaly at monitor with retest, refusing escalation on weak signal.
- CASE-03: only the plan+register+records combination earns candidate status - and still not a verdict.
- CASE-04: transition volumes bound a composition finding, never an identity claim.
- CASE-05: lane discipline re-files a platform issue away from rogue accounting.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Attribution candidate | Case meeting the corroboration ladder short of a verdict |
| Case record | The template-bounded detection artefact (§4.1) |
| Disposition | Stop/monitor/escalate/re-file outcome with retest conditions |
| Ground truth (stipulated) | Known-by-construction truth of synthetic cases |
| Symmetric attack | Confounder-first and evasion-first reasoning on one's own case |

## 18. Technical Interview Questions

1. Which artefact carries CASE-03 from monitor to candidate?
2. Why is CASE-02's "monitor" a complete outcome?
3. What lane does CASE-05 belong to, and which register proves it?
4. Apply the three metrics to CASE-03 in one paragraph.
5. What would change CASE-01 to CASE-03, and what evidence would that require?
6. Which case demonstrates DS-5 scope discipline, and how?
7. Summarise Module 10's output form and why no composite score exists.

## 19. Knowledge Assessment

**Short answers:**

1. Name the four dispositions.
2. Which case is a composition finding?
3. Which case is re-filed?
4. Which artefact excludes the temporary-cell explanation in CASE-01?

**Applied:**

5. Grade: (a) CASE-03 escalated to "confirmed rogue cell"; (b) CASE-02 after fault closure re-examined with records correlation; (c) CASE-05 reported in the IMSI-catcher register.
6. Write CASE-03's non-conclusions list (min three).

**Answer-key outline:** (1) Stop, monitor, escalate, re-file. (2) CASE-04. (3) CASE-05. (4) Temporary-cell authorisation register entry. (5) (a) Over-grade - candidate only; (b) Correct next step with retest conditions; (c) Wrong register - TB-4 platform lane. (6) No content decryption claim; no prevalence; no attribution of operator/purpose; no field-generalisation from synthetic case.

## 20. Summary

Module 10 closes with the decision flow as an evidence pipeline: intake with provenance, indicator matching against a bounded register, baseline comparison, confounder-first alternatives, records correlation with completeness arguments, qualitative confidence, and one of four dispositions with retest conditions. Five synthetic cases exercise the flow across legitimate, unresolved, candidate, composition, and re-filed outcomes; symmetric attack keeps every case honest under benign and evasion assumptions. The module's output is a record set and citation-bound narrative - never a composite score, never a verdict from an alarm. Module 11 next turns to telecom forensics: evidence handling and investigation methods that detection records feed into.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.413, *E-UTRAN; S1 Application Protocol (S1AP)* - https://www.3gpp.org/ftp/Specs/html-info/36413.htm
2. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* - https://www.3gpp.org/ftp/Specs/html-info/38413.htm
3. 3GPP TS 36.304, *UE procedures in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/36304.htm
4. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* - https://www.3gpp.org/ftp/Specs/html-info/38304.htm
5. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
6. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

7. The published detection and measurement literature (with its false-positive analyses) is reviewed with full, verified citations in Module 15. All cases in this lesson are fabricated for training; none is evidence about any real network.

---
