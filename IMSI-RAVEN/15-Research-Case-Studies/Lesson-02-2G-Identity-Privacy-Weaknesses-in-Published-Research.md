# Lesson 02: 2G Identity-Privacy Weaknesses in Published Research

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Present the 2G identity-privacy research record in case-study form: what was published, which weaknesses it established, and at which evidence tiers.
2. Summarise the main weakness classes - cleartext IMSI presentation circumstances, one-way authentication, weak/prohibited cipher generations, temporary-identity lifecycle/paging failures, and no integrity - with the specification anchors.
3. Explain the root causes in the course's register terms and the reforms that followed (mutual AKA; algorithm prohibitions/modernisation; lifecycle programmes; SUCI at 5G).
4. State the limitations of the record (conditions, studied deployments, implementation scope) and the lessons for researchers.
5. Grade representative claims about 2G privacy correctly, including the common overstatements.

## 2. Introduction

GSM's identity and confidentiality weaknesses are the best-documented baseline in cellular privacy research: two decades of specification analysis, cryptanalysis, measurement, and demonstration. Consolidating them as one case study makes the course's method visible in the record's own shape - specified properties first, demonstrated compositions second, deployment measurements third, and always with conditions attached.

## 3. Technical Background

Weakness classes and anchors:

- **Cleartext IMSI circumstances (T-2):** identity involvement during location updating/call opening when no valid TMSI is available, before ciphering (TS 24.008 family; Module 02 Lesson 02).
- **One-way authentication (T-3):** no specified network-to-UE proof (TS 43.020/33.102 heritage; Module 04 Lesson 01).
- **Ciphering classes:** A5/GEA generations ranged from prohibited-weak to modernised, with no-cipher configurations historically possible (TS 43.020 lineage).
- **No integrity protection:** manipulation not cryptographically detectable in the regime (Module 04 Lesson 06 matrix).
- **Temporary-identity lifecycle and paging failures (T-4):** reallocation absence, long-lived values, permanent-identity paging documented in privacy measurement (Module 02 Lesson 03; Module 09).

## 4. Architecture

The 2G architecture rows (Module 01 Lesson 02 §4.1): BTS/BSC/MSC-VLR with HLR home authority; TB-1 air interface weakest; no authenticated network peer at L3. The false-cell model M-GSM is the architectural consequence.

## 5. Security Weakness

Composition of §3 classes: specified pre-proof presentation + unverifiable network + class-dependent confidentiality + absent integrity + lifecycle/paging gaps. Each is documented; their composition explains the regime's historical exposure without any implementation assumption.

## 6. Root Cause

Closed-network era design assumptions (trusted radio environment, expensive equipment) instantiated in a bootstrap-honest procedure. The privacy harms are consequences of *function-first ordering* and *optional protection*, not of defective code.

## 7. Research Methodology (safe level)

Literature review: specification texts (S), cryptanalysis verdict classes (X), passive measurement scopes (X, deployment), and incident-class records (D). Claims are tabulated per class with conditions; popular summaries are corrected against the tables. No experiment is conducted.

## 8. Published Evidence

- S: all specification properties above (verifiable by any reader).
- X (lab/field class): false-cell and passive collection demonstrated; cipher-class weaknesses analysed in peer-reviewed venues; paging/linkage measured in studied deployments.
- D: governance and device-class documentation.
- Negative: no specification mechanism gives the GSM UE network authentication; no claim of universal current exploitability is asserted (deployment classes and allow-lists vary).

## 9. Experimental Limitations

Conditions (bootstrap state, cipher class, deployment configuration); studied-deployment scope; vendor/class implementation variance; and the passage of time (configurations change; sunset programmes reduce reach). Every generalisation carries these.

## 10. Potential Impact

Per objective matrix (M-GSM): O-1 (permanent disclosure) in specified conditions; O-2/O-3 linkage/presence; O-4 legacy session classes; O-5 availability. Impact is population- and configuration-scoped.

## 11. Detection

Limited by regime properties: no authentication anomaly exists to detect; paging/lifecycle detection applies (Module 10); corroborated attribution is records-based. Passive classes prevention-weighted.

## 12. Mitigation

Sunset/admission restriction (decisive), algorithm allow-list enforcement and RAND discipline (interim), lifecycle/paging hygiene, and detection for residual anomalies. The reform ledger ends at 5G SUCI for presentation and continues as deployment policy.

## 13. Lessons for Security Researchers

1. Read specifications for ordering and option matrices before hunting implementations.
2. Keep class, condition, and deployment separate in every sentence.
3. Treat negative results (no network auth exists) as first-class findings.
4. Prefer prevention-weighting for passive exposure.
5. Measure lifecycle behaviour in deployments; it is a privacy determinant independent of AKA.

## 14. Original References

Verified anchors: TS 43.020, TS 33.102, TS 24.008, TS 23.003, TS 36.304 (contrast context) - index pages verified in this project. Primary research sources are cited by class here; exact details are consolidated in `REFERENCES.md` when completed (no fabricated citations).

## 15. Summary

The published 2G record documents a specified composition weakness across authentication directionality, presentation ordering, cipher classes, integrity, and lifecycle - the historical baseline against which every later generation's reforms (mutual AKA, integrity, SUCI, lifecycle programmes) are measured. Its evidence tiers are strong and its deployment reach is market-scoped by sunset policy.

## 16. Important Terminology

| Term | Definition |
| --- | --- |
| Cipher class | Prohibited-weak / legacy / modernised generation grouping |
| M-GSM | 2G model instantiation (Module 03 Lesson 08) |
| Reform ledger | Root cause as a sequence of specification reforms |
| S/X/D tiers | Specification / demonstrated / documented-class evidence |
