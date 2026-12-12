# Lesson 03: LTE Identity Protection and False-Base-Station Research

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Reconstruct the LTE research arc in case-study form: mutual-AKA baseline → false-eNodeB identity-elicitation findings → privacy measurements (paging/linkage) → mitigation and 5G reform context.
2. Explain why the central LTE result is stated as "(ii) demonstrated, (iv) blocked" and what evidence tier supports each half.
3. Map the research to the course registers (T-1/T-2/T-4 rows; ID-1/ID-2; LA-1 surfaces) and to the defensive levers it motivated.
4. State experimental limitations (lab conditions, studied deployments, device classes) and the negative results that bounded the field.
5. Evaluate popular LTE claims (pro and con) against the case-study tables.

## 2. Introduction

LTE is the pivotal case in this field's research record: the first generation where strong, layered, mutual authentication was already deployed when researchers turned to identity exposure - and where the persistent bootstrap-presentation branch was documented under laboratory conditions. The record informs both the 5G reform and the assessment discipline this course teaches.

## 3. Technical Background

Mechanisms involved (Module 04 Lesson 03): EPS-AKA mutual verification via USIM; NAS/AS split contexts; GUTI-based routine operation; specified initial-attach identity involvement when context is unavailable. Privacy determinants beyond AKA: temporary-identity lifecycle, paging identity policy, and metadata.

## 4. Architecture

UE↔MME (NAS) and UE↔eNodeB (AS) with S1/S6a custody arrows (Module 04 Lesson 03). TB-1 presentation branch precedes both security modes by procedure design - the architectural fact the research made concrete.

## 5. Security Weakness

Presentation-before-proof at bootstrap (T-2) in a mutual-AKA generation: identity involvement under specified no-context conditions, demonstrable by a false eNodeB that never completes AKA.

## 6. Root Cause

The specified procedure ordering (identity branch before security activation), retained from earlier designs within the LTE bootstrap. The AKA itself was not weak; its placement was not protective of the preceding step (Module 04 Lesson 03 §4.1). The 5G SUCI design addresses exactly this.

## 7. Research Methodology (safe level)

Published studies used isolated laboratory setups (SDR-based test environments) with test subscriptions to observe protocol behaviour under controlled conditions; measurement studies used passive observation of studied networks for paging/linkage properties. This course describes only these method classes, not apparatus or operation.

## 8. Published Evidence

- X-tier (lab): false-eNodeB elicitation of the IMSI under stated initial-attach conditions, with authentication not completed.
- X-tier (measurement, deployment-scoped): temporary identity/paging behaviours enabling linkage in studied networks.
- S-tier: the underlying specified ordering and contexts (TS 24.301/33.401).
- D-tier: incident reporting on rogue-cell activity in public/regulator records.
- Negative: no consensus unanchored completion of mutual AKA; no consensus of field prevalence from lab results.

## 9. Experimental Limitations

Laboratory conditions (specific setup, subscription, filters), single-vendor or testbed device behaviour, geography, and time. Measurement studies are network- and window-scoped. Extrapolation to an arbitrary estate requires deployment audits (the course's recurring rule).

## 10. Potential Impact

O-1 conditional permanent disclosure at bootstrap; O-2/O-3 linkage via lifecycle weaknesses; O-5 availability effects. Content decryption is *not* supported in mutual regimes (ceiling).

## 11. Detection

The research fed detection literature: corroborated multi-indicator methods (plan diff, P4 terminations, core-record absence), with single-indicator heuristics repeatedly discredited - a documented part of the record.

## 12. Mitigation

Short-term: request restraint, context validity, paging hygiene, plan currency for attribution. Structural: SUPI concealment (5G SUCI), path admission discipline, and interworking inventory. Detection as residual layer.

## 13. Lessons for Security Researchers

1. Strong authentication can coexist with identity exposure - grade by phase.
2. Laboratory results and deployment prevalence are different claims.
3. Privacy measurement (lifecycle/paging) is as important a research stream as elicitation.
4. Negative results and ceilings discipline the narrative.
5. Reform attribution requires reading the specification delta, not the product cycle.

## 14. Original References

Verified anchors: TS 24.301, TS 33.401, TS 36.304, TS 36.331, TS 36.413 (index pages verified in this project). Primary LTE research is cited by class (peer-reviewed/public security venues and measurement literature); exact bibliographic details are consolidated in `REFERENCES.md` when completed.

## 15. Summary

The LTE research record established that a fully mutual, layered AKA generation could still present its permanent identity at bootstrap to an unanchored cell, and that temporary-identity privacy depended on lifecycle behaviour. Both findings shaped 5G's SUCI/home-confirmation design and this course's phase-first method. Grades: (ii) demonstrated under lab conditions; (iv) blocked; field prevalence deployment-dependent.

## 16. Important Terminology

| Term | Definition |
| --- | --- |
| Bootstrap branch | Pre-security identity involvement at initial attach |
| (ii)/(iv) | Elicitation / AKA completion achievements (Module 03) |
| Deployment-scoped | Measurement valid for studied networks/windows |
| EPS-AKA | LTE mutual authentication (Module 04) |
