# Lesson 04: SUCI and 5G AKA Security Research

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Reconstruct the 5G security research record in case-study form: SUCI presentation concealment and home confirmation design → formal analyses of 5G AKA → SUCI implementation/provisioning studies → downgrade/interworking compositions → residual linkability questions.
2. State the central negative result (no consensus permanent-SUPI recovery from correctly provisioned SA presentation by radio observers/false cells) and the positive residuals (linkage, provisioning defects, path reversion, custody).
3. Explain home-only resolution and home-confirmed AKA as architectural controls and the property each is analysed for in the literature.
4. Distinguish standardised capability, implementation-dependent findings, and open research questions per the master instruction's four-way vocabulary.
5. Grade representative 5G claims and state the experimental limitations of the record.

## 2. Introduction

5G is the first generation whose identity protection was designed against the documented LTE finding (Lesson 03). The research record since then has been mostly about *assurance*: formal verification of the authentication exchange, implementation studies of concealment, and path/linkage analyses of what concealment does not cover. That shape - strong architecture, graded realisation - is exactly the course's conclusion in Module 09 Lesson 03, and this case study shows the literature behind it.

## 3. Technical Background

Mechanisms (Module 04 Lesson 04): 5G AKA with home confirmation (AUSF verifies the serving quantity); SUCI concealment with home-only UDM resolution; 5G-GUTI routine identities; NAS/RRC contexts; SEPP-mediated roaming SBI.

## 4. Architecture

UE→gNodeB (RRC)→AMF (NAS)→AUSF/UDM (home SBI) with TB-1 presentation of SUCI and TB-4 home resolution. The architecture makes the visited network structurally excluded from SUPI and the home the sole authority - the property the literature analyses.

## 5. Security Weakness

No TB-1 permanent-identity weakness is established for correct SA. The studied residual weaknesses are:

- implementation/provisioning defects (wrong home key, null-scheme acceptance, computation variance),
- path reversion (NSA/EPS/legacy episodes with IMSI rows),
- temporary-identity/paging linkage (ID-2),
- metadata inference (Module 09 Lessons 01-02),
- custody/platform rows (TB-4),
- linkability properties of repeated presentations (open, scheme-scoped).

## 6. Root Cause

For the established result: by design, presentation is concealed and resolution home-anchored. For residuals: realisation and path dependencies (the course's I-grade register), not failures of the authentication design.

## 7. Research Methodology (safe level)

Formal-verification studies of AKA protocols; specification analysis; conformance and implementation studies with device classes; path/composition threat-model research; measurement of linkage/metadata properties in studied deployments. Method classes only.

## 8. Published Evidence

- S: concealment/home resolution/home confirmation (TS 33.501/24.501/23.003/23.501).
- X (analytical/formal): 5G AKA protocol analysis results at property level.
- I: provisioning/scheme/device-class findings, per deployment.
- D: home/core custody incident classes.
- Negative: no consensus cleartext SUPI elicitation against correct SA.

## 9. Experimental Limitations

Scheme and implementation scoping; device-class variance; deployment and window scope of measurements; the short history of SA deployments relative to LTE research decades - all bound what the record supports.

## 10. Potential Impact

Residual impact classes: linkage/presence inference; policy defect exposure if provisioning fails; interworking episodes; custody. Permanent-identity impact requires an evidenced defect or path - not a 5G label.

## 11. Detection

Resolution-failure analytics by batch; scheme/null mix; path-transition volumes; lifecycle distributions; SBI/certificate anomalies. Prevention-weighted for passive residuals.

## 12. Mitigation

Provisioning QA, scheme policy, path closure, lifecycle discipline, custody governance, SEPP policy - the six-element gate (Module 09 Lesson 03).

## 13. Lessons for Security Researchers

1. Design reforms can be verified architecturally while realisation remains open - publish both.
2. Formal analysis and deployment assurance are complementary literatures.
3. Residual linkability is a measurement field, not an assumption.
4. Interworking paths are part of the privacy model.
5. Negative results anchor credible 5G reporting.

## 14. Original References

Verified anchors: TS 33.501, TS 24.501, TS 23.003, TS 23.501, TS 33.310, TS 29.500 (index pages verified in this project). Primary 5G security research is cited by class (formal-verification and security venues; conformance literature); exact details consolidated in `REFERENCES.md` when completed.

## 15. Summary

The SUCI/5G AKA record shows a design reform that closes TB-1 permanent presentation as specified, verified by analysis, while preserving graded residuals (provisioning, path, linkage, custody). The four-way status vocabulary disposes of each claim: S capability, I realisation, A proposals, F open questions - and the course's six-element gate is the operational form of that record.

## 16. Important Terminology

| Term | Definition |
| --- | --- |
| Home confirmation | AUSF verification of serving quantity |
| Home-only resolution | UDM de-concealment, no visited access to SUPI |
| Provisioning defect | Wrong/missing key or scheme configuration |
| Residual linkability | Open research question on repeated presentations |
| Six-element gate | Anchoring, key identity, scheme policy, conformance, path, lifecycle |
