# Lesson 08: Architectural Changes from 2G to 5G and Identity-Protection Consequences

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Tabulate, generation by generation, RAN structure, core structure, permanent/temporary/concealed identity forms, AKA directionality, and the specification-provided identity-protection outcome.
2. Explain the four architectural vectors of change — RAN flattening, packetisation, control/user-plane separation, and home-control strengthening — and identify which vector actually closed the classic IMSI-catcher identity surface.
3. Evaluate the residual, deployment-dependent identity risks that survive into 5G estates: NSA anchoring, interworking paths, fallback/admission policy, SUCI provisioning, temporary-identity discipline, and TB-4/TB-5 governance.
4. Distinguish architectural (specified) weaknesses from implementation/configuration findings, and grade representative claims accordingly.
5. Produce a one-page identity-protection assessment structure (path set → regime → evidence grade → owner) suitable for professional reporting (developed fully in Module 12).

## 2. Introduction

Module 01 has built the full architectural picture: identity ordering and trust boundaries (Lesson 01), generational evolution (Lesson 02), RAN (Lesson 03), core (Lesson 04), interfaces (Lesson 05), selection/broadcast (Lesson 06), and roaming/interworking/fallback (Lesson 07). This lesson synthesises that picture into the comparative judgement IMSI-catcher research actually requires: *what changed, what did not, and what remains a deployment question.*

The synthesis matters because the popular narrative — "each generation fixed the previous one's IMSI problem" — is wrong in an instructive way. RAN flattening, packet cores, virtualisation, and service-based interfaces transformed cellular architecture between GSM and 5G, yet the classic cleartext-identity surface survived two of those revolutions and fell only to a targeted identity reform (SUCI) combined with admission policy. Knowing which architectural change did which security work is the difference between research and folklore.

## 3. Technical Background

### 3.1 Four vectors of architectural change

**Vector 1 — RAN flattening (hierarchy → edge intelligence).** BSC/RNC controller tiers disappear in LTE; the eNodeB/gNodeB becomes a complete, IP-connected edge node; NR optionally re-splits logically (CU/DU). Security consequence: *infrastructure* surface concentrates at the edge (Surface R2, Lesson 03) and handover/coordination moves to inter-base-station interfaces (X2/Xn). Identity-procedure consequence: essentially none — flattening changed who terminates RRC security, not whether permanent identity could be elicited pre-AKA.

**Vector 2 — Packetisation (circuit → all-IP).** GPRS/UMTS packet overlays, then EPS removes circuit switching; voice becomes IMS applications. Signalling migrates to IP transports (Diameter, GTP, SCTP, later HTTP/2 SBI). Security consequence: TB-3/TB-4 become engineered network-domain security problems (specification profiles vs. deployment realisation, Lesson 05), and TB-5 inherits interconnection-governance risk. Identity consequence: none directly; packetisation neither caused nor cured cleartext initial-attach disclosure.

**Vector 3 — Control/user-plane separation (entangled → split, then service-based).** LTE separates MME from SGW/PGW; 5GC formalises AMF/SMF (control) versus UPF (user) with PFCP control and SBI service interfaces. Security consequence: clearer ownership of signalling protection, new platform/discovery surfaces (NRF/SBI governance). Identity consequence: indirect but real — the serving control function (MME, then AMF) becomes the unambiguous owner of identity-request and temporary-identity policy.

**Vector 4 — Home-control strengthening and identity concealment (the decisive vector).** UMTS adds mutual authentication. LTE retains it and splits NAS/AS contexts. 5G SA adds: home-controlled AKA confirmation (AUSF), home-only SUPI de-concealment from SUCI, and service-based subscriber-data access (UDM/UDR). Only Vector 4 addresses the Lesson 01 bootstrap problem at its root — the permanent identity need no longer be presented in recoverable form before authentication. SUCI is therefore not one improvement among many; it is the architectural change that closes the classic false-cell identity-elicitation surface *as specified*, for SA-anchored registrations.

### 3.2 What did not change

- **Discovery precedes authentication** in every generation (Lesson 06). Broadcast-guided camping remains specification behaviour in 5G.
- **Temporary identities remain serving-scoped** and their linkability is a standing discipline problem (allocation lifetime, mappings custody, interworking translation).
- **Multi-generation estates persist.** NSA anchoring, inter-RAT mobility, and retained legacy admission mean earlier regimes remain reachable in most real path sets (Lesson 07).
- **TB-5 trust remains governance-shaped.** SEPP improves 5G inter-PLMN mechanics; roaming assurance still depends on partner configuration and agreements.

## 4. Architecture and Internal Working

### 4.1 Generation comparison (specification-provided properties)

| Property | 2G GSM | 3G UMTS | 4G LTE/EPS | 5G SA | 5G NSA (for contrast) |
| --- | --- | --- | --- | --- | --- |
| RAN shape | BTS + BSC (hierarchical) | NodeB + RNC (hierarchical) | eNodeB (flat) | gNodeB, optional CU/DU split | eNodeB master + gNodeB secondary |
| Core shape | MSC/VLR/HLR; SGSN/GGSN overlay | MSC/SGSN; HLR retained | MME/SGW/PGW; HSS | AMF/SMF/UPF; AUSF/UDM/UDR/NRF (SBI) | EPC (MME/HSS) governs |
| Permanent identity | IMSI | IMSI | IMSI | SUPI (usually IMSI form) | IMSI (EPS) |
| Presented at initial access | IMSI in cleartext under specified conditions | IMSI in cleartext under specified conditions (no valid TMSI) | IMSI in cleartext under specified initial-attach conditions (no valid GUTI) | SUCI (concealed SUPI) | EPS conditions |
| Temporary identity | TMSI | TMSI / P-TMSI | GUTI | 5G-GUTI | GUTI |
| AKA directionality | One-way | Mutual | Mutual | Mutual, home-confirmed | Mutual (EPS) |
| Signalling integrity | None (historically) | RRC integrity introduced | NAS + AS integrity | NAS + RRC integrity | EPS contexts |
| Home-only identity resolution | No | No | No | Yes (UDM de-conceals SUCI) | No |
| False-cell permanent-identity elicitation (as specified) | Possible under specified conditions | Conditioned on identity-request circumstances | Demonstrated under specified initial-attach conditions | Blocked by SUCI design | As LTE |
| Dominant residual research | Legacy-estate exposure | Fallback composition | Request policy; fallback; TB-3/4 config. | Provisioning; interworking; fallback; SBI governance | Anchoring classification |

*Table 1 — Specification-provided comparison. Deployment rows are added by assessment (provisioning, admission, transport profiles), never by generation label alone.*

### 4.2 Reading the table professionally

Three readings must be habitual:

1. **Column discipline:** a claim must name its column. "5G" spans two columns with opposite identity outcomes.
2. **Path discipline:** estates are sets of columns actually reachable (Lesson 07). The weakest reachable column governs worst-case TB-1 identity exposure for the affected population; the strongest governs nothing by association.
3. **Layer discipline:** Table 1 describes identity at TB-1/TB-4(home). TB-2/TB-3 transport assurance and TB-5 governance are orthogonal audited properties (Lesson 05) that generation transitions improved *mechanically* (better profiles available) without guaranteeing *realisation*.

### 4.3 Consequence chain for the IMSI-catcher subject

The classic threat required three composed conditions: (a) campable false cell under broadcast claims (all generations, Lesson 06); (b) UE presentation of recoverable permanent identity pre-AKA (GSM specified; LTE specified-under-conditions; 5G SA blocked by SUCI); (c) optionally, sustainable connection/ciphering weakness (GSM properties). Generational progress broke the chain at different links: UMTS mutual AKA broke (c)-style impersonation completion; LTE research showed (b) persisting despite AKA strength; 5G SA breaks (b) itself. Fallback/interworking configuration can re-supply (b) from an older column even inside a nominally 5G estate — the central residual finding pattern of modern assessments.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph V1["Vector 1: RAN flattening"]
        GSM["BTS+BSC"] --> UMTSR["NodeB+RNC"]
        UMTSR --> LTEE["eNodeB"]
        LTEE --> NRG["gNodeB (CU/DU optional)"]
    end
    subgraph V4["Vector 4: identity reform"]
        direction LR
        OW["GSM<br/>one-way AKA<br/>IMSI cleartext conditions"]
        MUT["UMTS/LTE<br/>mutual AKA<br/>IMSI conditions persist"]
        SUC["5G SA<br/>SUCI + home confirmation<br/>SUPI home-only"]
        OW --> MUT --> SUC
    end
    V1 ~~~ V4
    NOTE["Flattening changed the edge;<br/>only Vector 4 changed identity exposure"]
    V4 ~~~ NOTE
```

*Figure 1 — Two timelines that must not be merged: RAN/core modernisation proceeded continuously, while identity-concealment arrived discontinuously with 5G SA.*

```mermaid
flowchart TD
    CLAIM["Identity claim received"]
    PATH{"Name the path set:<br/>anchoring, RATs admitted,<br/>interworking, populations"}
    COL{"Select Table 1 column(s)<br/>actually reachable"}
    GRADE{"Grade per column:<br/>standardised / impl.-dependent /<br/>demonstrated / documented"}
    OWN{"Assign boundary (TB),<br/>adversary lane, owner"}
    REPORT["Report per population;<br/>no estate-wide verdict"]
    CLAIM --> PATH --> COL --> GRADE --> OWN --> REPORT
    PATH -->|"unknown"| REPORT
    REPORT -.->|"unknown path = ungraded claim,<br/>return for facts"| CLAIM
```

*Figure 2 — The Module 01 assessment discipline. Every later module's findings pass through this flow.*

## 6. Cellular Technologies Involved

- **Radio:** GSM TDMA, UMTS W-CDMA, LTE OFDMA, NR flexible-numerology OFDM. Radio evolution drives capacity/latency, not identity outcomes — a frequent misattribution to avoid.
- **Core transports:** SS7/MAP → Diameter/GTP/SCTP → HTTP/2 SBI. Each improves available domain-security mechanisms; realisation remains audited configuration (Lesson 05).
- **Service architectures:** circuit voice → IMS/VoLTE → VoNR; CSFB as transitional fallback (Lesson 07).
- **Deployment models:** appliances → NFV → cloud-native/segmented service-based cores; CU/DU and Open RAN disaggregation (Module 14). Virtualisation expands TB-2/TB-4 platform surfaces while leaving TB-1 ordering intact until SUCI.
- **Device estates:** multi-mode UE, USIM provisioning (including SUCI home-network public key), modem RAT/cipher policy — the third locus (besides specification and network configuration) where identity outcomes are decided.

## 7. Protocols and Interfaces

The interface map (Lesson 05) changes names across generations while preserving boundary roles; Table 1 in Lesson 05 is the normative cross-reference. Synthesis points for this lesson:

- **TB-1 (Um/Uu):** the only boundary where SUCI changes the game; everywhere else, generational change replaced mechanisms without altering the identity-presentation problem.
- **TB-3 (S1/NG-class):** AS-key delivery assurance follows AKA strength × transport realisation. Mutual AKA without TB-3 hygiene still leaves session-key exposure via infrastructure compromise (Adversary C) — a different finding from false-cell elicitation (B).
- **TB-4 (MAP→Diameter→SBI):** subscriber-data assurance migrates from closed-club assumption to engineered domain security; SEPP extends the idea inter-PLMN. Research attention follows the migration (Module 06).
- **TB-5 (interconnection/roaming):** governance remains the control; 5G improves mechanics (SEPP/SBI authorisation) without removing partner-trust fundamentals.

## 8. Authentication and Security Mechanisms

Consolidated across the module (detail: Module 04):

| Generation | AKA form | Integrity/ciphering posture (specified) | Identity-presentation protection |
| --- | --- | --- | --- |
| GSM | One-way challenge–response | Optional A5 ciphering; no integrity | None for permanent identity |
| UMTS | Mutual AKA | RRC integrity + ciphering | Temporary identity (TMSI); permanent still requestable |
| LTE | EPS-AKA (mutual) | NAS + AS integrity/ciphering contexts | GUTI; permanent requestable at initial attach under conditions |
| 5G SA | 5G AKA, home-confirmed | NAS + RRC integrity/ciphering | SUCI concealment + 5G-GUTI |
| 5G NSA | EPS-AKA (EPC-anchored) | EPS contexts | GUTI regime |

Two durable lessons: (1) authentication strength and identity concealment are independent properties — LTE proves strong AKA can coexist with identity disclosure; GSM proves one-way AKA compounds disclosure with impersonation risk. (2) SUCI is the only mechanism in the table that protects the *presentation* itself; all others protect subsequent exchanges or reduce presentation frequency.

## 9. Attack Surface Analysis

Final Module 01 surface register (each item owned by later modules):

1. **S-1 Legacy TB-1 composition (GSM/LTE columns):** specified pre-AKA identity conditions. Status: standardised (+ laboratory demonstration for LTE composition). Owners: Modules 02–05, 08, 15.
2. **S-2 Fallback/interworking re-supply:** configured paths into weaker columns (admission, steering, CSFB, NSA anchoring, EPS↔5GC mobility). Status: implementation-dependent; the dominant modern finding pattern. Owners: Lessons 07–08 synthesis; Module 05/08 analysis.
3. **S-3 SUCI realisation defects:** provisioning errors, null-scheme handling, modem/USIM implementation variance. Status: implementation-dependent research (Module 14). Never grade from specification alone.
4. **S-4 Temporary-identity linkability:** allocation discipline, paging behaviour, mapping custody incl. interworking translation. Status: mixed standardised/implementation; privacy research (Modules 02/09).
5. **S-5 TB-2/TB-3 infrastructure transport & platforms:** RAN/core domain security, virtualisation, O&M. Status: implementation-dependent (Adversary C). Owners: Modules 06/14.
6. **S-6 TB-4/TB-5 signalling & subscriber-data governance:** MAP/Diameter/SBI/SEPP assurance. Status: documented class (legacy) + implementation-dependent (modern). Owners: Modules 06/08/14.

Surfaces S-1…S-6 are reported separately, always. Estate-wide security adjectives ("5G estate = protected") are prohibited by this course's reporting standard.

## 10. Threat Model

Module 01 consolidated model (asset: permanent identity and linkability; secondary assets: session confidentiality/integrity, signalling/data integrity):

- **Adversary A (passive observer):** succeeds only where a reachable path presents recoverable/linkable identity (S-1/S-2/S-4). Defeated at presentation layer by correct SUCI (SA paths) plus temporary-identity discipline; unaffected by detection.
- **Adversary B (false cell):** requires camping (all paths) *and* a path whose pre-AKA conditions yield identity (S-1), or yields connection-resistance observations only (SA). AKA completion (iv) remains blocked without home material in mutual generations — claims must decompose (Lesson 03).
- **Adversary C (infrastructure/node compromise):** exploits S-5 (TB-2/TB-3 platforms/transport) for session/data impact at node scale.
- **Adversary D (signalling/data intruder):** exploits S-6 reachability/governance for population-scale identity/location abuse.
- **Class c (legitimate visited insider):** minimised by S-4/S-3 architecture (visited never holds SUPI), governed contractually; serving metadata irreducible.
- **Assumptions under test (the assessment checklist):** anchoring/path set verified; SUCI provisioning audited; admission/steering scope current; TB-2/3/4 domain profiles realised and monitored; TB-5 partners governed; temporary-identity/mapping custody disciplined.

## 11. Documented Vulnerabilities and Research

- **GSM specified weaknesses:** standardised; experimentally demonstrated identity elicitation/passive collection under laboratory and field research conditions. The historical baseline (Module 15, Lesson 02).
- **LTE initial-attach elicitation:** standardised conditions; laboratory demonstration by false base station in published research (mid-2010s onward), with follow-on mitigation/variance studies. Grade: experimentally demonstrated (lab); field prevalence implementation-dependent (Module 15, Lesson 03).
- **Downgrade/fallback composition research:** published threat-model and laboratory work composing selection steering with legacy identity conditions. Grade: mechanisms standardised; exploitability per deployment configuration.
- **SUCI/5G identity research:** specification analysis and implementation studies (provisioning pitfalls, residual linkability, interworking). Grade: standardised capability; residuals implementation-dependent (Module 15, Lesson 04; Module 14).
- **Signalling-interconnection abuse (SS7 class):** documented incident/research class at TB-5; modern Diameter/SBI equivalents are governance findings. Grade: documented class; per-estate prevalence requires evidence (Modules 06/08).
- **Negative results that matter:** no published consensus that correctly provisioned 5G SA with controlled fallback permits cleartext SUPI elicitation at TB-1. Absence of consensus is reported as such — neither proof of universal immunity (deployments vary) nor licence for speculation.

## 12. Offensive Security Research Perspective

This module teaches no offensive procedure. The research stance consolidated here:

1. Start from the path set (Figure 2), never from a device capability or a marketing generation label.
2. For each reachable column, cite the Stage-2/Stage-3 specification basis for identity presentation and AKA directionality (Modules 02/04 deepen clause-level work).
3. Decompose false-cell outcomes (camping/elicitation/connection/AKA) and grade each link separately; refuse composition by adjective.
4. Keep adversary lanes B/C/D/c separate in every artefact; correlation between lanes is a final, evidenced step (Module 11).
5. Treat negative/limiting results as publishable research: they bound claims and direct defensive investment (Module 15 case-study standard).

## 13. Defensive Security Analysis

Prioritised by surface ownership:

- **S-1 (specified legacy conditions):** retire or scope legacy columns (sunset/restricted admission where service obligations permit); enforce serving identity-request restraint in EPS/UMTS cores; maximise temporary-identity validity windows responsibly (Module 02).
- **S-2 (fallback re-supply):** admission policy + steering alignment + CSFB→IMS migration + SA migration off NSA anchors; voice-continuity and legacy-estate exceptions risk-accepted explicitly per population.
- **S-3 (SUCI realisation):** key-provisioning lifecycle under change control; conformance-minded USIM/modem acceptance; null-scheme policy reviewed (Module 14).
- **S-4 (temporary linkability):** allocation/reallocation discipline, paging minimisation, mapping-custody and translation-log governance.
- **S-5/S-6 (infrastructure & interconnection):** domain-security profiles verified by audit (certificates, authorisation, segmentation), SEPP/filtering governance, platform/O&M hardening, boundary-specific monitoring (Lessons 05/07).

Meta-control: the Figure 2 flow itself — path-set-first reporting with per-population grades — implemented as assessment methodology in Module 12 and evidence handling in Module 11.

## 14. Detection and Mitigation

Module 01 detection principles, consolidated for Module 10:

1. **Detect per boundary, corroborate across boundaries.** TB-1 broadcast/procedural observations (Lesson 06) gain confidence only with plan-data diffs, persistence, and core regime correlation (Lesson 07); TB-3/TB-4/TB-5 telemetry (Lesson 05) stands in its own lane.
2. **Confidence must be stated with confounders.** Temporary cells, optimisation, refarming, roaming presentation, and configuration change are standing alternative explanations; exclusion work is the finding.
3. **Passive adversaries are mitigated, not detected.** Where S-1/S-2 paths remain open, presentation-layer closure (SUCI/admission) outranks monitoring investment.
4. **Mitigation outranks detection, correctly ordered:** close specified surfaces (S-1/S-3) → shrink path sets (S-2) → govern linkability (S-4) → verify infrastructure/interconnection assurance (S-5/S-6) → operate corroborated detection for residual active anomalies (Module 10).

## 15. Research Exercise

Using only published specifications and Section 22 references:

1. Reproduce Table 1 from specifications (cite TS per cell-block: architecture 23.501/23.401/36.300/38.300 families; security 33.401/33.501; NAS 24.501). Flag any cell you cannot source as "unverified — requires clause check" rather than omitting it.
2. Decompose three claims into path sets and grades: (a) "LTE AKA security makes IMSI catchers impossible"; (b) "SUCI deployment makes the estate IMSI-catcher-proof"; (c) "RAN flattening improved subscriber privacy." For each, name the correct column(s), boundary, and evidence grade.
3. Draft a one-page assessment header for fictional Operator Fictional-01: path set (anchoring, admitted RATs, interworking, populations), per-path identity regime, open audit items (provisioning, TB-3/4 profiles, TB-5 governance). No verdict adjectives permitted.
4. Identify which of the four vectors (Section 3.1) each of five defensive actions belongs to, and justify the assignment in one line each.

## 16. Example Scenarios

Fictional **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only); fictional device **D-2001**.

### Scenario A — Three claims, three grades (analyst exercise, fictional estate)

Estate facts (fictional): SA in urban macro cells; NSA in a suburban ring; GSM admitted for a legacy meter fleet; CSFB disabled where VoLTE agreed. Claims: (1) "Urban SA handset users: cleartext SUPI elicitation blocked as specified; grade: standardised capability, provisioning audit pending." (2) "Suburban NSA users: EPS identity conditions apply; grade: standardised conditions, laboratory-demonstrated elicitation class." (3) "Meter fleet on GSM: legacy conditions apply during admitted operation; grade: standardised, risk-accepted per fleet population." **Lesson:** one estate, three correct sentences; any single-sentence verdict would be false.

### Scenario B — Vector misattribution corrected (fictional review)

A vendor deck credits "flattened AI-native RAN" with protecting subscriber identity. Review correction: flattening/virtualisation (Vectors 1/3) changed edge/platform surfaces; identity presentation protection came from Vector 4 (SUCI/home control) plus admission policy. The deck's claim is regraded *hypothetical as stated* pending path-set evidence. **Lesson:** name the mechanism that does the work.

### Scenario C — Negative result used correctly (fictional audit)

Operator Fictional-01's audit finds SUCI provisioning correct, SA anchoring verified in scope, no GSM admission for handset population, but TB-4 SBI authorisation gaps in a lab-to-production promotion path. Report: TB-1 identity finding *closed for scoped population*; TB-4 governance finding *open*, owner assigned. **Lesson:** a clean lane never launders an open lane.

### Scenario D — Module 01 exit check (fictional)

D-2001 (fictional) camps in NSA coverage, interworks idle-mode to EPS, later falls back under configured steering to GSM for a legacy service. At each step the analyst restates regime, identity form, and grade. **Lesson:** protection is episodic per path; the assessment follows the device through its path set (Module 09 develops privacy consequences; Module 02 the identity mechanics).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Anchoring | Core attachment governing the registration regime (EPC vs. 5GC) |
| Column discipline | Naming the exact generation/deployment column a claim refers to |
| CSFB | Circuit Switched Fallback (TS 23.272) — deliberate CS-domain voice downgrade |
| EN-DC / NSA | LTE-anchored dual connectivity; EPS identity regime applies |
| Fallback | Configured movement to a weaker-assumption RAT/regime |
| Path set | All regime paths reachable by a population (anchoring × RATs × interworking) |
| Registration model | Single vs. dual registration posture in EPS↔5GC interworking |
| Surface register (S-1…S-6) | This module's consolidated identity/infrastructure surfaces (Section 9) |
| Vector 4 | Home-control strengthening + SUCI concealment (the decisive identity reform) |
| Weakest-column rule | Worst-case exposure follows the weakest reachable regime column |

## 18. Technical Interview Questions

1. Reproduce Table 1 from memory for GSM vs. LTE vs. 5G SA: identity presented, AKA directionality, home-only resolution. Which single row changed the false-cell outcome, and why?
2. Explain the four vectors of change. Why did RAN flattening and packetisation *not* close cleartext identity presentation?
3. State the weakest-column rule and give a path-set example where it decides the grade.
4. LTE has mutual AKA yet demonstrated elicitation; 5G SA blocks elicitation. Reconcile via mechanism independence (authentication vs. concealment).
5. List surfaces S-1…S-6 with boundary, adversary lane, and primary control for each.
6. Why is "5G estate protected" a prohibited sentence in this course's reporting standard? Write the compliant replacement for a mixed SA/NSA/fallback estate.
7. Which assessment question must be answered before any identity grade is assigned? (Figure 2 flow.)

## 19. Knowledge Assessment

**Short answers:**

1. Which generation first specified concealment of the permanent identity, and by what mechanism?
2. In NSA, which column of Table 1 applies to identity?
3. Name the interface class that translates EPS↔5GC idle contexts.
4. Which TS anchors CSFB Stage 2, and which anchors 5GS procedures?

**Applied:**

5. Grade three claims with column, boundary, evidence grade, owner: (a) "Flattened RAN protects IMSI"; (b) "NSA district users enjoy SUCI protection"; (c) "Meter fleet retains GSM identity exposure by admitted configuration."
6. Using Figure 2, process the claim "the estate is IMSI-catcher-proof because it is 5G" step by step and produce the corrected report header (path set first, verdict last).

**Answer-key outline:** (1) 5G SA; SUCI. (2) LTE/EPS column. (3) N26 (MME–AMF interworking). (4) TS 23.272; TS 23.502. (5) (a) Unfounded attribution — Vector 1 does not address presentation; boundary TB-1; hypothetical as stated. (b) Category error — NSA = EPS column; TB-1 presentation unprotected under specified conditions. (c) Standardised; TB-1; admission-policy owner, population-scoped risk acceptance. (6) Path set → columns (SA/NSA/fallback) → per-column grades → lanes/owners → per-population report; estate-wide verdict refused.

## 20. Summary

Between GSM and 5G, cellular architecture flattened its RAN, packetised its core, separated control from user plane, and finally reformed identity handling itself. Only the last vector — mutual authentication maturing into home-confirmed AKA plus SUPI concealment as SUCI with home-only resolution — closed the classic false-cell identity-elicitation surface, and only for SA-anchored registrations. LTE demonstrated that strong authentication without concealment still leaks identity at initial access; GSM demonstrated the compounded cost of neither; NSA and configured fallback demonstrate that estates, not generations, carry exposure. Module 01 therefore ends with a reporting discipline rather than a verdict: enumerate the path set, select the reachable columns, grade per column and per population, assign boundary/lane/owner, and refuse estate-wide adjectives. Module 02 now opens the identity machinery itself — SIM/USIM, IMSI/IMEI/TMSI/GUTI/SUPI/SUCI — on this architectural foundation.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
2. 3GPP TS 23.502, *Procedures for the 5G System (5GS)* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/23502.htm
3. 3GPP TS 23.122, *Non-Access-Stratum (NAS) functions related to Mobile Station (MS) in idle mode* — https://www.3gpp.org/ftp/Specs/html-info/23122.htm
4. 3GPP TS 23.272, *Circuit Switched (CS) fallback in Evolved Packet System (EPS); Stage 2* — https://www.3gpp.org/ftp/Specs/html-info/23272.htm
5. 3GPP TS 23.401, *GPRS enhancements for E-UTRAN access; EPS Stage 2* — https://www.3gpp.org/ftp/Specs/html-info/23401.htm
6. 3GPP TS 23.003, *Numbering, addressing and identification* — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
7. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
8. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
9. 3GPP TS 36.300, *E-UTRA and E-UTRAN Overall description; Stage 2* — https://www.3gpp.org/ftp/Specs/html-info/36300.htm
10. 3GPP TS 38.300, *NR and NG-RAN Overall description; Stage-2* — https://www.3gpp.org/ftp/Specs/html-info/38300.htm

**Research context**

11. GSM/LTE false-base-station research, downgrade-composition research, SUCI implementation research, and signalling-interconnection research are reviewed with full, verified citations in Modules 06, 08, 14, and 15. No prevalence claim about any commercial network is made in this lesson.

---
