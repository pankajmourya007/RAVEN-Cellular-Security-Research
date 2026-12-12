# Lesson 03: SUPI/SUCI Privacy Research and Implementation Considerations

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. State SUCI's privacy claims precisely (permanent-identity non-disclosure at presentation on SA paths; home-only resolution) and separate them from non-claims (unlinkability, anonymity, metadata protection).
2. Summarise the research themes around SUPI/SUCI: linkability of presentations, provisioning and scheme policy, downgrade/interworking paths, and home-network concentration.
3. Distinguish specification-base behaviour from implementation-dependent findings and grade each claim accordingly (Module 08 Lesson 05).
4. Design a provisioning/scheme audit at artefact level (home key identity verification, null-scheme policy, USIM/ME conformance evidence) without any operational procedure.
5. Explain the privacy-property matrix (unlinkability/transparency/intervenability per observer class) for SUCI-protected identities.
6. Evaluate a SUCI privacy claim from vendor/media/academic material for anchoring, provisioning evidence, path set, and lifecycle posture.

## 2. Introduction

SUCI is the course's paradigm example of an architectural privacy reform whose *field value is implementation-bound*. Module 02 Lesson 04 established the mechanism; Module 08 graded it; this lesson examines what the research community actually studied - and what remains open - so the learner can neither over-claim immunity nor under-claim the genuine progress. The method is the same as all privacy lessons: per observer class, per property, with evidence tiers named.

## 3. Technical Background

### 3.1 The claims and the non-claims

Claimed (specification base, TS 33.501/TS 24.501/TS 23.003):

- On SA initial registration, the SUPI is not transmitted in recoverable form; the concealed value is resolved only at the home UDM.

Not claimed:

- Repeated SUCI presentations unlinkable to all observers (linkability analysis is scheme- and implementation-dependent).
- 5G-GUTI unlinkability (Module 02 Lesson 03 lifecycle governs).
- Location/metadata hiding (Module 09 Lessons 01-02).
- Inheritance by EPS/legacy paths (Module 01 Lesson 07).
- Device anonymity (observer classes V/H/L still resolve identity under governance).

### 3.2 Research themes (property level)

- **Presentation linkability:** whether repeated concealed presentations can be correlated by passive observers, and which scheme/implementation properties (randomisation quality) affect it. Findings are scheme- and implementation-scoped, not generation-wide.
- **Provisioning correctness:** home-key identity, scheme configuration, and null-scheme acceptance are the recurring field-risk themes; failures degrade privacy without any protocol bug.
- **Downgrade and interworking:** path composition (NSA anchoring, EPS interworking, legacy fallback) can route around SA concealment; the SA claim is episode-scoped.
- **Home concentration:** resolution authority at UDM is both the protection and a single high-value custody point (TB-4 governance).
- **Device/USIM variance:** conformance differences in concealment computation across classes.

### 3.3 Property matrix (template; entries filled per audit, not asserted here)

| Observer class | Unlinkability | Transparency | Intervenability |
| --- | --- | --- | --- |
| A passive (SA path) | Scheme/implementation-dependent; lifecycle-bounded | n/a (auditor-mediated) | n/a |
| B false cell (SA) | No permanent disclosure; residual per defect/path | n/a | n/a |
| V visited insider | SUPI excluded; serving temporaries/metadata remain | Contractual/regulatory | Subject rights via home operator |
| H home insider | Permanent identity held under governance | Regulatory/audit | Correction/redress via operator/legal process |
| P platform intruder | Custody-dependent | Security audit | Breach response |
| L lawful process | Legal-framework-bounded | Oversight mechanisms | Legal remedies |

*Table 1 - Matrix template. Each cell is an audit question with an artefact; no cell is filled by a generation label.*

### 3.4 What raises confidence in a SUCI privacy claim

Anchoring statement (SA) + home-key identity verification + scheme/null policy stance + USIM/ME conformance evidence + path-set closure + 5G-GUTI lifecycle evidence. If any element is missing, the claim remains "standardised capability, field grade pending".

## 4. Architecture and Internal Working

### 4.1 The SUCI assurance chain

Personalisation (home key written, scheme configured) → UE computation (per presentation) → home resolution (UDM private key) → policy enforcement (expected scheme accepted only) → telemetry (resolution failures, scheme mix, null incidence) → audit (batch-level artefacts). Each link has a custodian and an evidence artefact; the chain's privacy grade is its weakest audited link - a direct instance of the course's weakest-column rule at provisioning level.

### 4.2 Linkability analysis posture

The honest position: concealment removes permanent disclosure; whether repeated presentations are correlatable is an empirical question for a stated scheme and implementation, answered in research by measurement and in audit by conformance evidence. This course takes no position on any specific scheme's linkage properties beyond the published-research consensus that they require analysis, not assumption (Module 14/15 record).

### 4.3 Relation to temporary-identity privacy

SUCI protects the presentation event; 5G-GUTI lifecycle protects routine operation. Both are necessary: an estate with perfect SUCI and undisciplined 5G-GUTI remains linkage-exposed (ID-2); an estate with disciplined GUTI and defective SUCI remains disclosure-exposed (ID-3). Reports state both rows.

## 5. Architecture Diagram

```mermaid
flowchart LR
    PERS["Personalisation<br/>home key + scheme"] --> COMP["UE computation<br/>per presentation"]
    COMP --> RES["Home UDM resolution"]
    RES --> POL["Scheme policy enforcement"]
    POL --> TEL["Telemetry<br/>(failures, scheme mix, null)"]
    TEL --> AUD["Audit artefacts<br/>(batch-level)"]
    AUD -.->|"weakest link"| PERS
```

*Figure 1 - Assurance chain; the dotted edge shows audit feedback to the weakest link.*

```mermaid
flowchart TB
    subgraph CLAIM["SUCI claim elements"]
        direction TB
        C1["SA anchoring"]
        C2["Home key identity verified"]
        C3["Scheme/null policy"]
        C4["UE/USIM conformance"]
        C5["Path-set closure"]
        C6["5G-GUTI lifecycle"]
    end
    CLAIM --> GRADE["Field grade only when all six evidenced"]
```

*Figure 2 - Six-element claim gate (used in §19/§20 exercises).*

## 6. Cellular Technologies Involved

5G SA (primary), 5G NSA/EPS interworking (path columns), USIM/eUICC provisioning ecosystems, UDM/AUSF custody, SEPP-mediated roaming. Legacy generations appear only as path destinations that suspend SUCI protections.

## 7. Protocols and Interfaces

TS 24.501 registration presentation; TS 33.501 concealment architecture; TS 23.003 identity structures; TS 23.501 UDM placement; TS 36.331/38.331 broadcast context (selection premise). No cryptographic construction detail is given; Module 14 treats deployment realisation.

## 8. Authentication and Security Mechanisms

SUCI (presentation concealment) and home-confirmed AKA (exchange authenticity) are independent mechanisms - the two-wall model (Module 04 Lesson 06). This lesson adds the privacy-property layer above them: concealment affects disclosure; AKA affects impersonation; neither determines linkability or metadata exposure, which lifecycle and minimisation address. No mechanism replaces another's property.

## 9. Attack Surface Analysis

Register linkage: SS-1 provisioning defects (ID-3); SS-2 presentation linkability (ID-2-adjacent); SS-3 path composition (S-2/DG); SS-4 home custody (AL-3/ID-5); SS-5 device variance (T-7); SS-6 claim overstatement (ID-6). Each with owner and artefact per Module 02 Lesson 06.

## 10. Threat Model

- **Assets:** SUPI confidentiality outside home; presentation linkability; provisioning integrity; home custody.
- **Adversaries:** A (passive; scheme/lifecycle-dependent residual), B (false cell; permanent disclosure blocked on correct SA), V (SUPI excluded; metadata remains), H/P (custody governance), L (legal framework), F (device variance).
- **Assumptions under test:** the six-element gate (Figure 2); path closure; lifecycle telemetry; home access governance.
- **Confounders:** interworking episodes, device classes, scheme configuration differences.

## 11. Documented Vulnerabilities and Research

- **Standardised:** concealment and home-only resolution (TS families cited).
- **Demonstrated/analysis:** scheme and implementation linkability analyses; provisioning-pitfall studies; downgrade-path compositions. Grade per source, implementation-scoped (Module 14/15 Lesson 04).
- **Documented class:** home/core custody exposure incidents at TB-4.
- **Negative record:** no consensus permanent-SUPI recovery from correctly provisioned SA presentation by radio observers/false cells.
- **Implementation-dependent:** all field-grade elements of Figure 2.

## 12. Offensive Security Research Perspective

For a SUCI claim: check the six elements, name the observer class, and quote the residual property per class from Table 1. Claims that assert anonymity, or that ignore path/lifecycle rows, are returned. No concealment computation, de-concealment, or provisioning procedure is taught.

## 13. Defensive Security Analysis

- Provisioning: key-identity verification, dual control, batch acceptance.
- Scheme policy: expected-scheme enforcement; null justification workflow.
- Path: SA anchoring, admission scoping, interworking inventory.
- Lifecycle: reallocation/paging discipline.
- Custody: UDM access governance, telemetry, audit.
- Claim hygiene: Figure 2 gate in every report line.

## 14. Detection and Mitigation

Resolution-failure rates by batch; scheme/null mix; SA-EPS transition volumes; 5G-GUTI lifetime distributions; SBI/certificate anomalies. Limits: passive residuals are prevention-weighted; conformant SA false-cell episodes are quiet. Mitigation order: provisioning -> path -> lifecycle -> custody -> corroborated detection.

## 15. Research Exercise

1. Fill Table 1 for one fictional operator per audit-question form (no grades asserted beyond artefact availability).
2. Apply the Figure 2 gate to three claims: (a) "SUCI makes 5G users anonymous"; (b) "SUCI linkability is proven impossible"; (c) "SUCI field deployment in Operator Fictional-01 verified (artefacts listed)".
3. Draft the null-scheme policy justification workflow (who decides, what evidence, what review) as a governance paragraph only.
4. Explain in ≤120 words why SUCI's home concentration is simultaneously protective and a governance duty (name both TB lanes).

## 16. Example Scenarios

Synthetic operator Fictional-01; synthetic subscriber S-1001 (values fictional).

### Scenario A - Verified deployment claim

A fictional audit presents: SA anchoring evidence, home-key identity verification record, scheme policy statement, conformance summary, path inventory (GSM fleet scoped out of handset population), GUTI lifetime telemetry. Claim is graded "field posture evidenced for named population" - not "anonymous".

### Scenario B - Provisioning defect

A fictional batch shows resolution-failure elevation; root cause: mismatched home key. Grade: ID-3 implementation-dependent; remediation: personalisation QA; no protocol claim.

### Scenario C - Path bypass

A fictional NSA district and GSM-admitted fleet exist around a verified SA core: three rows reported separately with population scoping.

### Scenario D - Linkability overstatement

A claim that SUCI "guarantees unlinkability" is returned: unlinkability is scheme/implementation-dependent and lifecycle-bounded (Table 1). Corrected to per-class residual statement.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Assurance chain | Provisioning → computation → resolution → policy → telemetry → audit (§4.1) |
| Scheme policy | Which concealment schemes are accepted/enforced at home |
| Six-element gate | Anchoring, key identity, scheme/null, conformance, path, lifecycle (§3.4) |
| Null scheme | Presentation without concealment where permitted (policy item) |
| Residual matrix | Per-observer-class remaining powers after SUCI (Table 1) |

## 18. Technical Interview Questions

1. State SUCI's claim and three non-claims in your own words.
2. Which research themes are scheme-scoped, and which are governance-scoped?
3. Why is "SUCI linkability" an empirical question rather than a settled property?
4. What artefacts would you request to verify home-key identity?
5. How do SUCI and 5G-GUTI lifecycle controls complement each other (name the register IDs each addresses)?
6. Which observer class still resolves identity in SA, and under what governance?
7. When is a SUCI claim "field grade pending", and who signs off that judgement?

## 19. Knowledge Assessment

**Short answers:**

1. Which TS family specifies SUCI concealment architecture?
2. Which function resolves SUCI?
3. Which property is NOT provided by SUCI (name one)?
4. What is the weakest link of the assurance chain?

**Applied:**

5. Grade: (a) "SUPI not recoverable by radio observers on correct SA" (standardised); (b) "repeated SUCI presentations are unlinkable" (returned: empirical/implementation-scoped); (c) "null scheme accepted without justification" (policy finding).
6. Write the audit request list (five artefacts) for the six-element gate minus anchoring (which the operator's path inventory supplies).

**Answer-key outline:** (1) TS 33.501. (2) Home UDM. (3) Unlinkability / metadata privacy / anonymity (any one). (4) Provisioning/personalisation correctness (audited weakest link). (5) As stated with grades. (6) Key-identity verification record; scheme/null policy statement; conformance summary; path inventory extract; GUTI lifetime distribution report.

## 20. Summary

SUCI research is the study of a strong architectural claim under a weak-realisation burden: permanent disclosure is blocked on correct SA paths (standardised), while linkability, path bypass, home custody, and device variance are the graded residuals (implementation-dependent). The six-element gate converts any SUCI privacy claim into an auditable set of artefacts, and the per-class residual matrix keeps the statement honest for every observer class. Lesson 04 now generalises this discipline into a full privacy impact assessment method for cellular research.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
2. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
3. 3GPP TS 23.003, *Numbering, addressing and identification* - https://www.3gpp.org/ftp/Specs/html-info/23003.htm
4. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23501.htm
5. 3GPP TS 33.310, *NDS; Authentication Framework (AF)* (PKI context) - https://www.3gpp.org/ftp/Specs/html-info/33310.htm

**Research context**

6. SUCI implementation, scheme-linkability, and provisioning research is reviewed with full, verified citations in Module 15 (Lesson 04) and Module 14. No scheme-specific linkage claim is asserted here.

---
