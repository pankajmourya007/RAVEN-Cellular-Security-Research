# Lesson 01: Historical IMSI Catcher Research - What the Record Shows

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Apply the case-study structure (background, technology, architecture, weakness, root cause, safe methodology, evidence, limitations, impact, detection, mitigation, lessons, references) to the historical IMSI-catcher research record.
2. Place the record's main threads - GSM specification analysis and demonstration, passive measurement, and policy/device-era documentation - in their correct evidence tiers.
3. Distinguish what the record *establishes* (specified weakness classes, demonstrated lab compositions, documented device class) from what it *does not* (precise firsts, universal prevalence, operational details).
4. Extract root causes in the course's register terms (T-1/T-2/T-3 rows; P3/P4 phases).
5. State the detection/mitigation state as of the record and the lessons for researchers.

## 2. Introduction

This case study is deliberately a *record study*: its subject is the published knowledge about IMSI-catcher technology, not any device. The course has cited the record throughout (Modules 03, 08, 14); here it is consolidated in case-study form, with the same discipline: classes and verdicts, not constructions; conditions attached; unverified details labelled.

## 3. Technical Background

The record comprises four evidence threads:

- **Specification analysis (S-tier facts):** GSM's one-way authentication, cleartext IMSI circumstances, optional/weak ciphering classes, no L3 integrity (TS 43.020/33.102 families); UMTS mutual AKA and integrity introduction (TS 33.102); LTE initial-attach conditions (TS 24.301/33.401); 5G SUCI/home confirmation (TS 24.501/33.501).
- **Laboratory demonstration (X-tier):** false-cell and passive-collection studies in academic/security research settings from the 2000s onward, escalated with SDR tooling; LTE false-eNodeB elicitation in the 2010s with AKA completion blocked (Module 03 Lesson 04).
- **Measurement (X-tier, deployment-scoped):** paging, temporary-identity linkage, and passive signalling studies in studied networks (Modules 09/10 records).
- **Device/commercial class (D-tier, class-attested):** procurement, court, regulatory, and journalistic records establishing the existence and use class under national frameworks across jurisdictions. Precise firsts, model genealogies, and operation counts are *not* uniformly verifiable in open sources and are not asserted here.

## 4. Architecture

Case-study architecture summary: the threat occupies TB-1 (UE↔RAN) via R1 radio-presentation claims and R2 pre-AKA handling, with R3 recording; absent anchored-core and home roles bound all mutual-regime outcomes (Module 03 Lesson 03). Defensive architecture is the wall set (P4 mutual AKA; P3-SA SUCI) plus path closure and lifecycle discipline.

## 5. Security Weakness

The weakness is specified composition: broadcast trust consumed pre-authentication (T-1), bootstrap permanent-identity presentation (T-2), and - in GSM - absent network authentication (T-3), historically with ciphering-class gaps (Module 04 Lesson 01 rows). No implementation bug is required; the record's demonstrations follow the specification.

## 6. Root Cause

Ordering by design: discovery must precede authentication, and early identity presentation was the specified bootstrap. Remediation history: mutual AKA (1999 era) closed impersonation completion; SUCI (Release 15+) closed cleartext permanent presentation on SA paths; admission policy and lifecycle programmes address residuals. The root-cause analysis is thus a *reform ledger*, not a defect attribution.

## 7. Research Methodology (safe level)

Record review method: primary specification texts; peer-reviewed/public laboratory studies with stated conditions; measurement literature with scopes; and documented-incident sources at class level. Each claim is assigned a tier and condition; conflicting popular narratives are corrected by the tables above rather than by new claims. No experiment, capture, or device operation is performed or described in this course.

## 8. Published Evidence

Evidence summary per achievement (Module 03 vocabulary): (i) camping premise demonstrated across generations; (ii) permanent elicitation demonstrated for GSM/LTE conditions and blocked by SA design; (iii) legacy continuation compositions documented; (iv) blocked throughout mutual regimes. Negative results retained: no consensus unanchored completion in mutual regimes; no consensus SA permanent presentation.

## 9. Experimental Limitations

Laboratory scope (conditions, equipment, geography); measurement scope (networks studied, time); device-era opacity (jurisdiction-sealed records); and the honest absence of uniform public detail. These limitations bound what history can assert - the lesson's own grading.

## 10. Potential Impact

Privacy impact per objective matrix (Module 03 Lesson 06): permanent disclosure (legacy conditions), linkage/presence residuals, legacy session exposure classes, availability effects. Impact is always per-population and evidence-graded.

## 11. Detection

Detection state per Module 10: corroborated multi-indicator methods with stated limits; no single indicator suffices; passive classes prevention-weighted. Historical detection claims were repeatedly over-sold and later bounded - part of the record.

## 12. Mitigation

Mitigation ledger: mutual AKA; SUCI with provisioning assurance; admission/sunset; temporary lifecycle; corroborated detection; governance (records, retention, oversight). Priority order per Module 01/09.

## 13. Lessons for Security Researchers

1. Specification ordering is the durable vulnerability class - check phases before mechanisms.
2. Strong AKA without presentation protection is a documented half-measure (LTE record).
3. Evidence tiers keep a field honest; the IMSI-catcher record is most credible where it grades.
4. Negative results are findings: walls and absences direct investment.
5. The gadget narrative is not the security narrative; governance lanes are part of the real record.

## 14. Original References

Verified specification anchors: TS 33.102, TS 33.401, TS 33.501, TS 43.020, TS 24.301, TS 24.501, TS 23.003 (index pages verified in this project). Primary research and incident sources are cited at class level in this lesson and in earlier modules; exact bibliographic details are consolidated in `REFERENCES.md` when completed, per the course's no-fabrication policy.

## 15. Summary

The historical record shows a specification-composition weakness, steadily bounded by architectural reforms, with the strongest evidence at the specification and laboratory tiers, deployment-scoped measurement, and class-level governance documentation. Popular narratives add precision the record lacks; this lesson keeps only what is evidenced.

## 16. Important Terminology

| Term | Term |
| --- | --- |
| Class-attested | Documented as a class without uniform per-case public detail |
| D-tier | Documented incident/class evidence |
| Reform ledger | Root-cause presentation as a sequence of specification reforms |
| S-tier | Specification-anchored fact |
| X-tier | Experimentally demonstrated under stated conditions |
