# Lesson 02: 5G Roaming, Interworking, and LTE-to-5G Transitions

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe 5G roaming architectures at property level: home-routed vs. local-breakout (LBO) user plane, SEPP-mediated inter-PLMN signalling, and the security roles of each element.
2. Compare security properties of roaming models: which entity sees which identity classes, key material locations, and trust boundaries crossed (TB-5).
3. Explain LTE-to-5G transitions: EPS↔5GS interworking (N26), NSA anchoring, single/dual registration models, and the identity-regime rows that apply in each episode.
4. Analyse SEPP's protection (TLS/authorisation/topology) and its limits (policy-dependent, gateway trust, no end-to-end guarantee beyond profiles) without operational detail.
5. Grade advanced roaming/transition claims (SUCI in roaming, SEPP end-to-end, interworking privacy) per row and population.
6. Produce the transition inventory a defender needs (per population: anchoring, interworking direction, voice mechanism, path set, row set).

## 2. Introduction

Roaming and interworking are where 5G's home-anchored guarantees meet other networks' policies and older systems' rows. The Advanced lesson applies the course's row discipline to these seams: each transition is an episode with an applicable regime, and each roaming model is a custody arrangement with named observers. No configuration is taught; the deliverable is a correct inventory and correctly scoped claims.

## 3. Technical Background

### 3.1 Roaming models (property level)

- **Home-routed (HR) user plane:** user traffic traverses the home network (home UPF), giving home operators visibility/control of traffic while visited provides access. Signalling crosses TB-5 via SEPP(s).
- **Local breakout (LBO):** user traffic exits at the visited network toward the data network; home retains authentication/authorisation control and signalling. Visited gains more user-plane visibility; home loses some.

Security reading per identity class: SUPI concealment (SUCI) is home-resolved in both models (visited never unwraps); authentication is home-confirmed in both; metadata custody differs (who sees what traffic context) and is a privacy row for assessment, not a law verdict. Neither model is "more private" without naming the observer class and data class.

### 3.2 SEPP (property level)

Inter-PLMN SBI mediation: TLS protection hop-by-hop, authorisation of inter-PLMN messages, topology hiding, and policy filtering. Limits: profiles must be configured (I-grade), the SEPP is itself a trusted component (custody), and no SEPP profile changes the AKA/SUCI rows (which are home-resolved regardless). SEPP strengthens TB-5 transport assurance; it does not make the visited network a home.

### 3.3 Transitions (rows per episode)

- **EPS→5GS (N26, single-registration or dual-registration models):** context translation; identity forms per side; SUCI applies only to 5GS registration episodes; EPS rows otherwise.
- **5GS→EPS:** reverse.
- **NSA anchoring:** EPS governs identity handling even with NR radio.
- **Voice:** EPS voice (VoLTE/CSFB) vs. 5G voice (VoNR/fallback) rows.

Every transition is a separate finding possibility: translation custody (TB-4 retention/access), presentation rows in each column, and voice-continuity path exposure.

### 3.4 Advanced claims and their grades

- "SUCI protects identity in roaming" → supported for presentation (S), with home resolution (S); visited metadata rows remain (I).
- "SEPP makes roaming end-to-end secure" → returned: hop-by-hop assurance with configured profiles; end-to-end identity remains AKA/SUCI's property, not SEPP's.
- "5G-to-LTE handover is transparent to privacy" → refuted per rows: EPS column applies during the episode (S mechanisms), transition reach I.
- "Roaming exposes SUPI to visited networks" → refuted: home-only resolution (S), absent provisioning defect (I).

## 4. Architecture and Internal Working

### 4.1 Reference architecture (blocks)

UE → visited gNodeB → visited AMF/SMF → (SEPP-V ↔ SEPP-H) → home AUSF/UDM → home policy. User plane: HR: visited UPF → home UPF → DN; LBO: visited UPF → DN. EPS interworking: AMF ↔ MME (N26-class) with SGW/PGW paths; NSA: eNodeB/EPC anchor.

### 4.2 Custody per roaming model

| Data class | HR custody | LBO custody |
| --- | --- | --- |
| SUPI (at presentation) | Concealed; home resolves | Concealed; home resolves |
| Authentication verdict | Home confirms | Home confirms |
| Temporary identity | Visited allocates local GUTI | Visited allocates local GUTI |
| Traffic context/metadata | Home UPF sees; visited access-side | Visited sees; home signalling only |
| Translation/mapping logs | Per deployment (TB-4) | Per deployment (TB-4) |

The table is the roaming privacy statement: identity rows constant, metadata rows model-dependent.

### 4.3 Transition inventory (defender artefact fields)

Population; anchoring (SA/NSA); interworking direction(s) and registration model; voice mechanism; admitted legacy RATs; per-episode row set; translation-custody retention; owner. One row per population - the Module 01 Lesson 08 flow applied to roaming.

### 4.4 SEPP assurance questions

Profile/certificate state; authorisation policy; topology-hiding configuration; logging/retention; peer policy agreements. Artefact-based, no procedures.

## 5. Architecture Diagram

```mermaid
flowchart LR
    UE["UE"] --> VG["Visited gNodeB"]
    VG --> VAMF["Visited AMF/SMF"]
    VAMF <-->|"SEPP-V ↔ SEPP-H (TB-5)"| HAMF["Home AUSF/UDM"]
    subgraph UP["User plane"]
        direction TB
        HR["HR: visited UPF → home UPF → DN"]
        LBO["LBO: visited UPF → DN"]
    end
    VG --> UP
```

*Figure 1 - Roaming blocks; signalling always crosses TB-5 via SEPP, user plane depends on model.*

```mermaid
flowchart TB
    subgraph TRANS["Transitions"]
        direction LR
        A["5GS episode (SUCI rows)"] <-->|"N26-class"| B["EPS episode (IMSI/GUTI rows)"]
        B <-->|"fallback"| C["GSM episode (one-way rows)"]
    end
    INV["Each arrow: translation custody + per-episode rows + owner"]
    TRANS ~~~ INV
```

*Figure 2 - Episode chain; protections are episodic.*

## 6. Cellular Technologies Involved

SA roaming (AMF/SMF/UPF, AUSF/UDM, SEPP), EPS roaming (MME/SGW/PGW, Diameter), interworking (N26), NSA anchoring, voice (IMS/CSFB). All are 3GPP-family technologies at property level.

## 7. Protocols and Interfaces

Verified anchors: TS 23.501/23.502 (architecture/procedures incl. roaming), TS 33.501 (security incl. SEPP), TS 24.501 (NAS), TS 29.500 (SBI), TS 33.310 (PKI), TS 23.272 (CSFB lineage), TS 23.122 (selection). No message contents are reproduced.

## 8. Authentication and Security Mechanisms

Home confirmation (AUSF/UDM) holds across roaming; SUCI resolution remains home; SEPP/TLS protects TB-5 transport; visited authentication material access is bounded by design. None of these protects EPS/legacy episode rows or metadata custody, which are separate rows.

## 9. Attack Surface Analysis

- AR-1 inter-PLMN transport/profiles (SEPP) - D lane.
- AR-2 translation custody (N26-class logs/mappings) - E lane.
- AR-3 path reversion (fallback episodes) - composition.
- AR-4 metadata custody per model (HR/LBO) - privacy row.
- AR-5 provisioning defects (SUCI keys) - I-grade.
- AR-6 claim errors (SEPP-as-end-to-end; visited-SUPI) - analyst.
Controls in §13.

## 10. Threat Model

- **Adversaries:** A (passive metadata/rows), B (false cell per column), C (node/transport), D (SEBI/interconnection reach), E (translation/store insider), F (device), plus configuration risk.
- **Assets:** SUPI confidentiality; metadata custody per model; translation-custody privacy; per-episode presentation exposure.
- **Assumptions under test:** SEPP profiles realised; translation retention bounded; path inventory current; provisioning verified; per-episode labels present in telemetry.

## 11. Documented Vulnerabilities and Research

- Standardised: SUCI/home-confirmation roaming retention (TS 23.501/33.501); EPS/legacy episode rows (TS 24.301/24.501, TS 33.401); SEPP architecture.
- Demonstrated/analysed: interconnection signalling exposure classes (D), SUCI deployment pitfalls, downgrade compositions (Module 15 record).
- Implementation-dependent: SEPP policy, translation retention, per-market path sets.
- Negative: no consensus SUPI exposure to visited networks on correct SA roaming; no consensus SEPP replaces end-to-end AKA/SUCI properties.

## 12. Offensive Security Research Perspective

Per claim: name the model (HR/LBO), the episode(s), the row set, the observer class, the artefact. Distinguish transport assurance (SEPP) from identity protection (AKA/SUCI) from metadata custody (model/policy). No procedure for accessing any of these is taught.

## 13. Defensive Security Analysis

- SEPP profile/certificate/policy verification by audit.
- Translation-custody minimisation/retention.
- Path inventory and admission/steering/IMS alignment.
- SUCI provisioning assurance (Lesson 01 chain).
- Metadata minimisation per model with legal basis (with counsel).
- Per-episode telemetry labelling for detection (Module 10 joins).

## 14. Detection and Mitigation

Signals: SEPP authorisation denials, certificate failures, translation-log access anomalies, SA-EPS transition volumes, resolution failures. Limits: faults/maintenance confound; passive metadata residuals are prevention-weighted. Order: path/provisioning -> custody -> telemetry.

## 15. Research Exercise

1. Build the transition inventory for fictional Operator Fictional-01 (five populations incl. two roaming partners) with owners.
2. For HR vs. LBO, complete the custody table from artefacts (fictional) and mark I-grade rows.
3. Grade four claims from §3.4 with row citations; then write their corrected one-sentence versions.
4. Draft SEPP assurance questions (five) with expected artifact per question.

## 16. Example Scenarios

### Scenario A - Roaming SA subscriber

Visited AMF relays SUCI; home confirms; local GUTI assigned; HR traffic via home UPF (fictional). Rows: identity concealed (S), metadata model-dependent (I). **Lesson:** identify the model in every metadata claim.

### Scenario B - N26 translation retention

Mapping logs retained beyond need: E-lane finding, retention remediation. **Lesson:** translation custody is a row.

### Scenario C - Voice fallback

VoNR unavailable → EPS/CSFB episodes: per-episode rows graded, owner voice/interworking. **Lesson:** episode scoping.

### Scenario D - SEPP overclaim

"Inter-PLMN end-to-end encryption" corrected: hop-by-hop TLS with policies; end-to-end identity protection is AKA/SUCI's property.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Home-routed user plane | Traffic traverses home network |
| LBO | Local breakout at visited network |
| SEPP | Inter-PLMN SBI security edge protection proxy |
| N26-class interworking | EPS↔5GS context procedures |
| Episode | Bounded regime period for row application |
| Transition inventory | Per-population record of anchoring, directions, voice, paths, rows |

## 18. Technical Interview Questions

1. Compare HR and LBO by identity rows and metadata rows.
2. What does SEPP protect, and what does it not?
3. Which rows apply during EPS sub-episodes of an SA roaming session?
4. How do single/dual registration models change the episode chain?
5. What artefact evidences translation-custody retention?
6. Which SUCI assurances remain home-owned in roaming?
7. Why is no roaming model "more private" without observer-class qualification?

## 19. Knowledge Assessment

**Short answers:**

1. Where is SUCI resolved in roaming?
2. Which interface family mediates inter-PLMN SBI?
3. Which model gives visited network more user-plane visibility?
4. Which registration models matter for transition inventories?

**Applied:**

5. Grade: (a) "SUPI never reaches visited network by design"; (b) "SEPP provides end-to-end identity protection"; (c) "fallback episode retains SA rows".
6. Write the transition-inventory row for a dual-registration roaming handset population (fictional fields).

**Answer-key outline:** (1) Home UDM (SD). (2) SEPP-mediated SBI (TS 29.500/33.501). (3) LBO. (4) Single- vs. dual-registration. (5) (a) Supported (S) absent provisioning defect; (b) Returned - SEPP is hop-by-hop; (c) Refuted - EPS column rows during episode. (6) Population; SA anchoring; N26 both directions; VoLTE/VoNR fallback; no GSM for this population; per-episode rows; translation retention; owner.

## 20. Summary

Advanced roaming analysis keeps three instruments apart: identity protection (home-anchored AKA/SUCI), transport assurance (SEPP profiles), and metadata custody (HR/LBO model and policy). Transitions are episodes whose rows must be inventoried per population. Claims are graded per row and returned when they conflate the three. Lessons 03-05 extend the posture to slicing/cloud, Open RAN, and 5G-Advanced/6G directions.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23501.htm
2. 3GPP TS 23.502, *Procedures for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23502.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
5. 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/29500.htm
6. 3GPP TS 33.310, *Network Domain Security (NDS); Authentication Framework (AF)* - https://www.3gpp.org/ftp/Specs/html-info/33310.htm
7. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/23122.htm
8. 3GPP TS 23.272, *Circuit Switched (CS) fallback in EPS; Stage 2* - https://www.3gpp.org/ftp/Specs/html-info/23272.htm

**Research context**

9. Roaming-security research, SEPP deployment analyses, and interworking privacy studies are reviewed with full, verified citations in Module 15. No prevalence claim is asserted here.

---
