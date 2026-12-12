# Lesson 06: LTE Limitations and 5G Improvements — An Evidence-Graded Comparison

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Compare LTE and 5G SA across the rogue-base-station-relevant properties: presentation protection, authentication home control, context separation, interworking exposure, and implementation residuals.
2. Attach an evidence grade (standardised / implementation-dependent / experimentally demonstrated / documented incident / hypothetical) to each comparison row and defend it.
3. State the ceiling structure per generation (M-LTE vs. M-SA models) and the path-set conditions under which 5G improvements do or do not reach a population.
4. Reproduce the module's consolidated comparison table and use it as the normative reference for later modules (08, 10, 15).
5. Evaluate contrasting claims ("5G fixed IMSI catchers" / "5G changed nothing") symmetrically against the same table.
6. Summarise Module 05's synthesis: what rogue-base-station security established, and what it deliberately excluded.

## 2. Introduction

Module 05 built the rogue-base-station vocabulary: taxonomy (L/R/Relay/C-LegitComp/T-Eq), belief models (B-1…B-5), downgrade senses (D-1…D-3) and conjuncts (K1…K3), selection structure (N-classes), and RAN/fallback assurance chains (LDC, RA surfaces). This closing lesson performs the consolidation the module promised: a single LTE-vs-5G comparison where every row carries its evidence grade and its residual condition.

The purpose is not a verdict but a reference instrument. Later case studies (Module 15) and detection work (Module 10) will cite rows of this table by number.

## 3. Technical Background

### 3.1 Grading vocabulary (recap)

- **S** standardised: property of current specifications (cite TS family).
- **I** implementation-dependent: varies by deployment/device; requires artefacts.
- **X** experimentally demonstrated: published, reproducible under stated conditions.
- **D** documented incident class: public record attesting the class.
- **H** hypothetical/theoretical: plausible, unverified; never presented as confirmed.

### 3.2 Method for comparison rows

Each row: property | LTE provision | 5G SA provision | grade(s) | residual condition | owner. Grades attach to *provisions*, not to estates. Estate conclusions require path-set instantiation (Module 01 Lesson 08 flow).

## 4. Architecture and Internal Working

### 4.1 Normative comparison table (Module 05 reference)

| # | Property | LTE/EPS | 5G SA | Grade | Residual condition | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Permanent-identity presentation at bootstrap | IMSI cleartext under specified initial-attach conditions | SUCI concealment; home-only resolution | S (both); X (LTE lab elicitation); I (SA field provisioning) | SA: provisioning/scheme correctness; LTE: context/policy; both: path admission | Serving policy; home provisioning |
| 2 | Network authentication directionality | Mutual (USIM token) | Mutual + home confirmation | S | Serving-side enforcement; interworking reversion | Core ops |
| 3 | Signalling integrity/contexts | NAS + AS split | NAS + AS split (AMF/gNB) | S | Profile realisation; platform custody | RAN/core ops |
| 4 | Broadcast authenticity for selection | None | None | S | Cannot be fixed at TB-1 | Radio planning (manage) |
| 5 | Pre-AKA identity-request driver | MME policy/context | AMF policy/context; SUCI limits value | S (conditions); I (frequency) | Request restraint; GUTI discipline | Serving core |
| 6 | Temporary-identity privacy | GUTI lifecycle; paging failures documented | 5G-GUTI lifecycle; same failure classes by design | I + X (measured deployments) | Realloc/paging discipline | Serving core |
| 7 | Fallback/interworking exposure | CSFB heritage; GSM admission | N26/NSA/legacy paths | S (mechanisms); I (reach) | K1–K3 audits; sunset | Planning; voice architecture |
| 8 | False-cell ceiling against permanent ID | Conditional at P3; (iv) blocked | Blocked at P3 (SA); (iv) blocked | S | Path set composition | Multi-owner |
| 9 | Negotiation policy | NAS/AS allow-lists | Same | I | Null/legacy acceptance | Algorithm policy; device |
| 10 | RAN/transport assurance | Profiles/segmentation | Profiles/segmentation/SBI/SEPP | I | Certificates; discovery authorisation | RAN/core/platform |
| 11 | Device/implementation residuals | Modem classes | Modem/USIM classes | I | Conformance evidence scope | Procurement |
| 12 | Infrastructure compromise path (C/D/E) | Yes | Yes (larger virtualised surface) | D + I | Platform/SBI governance | SOC/infrastructure |

*Table 1 — Reference comparison with grades. Rows 1, 6, 7 carry the "improved in 5G" sentences that are fully supported; row 2 is a 5G strengthening; rows 4 and 5-limits are unchanged; rows 9–12 are deployment-dependent in both generations.*

### 4.2 Symmetric claim evaluation

- **"5G fixed IMSI catchers"**: supported only for row 8 (SA paths) under row-1 conditions; refuted as an estate-wide statement by rows 6, 7 and path sets.
- **"5G changed nothing"**: refuted by rows 1, 2, 8 (SUCI, home confirmation, P3-SA ceiling) which are real, specified changes; supported only where rows 9–12 (implementation/governance) dominate, which is a path-set condition, not a generation verdict.

Both claims are graded false-or-conditional by the same table, which is the table's point.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph IMPROVED["5G SA improves (rows 1,2,8)"]
        direction TB
        I1["SUCI presentation concealment"]
        I2["Home confirmation"]
        I3["P3 permanent-identity ceiling"]
    end
    subgraph UNCHANGED["Unchanged (rows 4,5-limit)"]
        direction TB
        U1["Broadcast unauthenticated for selection"]
        U2["Pre-AKA request ordering persists"]
    end
    subgraph DEPENDENT["Deployment-dependent (rows 6,7,9-12)"]
        direction TB
        D1["Temporary lifecycle"]
        D2["Fallback reach"]
        D3["Negotiation policy"]
        D4["Transport/platform/SBI"]
        D5["Device classes"]
    end
    IMPROVED ~~~ UNCHANGED ~~~ DEPENDENT
```

*Figure 1 — Three bands of the comparison: genuinely improved, genuinely unchanged, and deployment-dependent. Only the middle band justifies absolute statements; the third forbids them.*

```mermaid
flowchart TB
    CLAIM["Generation claim (any direction)"]
    ROW{"Which table row?"}
    GRADE{"Which grade(s)?"}
    PATH{"Which path set / population?"}
    OUT["Per-population statement<br/>or return ungraded"]
    CLAIM --> ROW --> GRADE --> PATH --> OUT
```

*Figure 2 — Citation discipline: every use of Table 1 names row, grade, and population.*

## 6. Cellular Technologies Involved

- LTE/EPS and 5G SA/NSA regimes (rows' subjects), with GSM/UMTS columns implicitly via path-set rows.
- USIM/SEAF-related AKA mechanisms (rows 1–2), contexts (row 3), selection (rows 4–5), lifecycle (row 6), interworking (row 7), and infrastructure (rows 9–12).

## 7. Protocols and Interfaces

Citations per row group (property level): TS 33.401/TS 33.501 (rows 1–3, 8); TS 36.304/TS 38.304/TS 23.122 (rows 4–5); NAS Stage-3 TS 24.301/TS 24.501 (rows 1, 5–6); TS 23.272/TS 23.501 (row 7); S1AP/NGAP TS 36.413/TS 38.413 (rows 3, 10). Module 06 supplies protocol-level detail for each.

## 8. Authentication and Security Mechanisms

Rows 1–3 and 8 are AKA/context mechanisms (Module 04 synthesis). Rows 4–5 are selection-ordering limits outside AKA entirely. Rows 6–7 are lifecycle and interworking properties. Rows 9–12 are realisation/governance. The mechanism-to-limit mapping is exactly why "5G is more secure" needs a row: the module's evidence discipline in one sentence.

## 9. Attack Surface Analysis

Row-linked surfaces: IM-1/IM-2/IM-3 (rows 1–2, 8); BC-1/BC-2 (rows 4–5); ID-2/FV-1 (row 6); DG-1…DG-3 (row 7); SM-2 (row 9); RA-1…RA-3 (row 10); RA-6 (row 11); IM-6/LA-2 (row 12). The register therefore spans Modules 02–05 and is the course-wide index for later modules.

## 10. Threat Model

- **Per-model instantiation:** M-LTE (row 1 conditional, row 8 (iv) blocked), M-SA (rows 1, 8 blocked on correct paths), M-COMP (union by path). 
- **Adversary mapping:** B → rows 1, 4–5, 7–8; C/D/E → rows 3, 10, 12; F → rows 9, 11; A → row 6 (+1 passive).
- **Assumptions under test:** row residuals per population (provisioning, admission, lifecycle, transport, device classes, platform governance).
- **Excluded:** any claim that high grades in one row transfer to another (no laundering), and any estate adjective (Module 01 Lesson 08).

## 11. Documented Vulnerabilities and Research

Table 1 *is* the graded record at provision level. Its supporting literature tiers:

- **Specification tier (S rows):** TS families cited in §7.
- **Demonstration tier (X entries):** LTE false-cell lab research; measurement studies for lifecycle rows (Module 15, Lessons 03–04).
- **Incident tier (D rows):** documented infrastructure-compromise and interconnection-abuse classes (Module 15, Lesson 06).
- **Implementation tier (I rows):** per-deployment audit findings throughout the course.
- **Negative record:** rows 4 and 5-limits unchanged; no consensus unanchored (ii)-permanent vs. correct SA; no consensus downgrade-breaks-AKA.

## 12. Offensive Security Research Perspective

Analytical use: row citation discipline (§5 Figure 2). For any claim: name the row, the grade, the population/path, and the residual condition; state the mechanism sentence without merging rows. This is the same rule applied in reverse to adversarial narratives: "5G broke instantly" and "5G is invulnerable" both fail row-wise on rows 1, 5, 6, 7.

## 13. Defensive Security Analysis

- **Row-driven remediation:** row 1 → provisioning/SUCI + context policy; row 2 → enforcement audits; rows 4–5 → steering/plan/presentation restraint; row 6 → lifecycle programme; row 7 → K1–K3 audits/sunset/IMS; rows 9–12 → policy/platform/device/procurement governance.
- **No cross-row credit:** a row-10 audit does not close row 1; a row-1 SUCI audit does not close row 10.
- **Retest:** per-row artefacts (§4.1 owners).

## 14. Detection and Mitigation

- Detection per row-linked surface (Module 10) with confounders.
- Mitigation order per Module 01: presentation/path rows (1, 5, 7) before lifecycle (6) before infrastructure/governance (9–12) for *identity* objectives; infrastructure rows assessed independently for C/D/E.
- Communication: per-population residual statement (Module 03 Lesson 08 union-brace form), citing table rows.

## 15. Research Exercise

1. Reproduce Table 1 from specifications and prior lessons with citations per cell-group; mark each row's residual owner.
2. Grade five claims against rows (one sentence + row citation each): (a) "LTE is as private as SA"; (b) "SA protects against everything rows 1–12"; (c) "paging issues are 5G-independent by design"; (d) "Open RAN creates new false-cell powers"; (e) "GSM fallback is hypothetical".
3. Write the two-paragraph symmetric evaluation of the two headline claims (Exercise §4.2) independently, then reconcile.
4. Module 05 synthesis sheet (≤400 words): five established facts, three open implementation questions, two explicitly excluded topics (with modules where they live).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Row-wise estate statement (fictional)

SA handsets: row 1 blocked as specified (provisioning verified), row 6 lifecycle-graded, rows 4–5 unchanged. NSA district: rows 1, 8 at EPS values. GSM fleet: row 7 reach with row 1 GSM rows. **Lesson:** three populations, one table, no merged sentence.

### Scenario B — Symmetric claim correction (fictional review)

Two drafts: "5G ended IMSI catchers" and "5G is marketing only". Both corrected against rows 1, 2, 8 (real changes) and rows 6, 7, 9–12 (deployment-dependent). **Lesson:** symmetry is a quality test.

### Scenario C — Cross-row credit caught (fictional audit)

A report credits an SBI-governance closure (row 10) with resolving a bootstrap-presentation finding (row 1). Returned: no cross-row credit. **Lesson:** row discipline in practice.

### Scenario D — Citation practice (fictional learner output)

A learner cites Table 1 rows 1 and 6 while stating a per-population conclusion on SA privacy; a cross-check shows the sentence names population and residual conditions. Accepted. **Lesson:** the table is used, not paraphrased.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Cross-row credit | Improper transfer of assurance between properties (prohibited) |
| D/S/X/I grades | Documented incident / standardised / demonstrated / implementation-dependent |
| M-LTE / M-SA / M-COMP | Model instantiation per path set |
| Residual condition | Deployed-state qualifier on a row's provision |
| Row citation | Naming table row + grade + population when using the comparison |

## 18. Technical Interview Questions

1. Which rows show genuine 5G improvements, and which show none? Cite grades.
2. Why is "LTE vs. 5G" an incomplete axis without path sets and populations?
3. How do rows 6–7 prevent estate-wide privacy verdicts even in SA deployments?
4. Which row is the only one directly governing false-cell permanent-identity elicitation, and what is its residual?
5. Why are rows 9–12 graded implementation-dependent in both generations rather than improving or degrading?
6. Evaluate both headline claims symmetrically.
7. Summarise Module 05 in five established facts and two exclusions.

## 19. Knowledge Assessment

**Short answers:**

1. Which row carries the SUCCESS of 5G presentation protection?
2. Which rows are unchanged across generations?
3. Which rows belong to infrastructure lanes?
4. What must every Table 1 citation include?

**Applied:**

5. Grade Exercise 2 claims (a)–(e) with row citations.
6. Write the 400-word synthesis sheet for Exercise 4.

**Answer-key outline:** (1) Row 1 (with row 8 ceiling). (2) Rows 4–5. (3) Rows 10, 12. (4) Row, grade, population/path, residual. (5) (a) refuted rows 1, 8 SA-scoped; (b) refuted by rows 6–7 etc.; (c) supported rows 6 (I+X) across generations; (d) refuted as false-cell power; rows 10/12 surface; (e) refuted rows 7 (S mechanisms + I reach). (6) Per §4 and §12-13 standards.

## 20. Summary

Module 05 established: a five-category base-station taxonomy with evidence-ordered classification; a belief inventory separating apparent from genuine impersonation; downgrade as a three-sense, three-conjunct, configuration-owned composition; selection manipulation as input-divergence graded by landing class and presentation conjunct; and RAN/fallback assurance as an orthogonal control family. Table 1 consolidates LTE-vs-5G provisions with grades and residuals: real improvements in presentation concealment, home confirmation, and SA false-cell ceiling; unchanged broadcast/ordering limits; deployment-dependent lifecycle, interworking, negotiation, transport, device, and platform rows. Module 06 now turns to protocol security proper: the messages, fields, and implementation weaknesses behind these rows.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.102, *3G security; Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
2. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* — https://www.3gpp.org/ftp/Specs/html-info/23122.htm
5. 3GPP TS 36.304, *UE procedures in idle mode* — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
6. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
7. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
8. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

9. The primary literature behind each graded row (LTE false-cell studies, paging/linkage measurements, downgrade-composition research, SUBI/SEPP deployment analyses, infrastructure incident records) is reviewed with full, verified citations in Modules 08, 10, 11, 14, and 15. No prevalence claim beyond studied deployments is asserted here.

---
