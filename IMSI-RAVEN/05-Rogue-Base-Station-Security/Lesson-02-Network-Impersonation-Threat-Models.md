# Lesson 02: Network Impersonation Threat Models

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define impersonation precisely: which claim is asserted, to whom, with what verification gap, and what resources the adversary must (and must not) possess per generation.
2. Distinguish claim-spaces: operator/PLMN identity, cell identity, network-authentication tokens, and subscriber-facing services; state which are impersonable and which are not, per regime.
3. Construct generation-specific impersonation models (GSM, UMTS, LTE, 5G SA, 5G NSA) with prerequisites expressed as conditions, ceilings, and observable evidence.
4. Explain downgrade composition as impersonation-by-proxy (the UE believes it is in a weaker legitimate regime) with its three-conjunct logic.
5. Evaluate impersonation claims in the literature for what was actually achieved (i–iv), and grade them.
6. State the defensive levers by claim-space (concealment, confirmation, admission, lifecycle) and why none restores broadcast authenticity.

## 2. Introduction

Impersonation is the conceptual heart of rogue-base-station security: a UE believes it is speaking with its operator's network while a different party occupies the responding position. The belief is not irrational. It is the rational consequence of protocol design in which discovery precedes proof and, in early generations, network proof did not exist at all. Threat modelling impersonation means specifying exactly which of the UE's beliefs the adversary can satisfy and which it cannot, generation by generation.

This lesson builds those models on the Module 03/04 vocabulary (achievements i–iv; trust rows T-1…T-7; AKA walls) and the Lesson 01 taxonomy (R/Relay vs. C-LegitComp vs. T-Eq).

## 3. Technical Background

### 3.1 Belief inventory (what a UE might trust)

- **B-1 Broadcast plausibility:** the cell's claimed PLMN/area/parameters look like a network. (No authenticity mechanism in any generation; T-1.)
- **B-2 Peer entitlement:** the responder may legitimately ask for identities. (Pre-AKA: no verification; T-2.)
- **B-3 Network authenticity:** the responder is the claimed network. (Post-token verification 3G+; home-confirmed 5G; T-3 history.)
- **B-4 Session protection:** the channel is ciphered/integrity-protected. (Post-activation; hop-scoped.)
- **B-5 Service continuity:** voice/data services behave normally. (Interworking/fallback paths.)

Impersonation models differ exactly in which B-items the adversary can make *appear* true and which it can make *actually* true.

### 3.2 Falsifiability clause

Every impersonation claim in this course must be falsifiable: it names the evidence that would show the UE was (or was not) speaking to a legitimate anchored network in the episode (core records, plan data, conduct telemetry). Claims lacking a falsifier are narratives; the LTE research record is credible precisely because its claims were falsifiable and falsified under stated conditions.

## 4. Architecture and Internal Working

### 4.1 Generation models (summary matrix)

| Model | B-1 (plausibility) | B-2 (entitlement) | B-3 (authenticity) | B-4 (session) | B-5 (continuity) | Ceiling |
| --- | --- | --- | --- | --- | --- | --- |
| GSM | Apparent | Apparent (no verification) | **No mechanism exists** | Optional/class-dependent after one-way auth | Legacy services reachable | M-GSM |
| UMTS | Apparent | Apparent pre-AKA | Verified post-AKA (token) | Integrity post-activation | Fallback paths | M-LTE-analogue |
| LTE | Apparent | Apparent pre-AKA | Verified post-AKA | NAS/AS post-activation | CSFB heritage | M-LTE |
| 5G SA | Apparent | Concealed (SUCI) | Verified + home-confirmed | NAS/RRC post-activation | Interworking paths | M-SA |
| 5G NSA | Apparent | Apparent (EPS) | Verified post-EPS-AKA | EPS contexts | LTE rows | M-LTE |

*Table 1 — The models differ in B-2/B-3; B-1 is always apparent and B-4/B-5 are post-facto. No model grants B-3 to an unanchored element in mutual regimes.*

### 4.2 Downgrade as impersonation-by-proxy

Where a UE accepts a weaker regime presented as legitimate (fallback, NSA anchoring, interworking), it entertains B-3 under *the weaker regime's* standard. The impersonation is not of the 5G network but of the 2G/3G/4G one, and the adversary need not impersonate anything at all if the path is admitted and the weak regime's presentation conditions apply. The three conjuncts (path admitted, steering lands there, presentation conditions yield) are the same as Module 03 Lesson 04 §3.3. Analyst rule: name the regime whose beliefs are being satisfied, not the generation on the device's marketing sheet.

### 4.3 C-LegitComp divergence

A compromised legitimate node satisfies *all* B-items genuinely (it is the network) while violating conduct. Its threat model is therefore not impersonation but **authorised-actor misuse**: evidence shifts from authenticity questions to behaviour, access, and platform forensics. Reports must not model it as impersonation (which would under-state its powers and mis-direct response).

## 5. Architecture Diagram

```mermaid
flowchart TB
    subgraph BELIEF["UE belief inventory"]
        direction TB
        B1["B-1 Broadcast plausibility"]
        B2["B-2 Peer entitlement"]
        B3["B-3 Network authenticity"]
        B4["B-4 Session protection"]
        B5["B-5 Service continuity"]
    end
    subgraph ADV["Adversary satisfactions by model"]
        direction TB
        R["R/Relay (false cell)"]
        CL2["C-LegitComp"]
    end
    R -->|"apparent"| B1
    R -->|"apparent pre-AKA (legacy)"| B2
    R -->|"CANNOT (mutual regimes)"| B3
    R -->|"post-activation only if genuine path"| B4
    CL2 -->|"genuinely satisfies ALL"| BELIEF
```

*Figure 1 — Belief satisfaction map. The false cell's signature is B-3 failure at P4; the compromised legitimate's signature is B-3 success with conduct violation.*

```mermaid
flowchart LR
    subgraph PATH["Downgrade as impersonation-by-proxy"]
        direction LR
        SA2["UE in SA-capable estate"]
        FB["Path admitted: fallback/NSA/interworking"]
        WEAK["Weaker regime presented<br/>as legitimate"]
        PRES["Presentation conditions<br/>of that column apply"]
        SA2 --> FB --> WEAK --> PRES
    end
    NOTE2["Named beliefs satisfied: those of the WEAK regime.<br/>Adversary need not impersonate 5G."]
    PATH ~~~ NOTE2
```

*Figure 2 — Composition model. The analyst names the satisfied regime, not the device label.*

## 6. Cellular Technologies Involved

- **Regime columns and rows** (Modules 01–04): the model matrix's cells are exactly the property tables already established.
- **Selection/steering** (TS 36.304/38.304; TS 23.122): B-1 consumption and path admission.
- **AKA families** (TS 33.102/33.401/33.501): B-3 mechanisms and walls.
- **Interworking** (N26, CSFB, NSA): B-5 paths and impersonation-by-proxy routes.
- **Device behaviour** (T-7): which beliefs a given UE class actually entertains.

## 7. Protocols and Interfaces

Belief-to-interface mapping (no messages): B-1 ← broadcast (Um/Uu); B-2 ← pre-AKA NAS opening; B-3 ← AKA challenge/response path; B-4 ← security-mode activation and contexts; B-5 ← interworking/service procedures. The negative interface list (no S1/NG/home paths for a false cell) is the reason B-3 cannot be satisfied by R/Relay in mutual regimes; C-LegitComp possesses exactly those paths.

## 8. Authentication and Security Mechanisms

- **Authenticity mechanisms are peer-scoped and post-hoc:** token verification (3G+) and home confirmation (5G) authenticate the *exchange*, not the *cell*; broadcast remains unauthenticated (Module 04 synthesis).
- **Concealment is presentation-scoped:** SUCI protects the identity at B-2's moment of request, not B-1 or B-5.
- **Contexts are session-scoped:** B-4 holds only after activation on a genuine path.
- **Consequently no single mechanism defeats impersonation in general; each model's ceiling names which belief fails first.**

## 9. Attack Surface Analysis

1. **IM-1 Broadcast claim surface (B-1):** persistent premise (T-1); managed, not closed.
2. **IM-2 Pre-AKA presentation surface (B-2):** per-column conditions; SUCI closes for SA; path composition reopens.
3. **IM-3 Authenticity boundary (B-3):** walled in mutual regimes; the wall itself is the surface for implementation defects (device/vendor class).
4. **IM-4 Context/custody surface (B-4):** key delivery, platform trust (C/D/E lanes).
5. **IM-5 Continuity surface (B-5):** interworking/fallback paths.
6. **IM-6 Classification surface (C-LegitComp vs. R):** records fork (Lesson 01).

## 10. Threat Model

- **Adversary B (R/Relay):** satisfies B-1 apparently; B-2 apparently on legacy columns (or concealment-bounded in SA); fails B-3 in mutual regimes; B-4/B-5 only via genuine path segments it does not possess. Objectives O-1…O-6 per Module 03 Lesson 06 ceilings.
- **Adversary C (C-LegitComp):** satisfies all B-items genuinely, violates conduct; different asset set (attached-UE session/data, core integrity).
- **Adversary A:** satisfies nothing actively; observes emissions.
- **Composition adversary (path-set):** exploits B-5 admission to present weaker-regime B-3 standards.
- **Assumptions under test:** path inventory; plan/record currency; device-class belief behaviour; interworking configuration.

## 11. Documented Vulnerabilities and Research

- **Standardised record:** B-1 unauthenticated (all generations); B-3 mutual from UMTS; B-2 conditions pre-SUCI; SA concealment (TS families as cited throughout).
- **Laboratory record:** false-cell (ii) under LTE conditions with (iv) blocked; GSM compositions; SA presentation-only outcomes. Grade: experimentally demonstrated in stated setups, per Module 15.
- **Downgrade-composition research:** path-based impersonation-by-proxy models. Grade: mechanisms standardised; exploitability per audited configuration.
- **C-LegitComp incident class:** documented in operator/regulator reporting as infrastructure compromise (not impersonation). Grade: documented class; per-record details.
- **Negative record:** no consensus unanchored B-3 satisfaction in mutual regimes.

## 12. Offensive Security Research Perspective

Analytical method only:

1. Complete the belief matrix (Table 1) for the regime/path under study with citation families.
2. For each claim, identify which B-item is alleged satisfied and by what evidence; reject belief-blending.
3. Name the regime whose beliefs are satisfied in downgrade scenarios (not the marketed generation).
4. Keep C-LegitComp in the misuse model with its own evidence class.

## 13. Defensive Security Analysis

- **B-1:** cannot be authenticated pre-AKA by design; manage via steering hygiene, plan currency, corroborated detection (Module 03 Lesson 06 controls).
- **B-2:** SUCI correctness (SA), request restraint, context validity, path closure.
- **B-3:** maintain wall integrity: AKA enforcement audits, home-confirmation deployment, interworking review.
- **B-4:** custody and platform security (C/D/E lanes).
- **B-5:** interworking inventory, admission policy, per-episode labelling, sunset progression.
- **Classification:** records-fork discipline in every investigation.

## 14. Detection and Mitigation

- **Indicators by belief:** B-1 anomalies (plan/broadcast), B-3 terminations (failure clusters), B-5 transitions (RAT-change volumes), C-LegitComp conduct anomalies. Corroboration per Module 03 Lesson 05.
- **Limits:** successful apparent-B-1 camping is unremarkable; passive lanes invisible; downgrade episodes overlap with legitimate fallback.
- **Mitigation order:** B-2/B-5 path closure → wall assurance → lifecycle → conduct analytics → corroborated attribution.

## 15. Research Exercise

1. Populate Table 1 for all five models with citation families and one evidence artefact per B-item.
2. Classify by belief satisfied: (a) vague-cell IMSI elicitation in a lab; (b) planned site with manipulated signalling; (c) SA registration yielding SUCI only; (d) device showing NR while EPS-anchored; (e) 5G-capable UE voice episode on GSM.
3. Rewrite: "The fake 5G tower impersonated the carrier and read messages." → model, beliefs, achievements, ceiling, evidence grade.
4. Justify the falsifiability clause with one credible-claim example and one narrative example (no real incidents invented).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Belief-by-belief reading of a lab result (fictional)

Published LTE false-cell class: B-1 apparent; B-2 apparent (bootstrap); B-3 attempted-and-failed (termination); B-4 absent; B-5 absent. The claim "the false cell acted as the network" is false on B-3/B-4; "it obtained the IMSI pre-AKA" is true under stated conditions. **Lesson:** belief-level decomposition disciplines the sentence.

### Scenario B — Two models, one observation set (fictional)

A planned cell with anomalous signalling: C-LegitComp model (all B true, conduct violated) versus R model (records fork would fail). Records exist → C model; infra IR engaged. **Lesson:** IM-6 fork first.

### Scenario C — Proxy impersonation (fictional path audit)

SA-capable fleet with GSM fallback admitted: an episode's B-3 standard is GSM's (none). Report: "impersonation of 5G" is unsupported; "GSM-regime presentation conditions applied during admitted fallback" is supported and owned by admission policy. **Lesson:** name the satisfied regime.

### Scenario D — Device belief variance (fictional procurement)

Two device classes differ in fallback/hold behaviour under identical network policy (F/T-7). Findings scoped per class; network controls restated independently. **Lesson:** UE belief behaviour is a device property, never a generation property.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| B-1…B-5 | Belief inventory (plausibility, entitlement, authenticity, session, continuity) |
| Falsifiability clause | Evidence-based test attached to every impersonation claim (§3.2) |
| Impersonation-by-proxy | Weaker-regime acceptance as legitimate (downgrade composition) |
| Model M-GSM/M-LTE/M-SA | Per-path capability instances (Module 03 Lesson 08) |
| T-Eq / C-LegitComp | Authorised test equipment / compromised legitimate node (Lesson 01) |

## 18. Technical Interview Questions

1. For each B-item, state which mechanism (if any) can make it genuinely true and in which generation.
2. Why is B-1 permanently "apparent"? Tie to discovery-before-authentication.
3. Distinguish R-impersonation from C-LegitComp misuse on all five B-items.
4. Explain impersonation-by-proxy with the three conjuncts and one owner per conjunct.
5. What makes an impersonation claim falsifiable? Give the evidence artefact classes.
6. How does SUCI change B-2 without touching B-1/B-3/B-5?
7. Which beliefs does a UE retain while RRC_INACTIVE (conceptual, TS 38.304 context)? Keep to property level.

## 19. Knowledge Assessment

**Short answers:**

1. Which B-item do mutual AKA mechanisms authenticate?
2. Which adversary satisfies B-3 genuinely while violating conduct?
3. Which B-item does SUCI protect at request time?
4. What is the evidence-ordered first question after "is it a transmitter?"

**Applied:**

5. Classify Exercise 2 (a)–(e) by model + beliefs satisfied + evidence grade.
6. Write the 100-word falsifiable restatement of "fake 5G towers stole messages" for a fictional incident report.

**Answer-key outline:** (1) B-3 (exchange authenticity; not cell identity). (2) C-LegitComp. (3) B-2. (4) Authority/plan presence, then core records. (5) (a) M-LTE lab, B-1/B-2 apparent, B-3 failed; (b) L/C fork; (c) M-SA concealed; (d) NSA/EPS rows; (e) GSM proxy row. (6) Model, regime, beliefs, achievements, ceiling, grade, owner; no content claim beyond ceiling.

## 20. Summary

Network impersonation is best modelled as a UE belief inventory (B-1…B-5) satisfied differently per adversary and generation: broadcast plausibility is always apparent; pre-AKA entitlement is concealment-bounded; authenticity is post-hoc and peer-scoped; session protection is hop-scoped; continuity is path-shaped. Downgrade is impersonation-by-proxy of the weaker regime. C-LegitComp is misuse, not impersonation. Every claim carries its falsifier. Lesson 03 now specialises this framework to the downgrade question itself with its evidence record.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.102, *3G security; Security architecture* (mutual AKA context) — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
2. 3GPP TS 33.401, *SAE Security architecture* (EPS contexts) — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (home confirmation, SUCI) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 36.304, *UE procedures in idle mode* (selection beliefs) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
5. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* (selection/inactive beliefs) — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
6. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* (PLMN-selection beliefs) — https://www.3gpp.org/ftp/Specs/html-info/23122.htm

**Research context**

7. LTE false-cell, downgrade-composition, 5G AKA analysis, and infrastructure-compromise incident records are reviewed with full, verified citations in Modules 08, 09, 14, and 15. No prevalence claim beyond studied deployments is asserted here.

---
