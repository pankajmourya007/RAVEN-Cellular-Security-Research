# Lesson 05: Rogue Base Station Detection Research

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Present the detection research record in case-study form: indicator studies, multi-source corroboration methods, vantage comparisons (device/operator/research), and false-positive analyses.
2. Explain what the record established about single-indicator heuristics (repeatedly found unreliable) and multi-indicator methods (better in studied environments with explicit confounder accounting).
3. Map the record to the course registers (DS/indicator families; three metrics; confidence vocabulary) and to the attribution workflow.
4. State the experimental limitations of detection studies (scope, ground truth, device/network variance) and the negative results.
5. Grade representative detection claims (device app, operator analytics, academic method) accurately.

## 2. Introduction

Detection research is where the field's claims are hardest to discipline: absence of ground truth, sparsity of events, and overlapping benign processes. The published record's most consistent contribution is exactly the course's most consistent rule - single indicators fail; corroboration with plan and records succeeds within stated limits; passive classes escape detection entirely.

## 3. Technical Background

Indicator families studied: cell/broadcast plan inconsistency, signal/environment discontinuity, registration/failure telemetry, RAT-transition composition; plus device-log and operator-record sources. Metrics: true-positive conditions, false-positive causes, false-negative scope (Module 10 Lesson 01).

## 4. Architecture

Observation sources → indicators → corroboration → attribution (plan+records) or disposition (monitor/stop/re-file). Vantages: device (single UE), operator (anchoring aggregates), research (local controlled). No detector is a specification entity.

## 5. Security Weakness

The detection problem's structural weakness: the adversary's required position produces only *unauthenticated* broadcast artefacts (T-1 premise), while the decisive evidence (anchoring absence) lives outside the observer's radio view - requiring correlation across sources with unequal reach.

## 6. Root Cause

Discovery-before-authentication ordering (Module 01). Hence detection can never authenticate a cell pre-AKA; it can only compare observations to expected legitimate behaviour and correlate records - the basis of all published methods.

## 7. Research Methodology (safe level)

Published studies use controlled receive-only observation, UE-log analysis, operator telemetry under agreement, and synthetic/ground-truth validation setups; false-positive analysis against documented benign changes (temporary cells, optimisation) is the field's quality marker. Method classes only are described here.

## 8. Published Evidence

- X-tier: multi-indicator methods evaluated in studied environments with confounder accounting; single-indicator heuristics discredited across deployments.
- S-tier: the underlying premise and record families (TS 36.304/38.304; TS 36.413/38.413; TS 24.301/24.501).
- D-tier: incident workflows using records-based attribution.
- Negative: no validated universal detector; no single indicator accepted; passive classes undetectable.

## 9. Experimental Limitations

Ground truth scarcity, event sparsity, device and network variance, plan-data quality, legal observation scope, and studied-environment generalisation limits. Detection studies are often small-scale by nature.

## 10. Potential Impact

Detection informs response and confidence but does not prevent exposure; its misuse (single-indicator accusations) has its own harm - false escalation and privacy intrusion into innocent investigations (Module 09 Lesson 04 link).

## 11. Detection

Of detection errors: peer review against the three metrics; control traces; reproducibility checks. This recursion is the module's standard.

## 12. Mitigation

Prevention remains presentation/path closure; detection is corroborated residual control. Recommendations from the record: multi-source joins, plan currency, explicit FN scope, no score-based blending, and per-population statements.

## 13. Lessons for Security Researchers

1. State the indicator's weight ceiling before the finding.
2. Enumerate benign causes; a confounder probe is part of the experiment.
3. Keep attribution downstream; "unresolved" is a valid outcome.
4. Distinguish prevention-weighted passive classes.
5. Reproducibility requires frozen processing and provenance.

## 14. Original References

Verified anchors: TS 36.304, TS 38.304, TS 36.413, TS 38.413, TS 24.301, TS 24.501 (index pages verified in this project). Primary detection studies are cited by class (security and measurement venues); exact details consolidated in `REFERENCES.md` when completed.

## 15. Summary

The detection research record supports a layered, corroborated, explicitly limited methodology; rejects universal or single-indicator detection; and confirms prevention as the primary control for passive exposure. These are the Module 10 conclusions, now anchored in the published case-study record.

## 16. Important Terminology

| Term | Definition |
| --- | --- |
| Confounder probe | Controlled test of an indicator against benign change |
| Ground truth scarcity | Absence of labelled truth in field detection |
| Indicator weight ceiling | Maximum claim a single indicator supports |
| Three metrics | TP conditions, FP causes, FN scope |
