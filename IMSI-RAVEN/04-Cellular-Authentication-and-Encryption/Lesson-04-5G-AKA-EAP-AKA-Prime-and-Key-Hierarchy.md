# Lesson 04: 5G AKA, EAP-AKA′, and the Key Hierarchy

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe 5G AKA conceptually: SUCI-based initiation, AUSF/UDM-centered vector generation, home-computed expected response confirmation (HXRES-class concept at role level), and serving-network key derivation.
2. Explain the 5G key hierarchy at role level: home anchor → serving-network keys → NAS (AMF) and AS (gNodeB) contexts, with separation and freshness properties named but no values.
3. Compare 5G AKA with EPS-AKA on home control, visited-network authority, and failure semantics; and describe EAP-AKA′ as the alternative framework with its property differences.
4. Analyse how SUCI binding interacts with AKA: concealed-identity initiation, home-only resolution, and what that does to false-cell ceilings (nothing to verify, nothing resolvable).
5. Map 5G AKA to documented research findings (home-confirmation value, SUCI implementation notes, downgrade/interworking paths) with evidence grades.
6. Grade 5G authentication claims precisely (mutual vs. home-confirmed vs. presentation-protected vs. unlinkable).

## 2. Introduction

5G AKA closes the last GSM/UMTS/LTE lineage gap in authentication *direction*: the home network not only provides vectors but confirms the outcome, so a visited or false serving network cannot unilaterally declare success. Combined with SUCI (Module 02 Lesson 04), 5G authentication is the first generation in which both the presented identity and the authentication exchange are anchored at home by design.

This lesson explains that architecture and its EAP-AKA′ alternative at property level, then states honestly what it does not fix (linkage, metadata, path-set fallback). Lessons 05–06 follow with vector/failure handling and cross-generation ciphering/integrity comparison.

## 3. Technical Background

### 3.1 5G AKA actors and flow (conceptual)

Participants: UE/USIM, gNodeB (AS), AMF (NAS serving peer), AUSF (home authentication server), UDM (home data/credential authority). Conceptual sequence:

1. AMF receives registration initiation carrying SUCI (no accepted 5G-GUTI) or 5G-GUTI.
2. AMF selects AUSF; AUSF requests authentication material via UDM (home).
3. UDM generates vector material from home credentials; expected response and confirmation material derived home-side.
4. AMF presents challenge to UE; USIM verifies and responds (in-module, as UMTS/LTE).
5. AMF computes its serving-side comparison quantity and forwards the outcome material to AUSF; AUSF verifies against home-computed expectations (the home-confirmation step).
6. On success, keys are derived for the serving hierarchy; NAS security (AMF) and AS security (gNodeB) activate per procedures.

Property reading: step 5 is the architectural delta over EPS-AKA (serving verified locally against delivered vectors). The home remains authoritative even when the serving network is malicious or false.

### 3.2 EAP-AKA′ alternative

Where the UE and network deploy EAP-AKA′ (Extensible Authentication Protocol method for AKA), authentication runs inside the EAP framework (UE↔AUSF), with serving-network identity included in the exchange and the AUSF as EAP server. Property-level differences relevant here: a framework-generic carrier for the same USIM AKA core; explicit serving-network naming in the authenticated exchange; and key-export semantics for the serving network. Both 5G AKA and EAP-AKA′ share the home-anchored verification property. Choice is deployment policy; the course treats both by role, not by message detail.

### 3.3 Key hierarchy (role level)

Home root material → home authentication output → serving-network anchor keys (AMF-held, split by purpose) → NAS keys (AMF↔UE: integrity, ciphering) and AS keys delivered to gNodeB → RRC/user-plane contexts. Freshness/derivation properties (separation by purpose, handover freshness) are referenced by role. The hierarchy's security reading is the custody-arrow structure of Module 04 Lesson 03 extended one generation: more derivations, same question (who can reach which arrow, with what protection).

### 3.4 SUCI binding

In SA initial registration, AKA initiation is bound to a concealed identity resolved only at home (§3.1 step 2–3). A false gNodeB faces: no resolvable counterparty, no home path, no confirmation material it can produce. Authentication claims against it therefore terminate architecturally (Module 03 P4 wall) while, upstream, the presentation yields no permanent identity (SUCI wall). The two walls are separate mechanisms that happen to stack in SA.

## 4. Architecture and Internal Working

### 4.1 Registration sequence at property level

1. UE camps (claims premise, TS 38.304) and sends registration with SUCI or 5G-GUTI.
2. AMF/SEPP-mediated home interaction (roaming) or direct home interaction (non-roaming) starts AUSF/UDM authentication.
3. Challenge/response runs (USIM verification gate as ever).
4. Home confirmation completes; serving keys derive; NAS SMC and AS SMC activate contexts (AMF/gNodeB termination, mirroring EPS split).
5. Registration accept with fresh 5G-GUTI; routine lifecycle (Module 02 Lesson 03) takes over.

The identity step (1) is concealed rather than cleartext; the authentication step (3–4) is home-confirmed; the context steps (4–5) retain the EPS custody-arrow structure.

### 4.2 Visited-network authority comparison (EPS vs. 5GS)

| Property | EPS-AKA | 5G AKA |
| --- | --- | --- |
| Vector source | HSS → MME | UDM → AUSF → AMF (mediated) |
| Serving-side verdict | MME compares response locally | AMF compares serving quantity; AUSF confirms against home expectation |
| Malicious visited network can assert success alone? | Yes (local verdict) | No (home confirmation) |
| Identity at initiation | IMSI conditions (pre-SUCI) | SUCI (concealed) where SA |
| UE proof | Mutual AKA | Mutual AKA (same USIM core) |

### 4.3 Failure semantics (preview Lesson 05)

Response mismatch, MAC failure, and sequence failure yield reject/resync paths; the home-confirmation design changes *who* observes inconsistency (serving quantity mismatch vs. home-side confirmation failure) and therefore the telemetry and policy levers (rejection, new vectors, attachment refusal). Formal treatment next lesson.

### 4.4 SEPP interconnection note (roaming)

Inter-PLMN SBI signalling is mediated by Security Edge Protection Proxies in later-release roaming architectures (Module 14 detail). For this lesson: home confirmation and SUCI resolution remain home-side even across TB-5; SEPP protects the transport/authorisation layer of that crossing.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
    participant UE as UE + USIM
    participant gNB as gNodeB
    participant AMF as AMF (serving)
    participant AUSF as AUSF (home)
    participant UDM as UDM (home)
    UE->>gNB: Registration request (SUCI or 5G-GUTI)
    gNB->>AMF: N2 relay
    AMF->>AUSF: Authentication service request
    AUSF->>UDM: Request material
    UDM-->>AUSF: Vector material (home-derived expectations)
    AUSF-->>AMF: Challenge material
    AMF->>UE: Challenge
    UE-->>AMF: Response (USIM verified)
    AMF->>AUSF: Serving comparison quantity
    AUSF->>AUSF: Confirm against home expectation
    AUSF-->>AMF: Confirmation + serving keys
    AMF->>UE: NAS SMC
    AMF->>gNB: AS key delivery
    gNB->>UE: AS SMC
    AMF->>UE: Registration accept + 5G-GUTI
```

*Figure 1 — 5G AKA with home confirmation (conceptual). The AUSF confirmation is the delta over EPS.*

```mermaid
flowchart TB
    ROOT["Home root material"]
    OUT["Home authentication output"]
    SERV["Serving anchor keys (AMF-held)"]
    NAS["NAS keys (AMF↔UE)"]
    AS["AS keys (gNodeB↔UE)"]
    ROOT --> OUT --> SERV
    SERV --> NAS
    SERV --> AS
    NOTE["Same custody-arrow question as EPS;<br/>one more generation of derivation"]
    AS ~~~ NOTE
```

*Figure 2 — Key hierarchy by role (no values). Custody arrows are the infrastructure-lane auditing surface.*

## 6. Cellular Technologies Involved

- **NR RAN:** gNodeB AS termination, N2/N3 to 5GC (TS 38.300/38.401 lineages; TS 38.413 NGAP).
- **5GC:** AMF (NAS), AUSF/UDM (home authentication), SMF/UPF (session plane, identity-light), NRF (discovery trust).
- **USIM:** in-module AKA core + SUCI inputs (TS 31.102).
- **NAS Stage-3:** TS 24.501 (registration, authentication, security modes, 5G-GUTI).
- **Security architecture:** TS 33.501.
- **Interworking:** N26-class EPS↔5GS transitions; NSA anchoring (EPS column dominates).
- **Roaming:** SEPP-mediated SBI (later releases), home retention of SUCI resolution.

## 7. Protocols and Interfaces

| Interface | Security content (research level) | Boundary |
| --- | --- | --- |
| N1 NAS (over Uu) | SUCI/5G-GUTI presentation; AKA exchange; security modes | TB-1 |
| N2 (NGAP/SCTP) | NAS relay; AS key delivery | TB-3 |
| Nausf / Nudm (SBI over TLS) | Home confirmation; vector material | TB-4 |
| Nudr | SUPI record lookup post-resolution | TB-4 home |
| N12 / N8 / N13-class roles | Serving↔home authentication interactions | TB-4/TB-5 |
| N26 / S1 interworking | Context translation EPS↔5GS | TB-4 custody |

Module 06 covers protocol-level analysis; Module 14 deployment realisation (SEPP, SBI authorisation, SUCI key lifecycle).

## 8. Authentication and Security Mechanisms

| Property | 5G AKA provision | Note |
| --- | --- | --- |
| Network→UE proof | Yes (USIM token verification) | As UMTS/LTE |
| Home confirmation of outcome | **Yes** (AUSF verifies AMF quantity) | Delta over EPS |
| Still vulnerable to a malicious *home*? | Out of scope: home is the root of trust | Custody governs (D/E lane) |
| NAS integrity/ciphering | Yes (AMF context) | As EPS split |
| AS integrity/ciphering | Yes (gNodeB context) | As EPS split |
| Presentation protection at initiation | **Yes, where SUCI** (SA paths) | Provisioning-conditional |
| Unlinkability | **No** (presentations/metadata; 5G-GUTI lifecycle governs) | Module 09 |
| Fallback/episode reversion | **Yes** (NSA/EPS/legacy paths) | Path-set discipline |

The row structure is the grading vocabulary: 5G authentication = mutual + home-confirmed; presentation = SUCI-conditional; linkability = lifecycle; episode scope = path-dependent. One sentence per row, never merged into adjectives.

## 9. Attack Surface Analysis

1. **NA-1 Presentation surface (SA):** SUCI concealment (provisioning-conditional; ID-3 register). Legacy/NSA columns retain Lesson 02/03 rows.
2. **NA-2 Home-confirmation bypass (implementation):** defects in AUSF confirmation enforcement or serving-quantity handling would be device/vendor-class findings, not generation properties. No constructions taught.
3. **NA-3 Key-hierarchy custody (TB-3/TB-4):** serving anchor keys, AS delivery, SBI/home stores. C/D/E lanes.
4. **NA-4 Failure-path surface:** reject/resync policy, re-identification triggers, storm signatures (Lesson 05).
5. **NA-5 Framework choice surface:** 5G AKA vs. EAP-AKA′ deployment semantics; SBI authorisation/NRF discovery governance.
6. **NA-6 Interworking reversion:** EPS/legacy episodes reverting context and presentation rows.

## 10. Threat Model

- **Adversary B (false gNodeB):** camping premise; P3 concealed (SA); P4 blocked with home confirmation. Objectives: O-1 blocked (correct SA), O-2/O-3/O-5 graded, O-6 via interworking paths only. Ceiling statement: Module 03 M-SA model.
- **Adversary A (passive):** SUCI-form presentations + metadata/linkage; bounded by 5G-GUTI lifecycle.
- **Adversary C:** key-hierarchy custody arrows (NA-3); separate lane.
- **Adversaries D/E:** AUSF/UDM/UDR and SBI discovery stores; home-concentration risk (Module 02 Lesson 04) governed here.
- **Adversary F:** UE-side USIM/ME handling variance (NA-2 class).
- **Defender assumptions:** SA anchoring for claimed population; SUCI provisioning artefacts; SEPP/SBI policy current in roaming; failure-path policy reviewed; interworking path set inventoried.

## 11. Documented Vulnerabilities and Research

- **Standardised capability:** 5G AKA home confirmation and SUCI (TS 33.501; TS 24.501; TS 23.501). Grade: standardised.
- **Analysis literature:** 5G AKA protocol analyses (including formal-verification studies in peer-reviewed venues) examining home-confirmation value and residual properties (e.g., linkability of repeated registrations, signalling privacy); EAP-AKA′ framework analyses. Grade: peer-reviewed property findings; no attack construction reproduced here.
- **SUCI deployment research:** provisioning/scheme/downgrade considerations (Module 02 Lesson 04 record; Module 14 detail).
- **Downgrade/interworking composition:** SA protections routed around via EPS/legacy paths where configured (Module 05 record).
- **Negative record:** no consensus unanchored success against home-confirmed 5G AKA on correct SA paths; linkability residuals reported as measurements, not as AKA breaks.
- **Implementation classes:** AUSF/AMF enforcement and USIM/ME handling variance per class (implementation-dependent).

## 12. Offensive Security Research Perspective

Analytical method only:

1. **Row-by-row grading:** for any claim, fill the §8 table; merge attempted rows are rejected.
2. **Custody mapping:** extend the four-arrow model to 5G custody points with owners (infra lane).
3. **Framework-aware reading:** distinguish 5G AKA vs. EAP-AKA′ deployments before citing analysis; the property sets overlap but the exchange context differs.
4. **Path enumeration:** classify SA vs. NSA vs. interworking episodes for the population under study before any privacy sentence.

## 13. Defensive Security Analysis

- **SA presentation:** SUCI provisioning assurance + scheme/null policy review (home UDM owners).
- **Home confirmation integrity:** AUSF/AMF configuration audits; SBI authorisation and NRF governance (platform owners).
- **Custody:** vector and key-store governance across the hierarchy arrows; SEPP policy in roaming.
- **Failure paths:** reject/resync baselines and re-identification-policy review (next lesson).
- **Interworking:** path inventory, per-episode labelling, sunset progression.
- **Device scope:** conformance-evidence scoping for UE-side claims.

## 14. Detection and Mitigation

- **Signals:** authentication-failure clusters (home-confirmation mismatches as a distinct class), resync anomalies, SUCI resolution-failure rates by batch, SBI authorisation denials, downgrade-traversal volumes.
- **Limits:** conformant SA false-cell episodes remain quiet; linkage occurs at temporary/metadata layer without authentication anomalies. Detection is residual, corroborated; prevention (SUCI correctness, lifecycle discipline, path closure) leads.
- **Mitigation order:** SA/path closure → provisioning/scheme assurance → custody/SBI governance → failure-path policy → corroborated detection.

## 15. Research Exercise

Using TS 33.501/TS 24.501 property statements and §8:

1. Complete the EPS→5G AKA delta table (vector source, verdict authority, confirmation, identity at initiation, key hierarchy roles, failure semantics) with citation families.
2. Draw the 5G registration timeline (synthetic) and mark: SUCI presentation, home interaction, confirmation, NAS SMC, AS SMC, GUTI. For a false gNodeB, mark termination point and expected absent records.
3. Rewrite three claims: (a) "Home confirmation stops tracking"; (b) "SUCI + home AKA = anonymity"; (c) "EAP-AKA′ is a different security level". Grade each row-wise.
4. Draft the SUCI provisioning + scheme policy audit questions for fictional Operator Fictional-01 (artefacts, no procedures).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic SUPI `000000000000000`, illustrative only). No key values appear.

### Scenario A — Home-confirmed success (fictional, compliant)

SA registration: SUCI presented, UDM resolves home-side, USIM verifies, AMF quantity confirmed by AUSF, contexts activate, 5G-GUTI issued. Observers learn nothing permanent; a malicious visited network could not have asserted success alone. **Lesson:** the two home anchors (resolution, confirmation) operate at different steps.

### Scenario B — Confirmation-mismatch telemetry (fictional)

A fictional home-confirmation mismatch cluster appears after a maintenance window. Correlation shows fictional provisioning drift in a serving cluster (not attack); remediation: configuration rollback + baseline update. **Lesson:** mismatch signals require custody/ops correlation before attribution (Lesson 05 discipline).

### Scenario C — Interworking episode (fictional)

Same subscriber moves into an EPS episode (fictional N26 deployment): presentation and vectors revert to LTE rows for the episode. Report grades per episode. **Lesson:** 5G AKA protections are episode-scoped.

### Scenario D — EAP-AKA′ deployment note (fictional)

A fictional deployment uses EAP-AKA′; analyst keeps §8 rows (verified against framework-context literature) and avoids cross-framework message citations. **Lesson:** framework-aware reading prevents citation errors.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| 5G AKA | Home-anchored AKA with home confirmation (TS 33.501 family) |
| AUSF | Home authentication server function |
| EAP-AKA′ | EAP-framework AKA method alternative |
| Home confirmation | AUSF verification of serving-computed quantity against home expectation |
| HXRES-class quantity | Serving-side comparison value (role name only) |
| KAUSF / KSEAF-class | Intermediate key roles in the serving hierarchy (names only, no values) |
| SUCI binding | Concealed-identity initiation resolved only at home |
| UDM | Home credential/data authority |

## 18. Technical Interview Questions

1. What exactly does home confirmation add over EPS local verdicts? Which adversary property changes?
2. Draw the 5G key hierarchy by role. Where are the custody arrows for infra-lane auditing?
3. 5G AKA vs. EAP-AKA′: same core, different carrier — state two property-level differences and one shared guarantee.
4. How does SUCI binding interact with the P4 wall for a false gNodeB?
5. Grade "SUCI + 5G AKA makes subscribers anonymous". Which §8 row fails?
6. Where can a 5G-capable subscriber still meet LTE/GSM presentation rows? Name three path families.
7. Why is home concentration both SUCI's strength and a TB-4 governance duty?

## 19. Knowledge Assessment

**Short answers:**

1. Which home function confirms authentication outcomes in 5G AKA?
2. Which TS family specifies 5G security architecture and AKA procedures?
3. What does the USIM verify before responding (as in UMTS/LTE)?
4. In NSA, which AKA applies?

**Applied:**

5. Classify: (a) SUCI-only presentation with confirmation success; (b) SBI certificate misconfiguration; (c) GSM fallback voice episode.
6. Complete Exercise 2's absent-record expectations for the false-gNodeB window.

**Answer-key outline:** (1) AUSF. (2) TS 33.501. (3) Token/sequence freshness (mutual verification gate). (4) EPS-AKA. (5) (a) TB-1 concealed, standardised; (b) TB-4 platform, implementation-dependent (D/E lane); (c) interworking episode, legacy rows. (6) Absent: home confirmation success for the false cell, contexts at it, paging/handover records, S1/NG associations (timed absence with completeness argument).

## 20. Summary

5G AKA completes the authentication lineage: USIM-side mutual verification (UMTS), layered NAS/AS contexts (EPS), and now home confirmation of outcomes (5G), paired with SUCI presentation concealment and home-only resolution. It is the first generation with both identity and exchange anchored at home. It is not anonymity: linkability, metadata, temporary-identity lifecycle, and path-set reversion remain separate, graded properties. EAP-AKA′ shares the core in an alternate framework. Lesson 05 now formalises vector handling, failure semantics, and downgrade risks across all four generations.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (5G AKA, SUPI/SUCI, key hierarchy) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
2. 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS); Stage 3* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
3. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* (AUSF/UDM/NRF placement, SBI) — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
4. 3GPP TS 23.502, *Procedures for the 5G System (5GS)* (authentication procedures) — https://www.3gpp.org/ftp/Specs/html-info/23502.htm
5. 3GPP TS 31.102, *Characteristics of the USIM application* — https://www.3gpp.org/ftp/Specs/html-info/31102.htm
6. 3GPP TS 33.102, *3G security; Security architecture* (AKA lineage) — https://www.3gpp.org/ftp/Specs/html-info/33102.htm

**Research context**

7. 5G AKA formal analyses, SUCI implementation studies, and downgrade-composition research are reviewed with full, verified citations in Modules 05, 14, and 15 (Lesson 04). No prevalence claim about any commercial network is made in this lesson.

---
