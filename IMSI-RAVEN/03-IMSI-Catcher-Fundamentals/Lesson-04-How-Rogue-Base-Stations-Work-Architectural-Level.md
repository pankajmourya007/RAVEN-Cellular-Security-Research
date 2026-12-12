# Lesson 04: How Rogue Base Stations Work (Architectural Level)

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Walk the rogue-base-station interaction phase by phase — discovery/camping, initial access, identity presentation, security activation, and termination or legacy continuation — at architectural level.
2. State, per generation regime (GSM, UMTS, LTE, 5G SA, 5G NSA), which phase is the privacy-critical branch and where the interaction architecturally stops.
3. Explain downgrade composition as a path-set property (selection steering + admitted RATs + presentation conditions) without describing inducement mechanics.
4. Distinguish active false-cell interaction (Adversary B) from passive observation (Adversary A) and from relay/infrastructure variants, with correct capability ceilings for each.
5. Identify phase-specific detection opportunities and their benign confounders.
6. Evaluate rogue-base-station claims by decomposing them into phases, regimes, conditions, and evidence grades.

## 2. Introduction

Lesson 03 modelled the false cell as roles wrapped around absences. This lesson walks the interaction those roles produce, phase by phase, exactly as a defender must reconstruct it from specifications and records: a UE discovers cells, camps, begins initial access, presents an identity in the form the regime prescribes, meets the authentication boundary, and either terminates or — only in legacy GSM compositions — continues under weak protections.

The analysis stays at the level of *which specification conditions govern each transition*. That is the level at which mitigations are designed and incidents are attributed. Parameter-level interaction design is out of scope for this course entirely.

## 3. Technical Background

### 3.1 The interaction is UE-procedure-driven

A rogue base station does not "extract" identities by force. It presents a campable cell, and the UE — following standardised idle-mode and initial-access procedures (Module 01 Lesson 06; TS 36.304 / TS 38.304 families) — does the rest. Three UE behaviours, all specified for benign networks, compose the venue:

1. **Selection autonomy:** idle UEs evaluate broadcast claims plus measurements and camp/reselect without network command.
2. **Bootstrap honesty:** a UE without accepted temporary context must identify its subscription in the regime-prescribed form so the (assumed legitimate) network can locate the subscriber record.
3. **Authentication staging:** identity presentation precedes AKA completion by design (discovery-before-authentication ordering, Module 01 Lesson 01).

The rogue cell's entire leverage consists of occupying the claimed-network position in behaviours 1–2 before behaviour 3 can expose the absence of anchoring. Mutual AKA (behaviour 3, UMTS onward) exposes that absence cryptographically — but *after* presentation has occurred wherever presentation conditions applied. SUCI (5G SA) is the reform that protects behaviour 2 itself.

### 3.2 Phase model (used throughout this lesson)

| Phase | UE/network events (conceptual) | Achievement | Governing specification concern |
| --- | --- | --- | --- |
| P0 Discovery | Scan, synchronise, read broadcast/system information | — | Selection premise (unauthenticated claims) |
| P1 Camping | Suitable-cell evaluation; idle camping | (i) | TS 36.304 / TS 38.304-class idle procedures |
| P2 Initial access | Registration/attach/location-update opening via camped cell | — | NAS/RRC opening procedures, unprotected phase |
| P3 Identity presentation | Temporary identity accepted, or permanent-identity involvement (IMSI conditions / SUCI) | (ii) where applicable | Module 02 identity regimes |
| P4 Security activation | AKA exchange; ciphering/integrity activation | (iv) gate | TS 33.xxx AKA families (Module 04) |
| P5 Continuation or termination | Genuine anchored service, legacy weak continuation, or failure at the boundary | (iii) where applicable | Regime + anchoring |

Every published result and every defensive control in this module attaches to exactly one phase transition. Claims that skip phases ("camped, therefore identity learned, therefore traffic read") are non-analyses.

### 3.3 Downgrade as composition, not a phase

Downgrade is not a rogue-cell feature; it is a *path* through P0–P3 in a weaker regime column (Module 01 Lesson 07). Composition requires jointly: a UE whose path set admits the weaker RAT, selection/steering configuration that can land the UE there, and presentation conditions in that column that yield permanent identity. Removing any conjunct (admission closure, steering discipline, SUCI-path anchoring) breaks the composition. This lesson states the composition logic for defenders; inducement mechanics are neither described nor needed for defence design.

## 4. Architecture and Internal Working

### 4.1 GSM walk (legacy baseline)

- **P0–P1:** UE acquires BCCH system information (PLMN, Location Area, cell parameters) and camps under C1/C2-class criteria (Module 01 Lessons 03/06).
- **P2–P3:** Location updating / call-related opening proceeds via the camped cell. Absent a valid TMSI in the serving scope, IMSI presentation under specified conditions occurs pre-ciphering. (ii) achieved as specified behaviour.
- **P4:** GSM authentication is one-way (UE proves to network; network proves nothing). No token verification stops the walk.
- **P5:** Ciphering per negotiated options (A5 family; historically weak or absent in some deployments/configurations) may sustain a session (iii) with eavesdropping/manipulation exposure classes documented in GSM cryptanalysis literature. No integrity protection exists to detect manipulation.

Architectural verdict: the walk never meets a wall. Every phase's specified protections are absent or optional. This is the complete historical baseline against which later reforms are measured.

### 4.2 UMTS walk (mutual AKA arrives)

- **P0–P1:** Uu discovery/broadcast; suitable-cell camping per UMTS idle framework.
- **P2–P3:** Initial procedures; IMSI involvement conditioned on TMSI validity (specification circumstances). Where conditions apply, (ii) remains possible pre-AKA; otherwise temporary-based operation avoids permanent presentation.
- **P4:** UMTS AKA mutual verification (AUTN-class tokens checked in-module; integrity keys derived). An unanchored false cell cannot satisfy verification: (iv) blocked, walk terminates at the boundary on failure.
- **P5:** Only anchored operation continues, now with RRC integrity protection. Fallback to GSM (configured paths) reopens §4.1 for those episodes — composition, graded per path set.

Architectural verdict: wall installed at P4. Privacy now hinges on P3 conditions and path composition, not on impersonation resistance.

### 4.3 LTE walk (the research-surprise regime)

- **P0–P1:** MIB/SIB1 acquisition (PLMN, TAC, cell identity, steering); idle camping/reselection per TS 36.304.
- **P2–P3:** Initial attach. With valid EPS context/GUTI, permanent presentation is avoided. Under specified no-context conditions, IMSI involvement precedes NAS security activation. Published laboratory research demonstrated false-eNodeB elicitation precisely at this branch — (ii) without (iv).
- **P4:** EPS-AKA mutual verification + NAS/AS security activation. Unanchored false cell cannot complete it: termination at the boundary (iv blocked).
- **P5:** Anchored service only, integrity/ciphering protected per security context. Inter-RAT reselection/redirection configuration can route P0 into legacy columns (downgrade composition, §3.3).

Architectural verdict: LTE hardened P4/P5 fully while leaving a specified P3 branch open. Defender leverage concentrates at P3 conditions (serving-node request policy, context validity, path closure) — the configuration surface Module 08 audits.

### 4.4 5G SA walk (presentation protected)

- **P0–P1:** SSB discovery; SIB1 (PLMN, TAC, NCI); idle/RRC_INACTIVE camping per TS 38.304.
- **P2–P3:** Initial registration presents SUCI (no accepted 5G-GUTI) — concealed form relayed opaquely through visited AMF to home AUSF/UDM for sole resolution. No permanent disclosure to the false cell occurs (provisioning-correct assumption; ID-3 defects graded separately).
- **P4:** 5G AKA, home-confirmed. Unanchored completion impossible: (iv) blocked. Security activation (NAS/RRC contexts) follows only on the anchored path.
- **P5:** Anchored 5G service with 5G-GUTI routine identity (Lesson 03 lifecycle). Fallback/interworking paths (NSA anchoring, EPS mobility, legacy RAT admission) leave this walk for other columns — path-set closure is the remaining TB-1 defence work.

Architectural verdict: both P3 (by concealment) and P4 (by mutual, home-confirmed AKA) are walled on SA paths. Residual rogue-cell objectives require composition or defect exploitation, each separately evidenced.

### 4.5 5G NSA walk (EPS column governs)

Discovery includes NR secondary-node presence, but control/registration anchoring is LTE/EPC: P2–P4 execute EPS procedures (GUTI/IMSI conditions, EPS-AKA). The walk is §4.3 with additional radio capacity. Any analysis crediting NSA episodes with SUCI protection has misread the architecture (Module 01 Lesson 02).

### 4.6 Passive variant (no walk)

Adversary A performs none of P0–P5: no camping induced, no procedures engaged. Yield equals whatever cleartext/linkable presentations genuine operations emit within earshot (legacy P3 conditions, paging behaviours, temporary-identity stability). SUCI + lifecycle hygiene govern exposure; detection is inapplicable because nothing is transmitted by the adversary. Incident narratives must not upgrade passive harvests into false-cell events (Lesson 01 Scenario B discipline).

## 5. Architecture Diagram

```mermaid
flowchart TD
    P0["P0 Discovery<br/>broadcast claims read"]
    P1["P1 Camping (i)<br/>suitable-cell evaluation"]
    P2["P2 Initial access<br/>unprotected opening"]
    P3{"P3 Presentation<br/>temporary accepted?"}
    P3T["Temporary-based<br/>no permanent yield"]
    P3P["Permanent involvement<br/>IMSI conditions / SUCI (SA)"]
    P4{"P4 AKA boundary<br/>genuine completion?"}
    P5A["P5a Anchored service<br/>(genuine network only)"]
    P5L["P5b Legacy continuation<br/>GSM compositions only"]
    TERM["Termination at boundary"]
    P0 --> P1 --> P2 --> P3
    P3 -->|"yes"| P3T --> P4
    P3 -->|"no"| P3P --> P4
    P4 -->|"anchored + valid AKA"| P5A
    P4 -->|"GSM one-way (no wall)"| P5L
    P4 -->|"mutual regimes, unanchored"| TERM
```

*Figure 1 — Phase walk with regime-dependent branches. (ii) lives exclusively in the P3P branch under cleartext conditions; SUCI converts P3P's SA yield to concealed form.*

```mermaid
sequenceDiagram
    participant UE as UE
    participant F as False cell (TB-1 only)
    participant L as Legitimate anchored path
    UE->>F: P0/P1 camp on broadcast claims (i)
    UE->>F: P2 initial access opening
    alt Valid temporary context (rare vs false cell) or SA/SUCI
        UE->>F: P3 temporary / SUCI presentation (no permanent yield)
    else Legacy bootstrap conditions
        UE->>F: P3 IMSI presentation (ii) [GSM/LTE conditions]
    end
    UE->>F: P4 AKA attempt
    F-->>UE: Cannot complete mutual AKA (no home material)
    Note over UE,F: Walk terminates (mutual regimes)<br/>GSM: one-way continuation possible (legacy)
    UE->>L: Falls back to genuine camping elsewhere (user-visible recovery varies)
```

*Figure 2 — Conceptual interaction (simplified NAS/RRC placement; no messages specified). The termination row is the architecture's signature in mutual regimes.*

## 6. Cellular Technologies Involved

- **Idle-mode machinery:** GSM C1/C2 lineage, UMTS suitable-cell framework, LTE TS 36.304, NR TS 38.304 (incl. RRC_INACTIVE). P0–P1 are specification-identical in structure across eras (claims + measurements → camping) — the invariant premise.
- **NAS opening procedures:** TS 24.008-family (2G/3G), TS 24.301 (EPS), TS 24.501 (5GS) govern P2–P3 identity involvement points. Module 06 gives message-level analysis; this lesson fixes the branch conditions.
- **AKA families:** GSM one-way; UMTS AKA; EPS-AKA; 5G AKA/EAP-AKA′ (Module 04). P4 walls follow AKA directionality exactly.
- **Identity regimes:** Module 02 ladder states map onto P3 outcomes (cleartext / disciplined pseudonym / concealed).
- **Interworking:** N26-class translation, CSFB heritage, NSA anchoring move walks between columns (§3.3 composition).

## 7. Protocols and Interfaces

Exercised: Um/Uu broadcast channels (P0), RRC/NAS opening exchanges in their unprotected phase (P2–P3), AKA challenge material relay (P4 attempt). Absent: every anchored interface (S1/NG, X2/Xn, Diameter/SBI/MAP home paths) — their absence is observable as record absence (Lesson 03 Scenario C) and is the forensic signature distinguishing false-cell events from infrastructure compromise. Relay-variant concepts (§3.3 of Lesson 03) alter transport behind TB-1 without altering P3 conditions; protocol analysis of relay claims must still terminate at the P4 wall in mutual regimes.

## 8. Authentication and Security Mechanisms

- **P3 protection is presentation-layer:** temporary validity (context acceptance), serving request restraint, and SUCI concealment decide yield before any AKA runs. These are configuration/provisioning properties audited per deployment.
- **P4 protection is cryptographic:** mutual token verification + home confirmation (5G) make unanchored completion not merely undemonstrated but architecturally unavailable. GSM's one-way design is the sole specified exception — historical, sunset-targeted.
- **Post-P4 protections (integrity/ciphering contexts)** protect genuine anchored sessions; they neither create nor destroy P3 yield. Reports crediting "encryption" with preventing IMSI elicitation invert the phase order (presentation precedes activation).
- **Downgrade composition** attacks phase placement (routing P0 into weaker columns), not AKA cryptography. Defences are admission/steering/provisioning audits (Modules 05/08/12).

## 9. Attack Surface Analysis

Phase-attached surfaces (register cross-reference §11):

- **P0/P1 selection surface (AS-1):** broadcast-claim trust premise (all regimes). Managed by steering hygiene + plan corroboration; (i) itself is not eliminable and not, alone, a privacy breach on walled paths.
- **P3 presentation surface (ID-1/ID-3):** bootstrap conditions (legacy cleartext; SA provisioning defects). The decisive surface for permanent-identity harm.
- **P2/P3-adjacent paging/lifecycle surface (ID-2):** genuine-network behaviours that modulate passive/linkage yields around episodes.
- **P5 legacy-continuation surface (GSM compositions):** weak/absent ciphering + absent integrity where GSM columns persist.
- **Composition surface (S-2):** path-set routing into weaker columns (admission, steering, anchoring, voice continuity).

Termination behaviour at P4 (mutual regimes) is also an *availability* consideration: repeated failed camps can deny service locally. Denial effects are impact-assessed in Module 08 without operational detail; defensive relevance is detection of repeated proximal failure signatures vs benign coverage explanations.

## 10. Threat Model

- **Adversary B (active false cell):** controls R1 claims within a campable environment; exploits P3 conditions where regime+path permit; stopped at P4 (mutual) or SUCI-P3 (SA). Objectives graded per phase attained and per population path set.
- **Adversary A (passive):** no phases engaged; yield = genuine-network P3/paging emissions in legacy/lifecycle-weak conditions. Counters: SUCI, lifecycle discipline, admission closure.
- **Composition adversary (B + path-set weakness):** the modern form of the threat — SA estates routed into LTE/GSM columns by configured interworking/fallback. Modelled as configuration audit findings, not device capabilities.
- **Benign confounders (mandatory):** authorised temporary cells, network optimisation/refarming, coverage holes causing legitimate RAT reselection, device modem variance, emergency-camping semantics. Phase anomalies without confounder exclusion are observations, not findings.
- **Assumptions under test:** path set enumerated; serving request/paging policies as configured; SUCI provisioning evidenced; AKA enforcement unweakened by interworking options; core telemetry available for correlation.

## 11. Documented Vulnerabilities and Research

- **GSM full-walk compositions:** specified properties + extensive laboratory/field demonstration across (i)–(iii). Grade: standardised + experimentally demonstrated.
- **LTE P3-branch demonstrations:** peer-reviewed/public lab research (2010s) elicited IMSI under initial-attach conditions with P4 termination — exactly the §4.3 walk. Grade: experimentally demonstrated (lab); prevalence deployment-dependent.
- **UMTS conditional P3:** identity-request circumstances + fallback composition studied; (iv) blocked as specified. Grade: standardised conditions, deployment-graded exposure.
- **SA walled walk:** SUCI + home-confirmed AKA specified; residuals are ID-3 provisioning, S-2 path composition, ID-2 linkage. No consensus unanchored-(ii) vs correct SA. Grade: standardised capability, implementation-dependent residuals.
- **Downgrade-composition literature:** threat-model/lab studies composing selection steering with legacy columns. Grade: mechanisms standardised; exploitability per audited configuration (Module 05 evidence grading).

## 12. Offensive Security Research Perspective

Specification-analysis method (no procedures taught):

1. **Phase attribution:** for any report, assign each observed artefact to P0–P5 and regime column. Unassignable artefacts (requiring anchored roles) trigger re-lanelling.
2. **Branch-condition extraction:** at P3, quote the exact conditions (temporary validity state, serving-node policy, anchoring, path) the result depended on. Conditions travel with claims.
3. **Wall verification:** confirm P4/SUCI walls from TS families (33.401/33.501 AKA; 24.501 presentation) rather than from device folklore.
4. **Composition audits:** enumerate path-set conjuncts (§3.3) as configuration questions: admitted RATs? steering policy? voice continuity? anchoring per population?

## 13. Defensive Security Analysis

- **P3 closure (primary):** valid-context maximisation + request restraint + SUCI provisioning assurance; admission/path discipline for legacy columns.
- **P0/P1 hygiene:** steering/broadcast configuration review; current planning data as detection substrate; minimal unnecessary downgrade steering.
- **P4 wall assurance:** AKA-enforcement configuration audits across interworking options; no weakening downgrade modes retained without documented service justification.
- **P5 legacy containment:** GSM-column scoping/sunset; ciphering-policy enforcement where legacy service persists (Module 04 detail).
- **Detection by phase:** P0/P1 broadcast-plan diffs; P2/P3 serving-core request-rate anomalies; P4 failure-cluster telemetry; path telemetry for compositions. Corroboration across phases raises confidence (Module 10).

## 14. Detection and Mitigation

- **Phase-specific indicators (summary; methodology Module 10):** broadcast parameters inconsistent with operator plan (P0); anomalous camping/reselection clusters without site events (P1); permanent-presentation rate spikes (P3, core telemetry); repeated proximal AKA-failure clusters (P4 terminations — also benignly produced by coverage/provisioning faults); downgrade-traversal clustering (composition signal).
- **Confounder discipline:** every indicator lists benign causes (optimisation, temporary authorised cells, device mix, faults) and exclusion steps (plan diffs, change records, multi-observer UE data, core correlation).
- **Mitigation order:** P3 closure → path-set discipline → P4 assurance → phase-correlated detection. Detection without P3 closure leaves the harm mechanism intact.

## 15. Research Exercise

Using Module 01–02 tables and Section 22 references:

1. For each regime, complete a phase table: P0–P5 | maximum unanchored achievement | stopping wall | primary defender control. Cite TS 36.304/38.304 (P0–P1), NAS families (P2–P3), TS 33.xxx (P4).
2. Attribute six synthetic artefacts to phases: (a) broadcast-plan mismatch; (b) IMSI in seized recorder during LTE lab window; (c) cluster of AKA failures with no core associations; (d) SUCI-only presentations during anomalous camping; (e) downgrade-traversal spike after steering change; (f) passive pseudonym timeline with no transmissions observed.
3. Rewrite three claims phase-exactly: "false cell stole identities and decrypted calls on LTE"; "5G camping means SUPI exposed"; "downgrade attack breaks AKA".
4. Draft the P3-condition audit questions for fictional Operator Fictional-01's LTE serving nodes (artefacts requested, per-node aggregates, no live procedures).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only); fictional device **D-2001**.

### Scenario A — LTE branch walk (conceptual, fictional)

D-2001 enters a fictional LTE area without valid EPS context. A false cell presents campable claims (P0–P1). Initial attach reaches the identity branch (P3): under the fictional serving conditions modelled, permanent presentation occurs (ii). AKA is attempted (P4); mutual verification cannot complete without home material; the walk terminates. No core records exist for the episode. **Report:** (ii)-class laboratory-style result replicated in fiction *only* as phase analysis; field prevalence unclaimed; remediation addressed to P3 conditions (context validity, request policy) and path set.

### Scenario B — SA wall demonstration (conceptual, fictional)

Same device, fictional SA coverage: camping on a false-claim cell (P1) still occurs in the model; P3 presents SUCI only; P4 terminates unanchored. Detection interest correctly refocuses on P0 plan inconsistency and on whether any fallback path was traversed. **Lesson:** identical R1 success, categorically different yield — phase/regime grading decides.

### Scenario C — Composition audit (fictional estate)

Fictional Operator Fictional-01 discovers its SA handset population retains configured GSM fallback for fringe coverage. Finding filed as composition (S-2): P0 steering + admission admit the GSM column whose P3/P5 properties are legacy. Remediation options scoped (steering minimisation, admission restriction, coverage/voice alternatives) with service trade-offs stated. **Lesson:** the finding names configuration conjuncts, not a device.

### Scenario D — Passive timeline misfiled as active event (fictional review)

A pseudonym-linkage timeline (no transmissions observed) is drafted as "rogue base station activity". Correction: Adversary A yield via ID-2 lifecycle weakness; no P1/P2 engagement evidenced. Re-filed with paging/reallocation audit owners. **Lesson:** phase attribution gates the lane.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| AKA boundary/wall | Mutual-verification point (P4) unanchored cells cannot pass |
| Bootstrap branch | P3 path where temporary identity is not accepted (permanent involvement) |
| Composition (downgrade) | Conjunctive path-set routing into a weaker regime column (§3.3) |
| P0–P5 | Discovery, camping, initial access, presentation, AKA gate, continuation/termination |
| Phase attribution | Assigning artefacts to phases/regimes before interpretation (§12) |
| Stopping wall | AKA boundary or SUCI presentation per regime (Lesson 03) |
| Termination signature | P4 failure without core association (mutual regimes) |

## 18. Technical Interview Questions

1. Walk P0→P5 for LTE. At which numbered transition does the published laboratory harm occur, and at which does the walk architecturally stop?
2. Why is downgrade a composition rather than a rogue-cell feature? List its three conjuncts and one breaker per conjunct.
3. Contrast P3 outcomes: GSM bootstrap, LTE bootstrap, SA bootstrap. Which specification fact distinguishes each?
4. Passive timeline with no transmissions: which phases are evidenced, which lane owns it, which controls apply?
5. "Encryption prevents IMSI elicitation" — refute by phase ordering in two sentences.
6. Attribute: AKA-failure cluster + zero core associations + broadcast-plan mismatch. Phases? Confidence before/after confounder exclusion?
7. Why does (i) remain a premise in 5G SA without implying (ii)?

## 19. Knowledge Assessment

**Short answers:**

1. Name the six phases P0–P5.
2. Which TS families anchor LTE and NR idle procedures?
3. In which phase does SUCI protection operate?
4. What blocks (iv) in all mutual-AKA regimes for unanchored cells?

**Applied:**

5. Attribute Exercise 2 artefacts (a)–(f) to phases/lanes with confidence notes.
6. Rewrite the three Exercise 3 claims into phase-exact, gradeable statements.

**Answer-key outline:** (1) Discovery, camping, initial access, presentation, AKA gate, continuation/termination. (2) TS 36.304; TS 38.304. (3) P3 (presentation). (4) Absence of home-generated AKA material/anchoring (mutual token verification). (5) (a) P0 plan anomaly; (b) P3 yield recorded via R2/R3 (lab scope); (c) P4 termination signature (corroborate vs faults); (d) P3-concealed (no (ii); investigate P0/path); (e) composition signal (steering audit); (f) passive ID-2 (no B-lane phases). (6) Decomposed per achievement/regime/conditions with (iv)-blocked attached where mutual; SA camping≠SUPI exposure; downgrade routes phases, does not break AKA cryptography.

## 20. Summary

Rogue-base-station interaction is standardised UE procedure walked into an unanchored cell: discovery and camping always succeed as premises, identity presentation decides privacy harm by regime branch, and mutual AKA — or SUCI presentation plus AKA in SA — walls the walk architecturally. GSM remains the sole regime whose specification lacks the walls. Modern residual risk is compositional (path sets routing walks into legacy columns) and realisational (provisioning/lifecycle defects), each auditable per phase. Lesson 05 now systematises the legitimate-vs-rogue comparison that incident attribution depends on.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.304, *UE procedures in idle mode* (LTE P0–P1) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
2. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* (NR P0–P1) — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
3. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (LTE P2–P4) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
4. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (SA P2–P4, SUCI) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
5. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
6. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm

**Research context**

7. Phase-condition primary literature (GSM compositions, LTE initial-attach demonstrations, downgrade-composition and SUCI-deployment studies) is reviewed with full, verified citations in Modules 05, 08, 14, and 15. No prevalence claim beyond studied deployments is asserted here.

---
