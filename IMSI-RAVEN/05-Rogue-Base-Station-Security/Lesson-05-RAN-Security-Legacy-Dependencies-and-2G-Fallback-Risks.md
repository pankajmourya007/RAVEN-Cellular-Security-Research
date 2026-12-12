# Lesson 05: RAN Security, Legacy Dependencies, and 2G Fallback Risks

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe RAN-side security assurance (transport, platform, management plane, handover/key custody) as distinct from TB-1 presentation security, per boundary.
2. Model the legacy dependency chain: UE multi-mode capability → admitted RATs → anchoring/service-continuity choices → presentation conditions of the weakest column.
3. State the 2G fallback risk model in conjunct form and grade each element by evidence type (standardised / implementation-dependent / measured).
4. Explain why fallback risks are configuration and population facts rather than device properties, and why 2G sunset progresses unevenly.
5. Map RAN assurance and fallback controls to owners (RAN ops, core ops, planning, voice architecture, device policy) and artefacts.
6. Evaluate claims that "2G is the real risk" or "2G is gone in my market" precisely.

## 2. Introduction

Module 05 has so far treated rogue cells and impersonation at the presentation layer. Real networks, however, are meshes: the RAN edge terminates session security, relays identity signalling, transfers keys, and executes handovers inside a trusted operator domain; and every multi-mode device can, under configuration, be a participant in an older generation's procedures. Security failures in the resulting dependency chain rarely look like a single bug. They look like a conjunction of admitted capabilities and inherited assumptions.

This lesson formalises that chain. It separates the two questions a professional keeps apart: (1) is the legitimate RAN itself securely operated and integrated? (2) does the deployed path set drag modern subscribers back into legacy regimes? Neither question is a false-cell question, yet both determine false-cell impact.

## 3. Technical Background

### 3.1 RAN assurance domains (boundary-mapped)

- **Transport and peer security (TB-2/TB-3):** Abis/Iub/Iur, S1, NG, X2, Xn, F1 protection; certificates and profiles; segmentation.
- **Platform and management plane (TB-2):** baseband software integrity, O&M access control, update lifecycle, disaggregation (vCU/vDU/RU, Open RAN) supply-chain surface (Module 14).
- **Key custody and handover:** AS key delivery over S1/NG, NH-chain handover freshness, inter-node transfer custody (Module 04 Lesson 03 arrows).
- **Configuration truth:** plan data, steering, admission policy, interworking inventory (the evidence base for classifying any cell).

Assurance is evidenced by artefacts (profile audits, O&M logs, change records), not by vendor claims or generation labels.

### 3.2 Legacy dependency chain (model)

For a given population:

**LDC-1 Device capability:** which RATs the modem can use (T-7, per class).
**LDC-2 Admission:** which RATs/domains the network permits (policy).
**LDC-3 Anchoring/continuity:** SA vs. NSA, EPS interworking, CSFB vs. IMS voice.
**LDC-4 Steering:** broadcast priorities/offsets/PLMN lists and service triggers.
**LDC-5 Presentation conditions:** the weakest admitted column's identity rows.

Risk exists where LDC-1…LDC-4 jointly make LDC-5 reachable. Every element is documented or configurable; none requires adversary detail to audit. Removing one link (e.g., LDC-2 admission) suffices for the population; improving LDC-5 (SUCI on SA) protects only where the path stays SA.

### 3.3 2G fallback risk model

Conjunct statement for permanent-identity exposure via fallback:

**[device admits GSM] × [network admits GSM] × [steering/service lands there] × [GSM presentation conditions apply]**

Evidence per element:

- *Admits (device/network):* configuration/plan artefacts (implementation-dependent).
- *Lands:* transition telemetry, service-trigger records (measured per deployment).
- *Presentation:* GSM specified rows (standardised; Module 04 Lesson 01).

Grades therefore mix tiers by design: the final risk statement is *conditional-standardised* (standardised consequence under deployment-configured reachability), and must say so rather than asserting a universal "2G risk" figure. Market variation (sunset status, roaming agreements, machine estates) explains why 2G prevalence claims are per-population.

## 4. Architecture and Internal Working

### 4.1 RAN assurance workflow (defensive, artefact-based)

1. **Boundary inventory:** list every TB-2/TB-3 interface and peer relationship (backhaul, F1, fronthaul, X2/Xn, S1/NG, O&M).
2. **Protection verification:** for each, the realised profile/certificate/segmentation state (not merely the intended design).
3. **Custody review:** which nodes hold which key material, under which access model (Module 04 Lesson 03 arrows).
4. **Platform posture:** software inventory, patch state, O&M accounts, supply-chain attestations for disaggregated components.
5. **Change control:** plan/steering/admission changes reflected in authoritative data before they can create classification noise.

Each step produces an artefact suitable for Module 12 assessment.

### 4.2 Fallback-risk workflow

1. Enumerate LDC-1…LDC-4 per population (device class × admission × anchoring/voice × steering).
2. For each combination reaching a weak column, state LDC-5 rows and the population scope.
3. Attach telemetry (transition volumes, service triggers) to measure realised reach.
4. Record risk acceptance or remediation per population (admission, IMS, device policy), with sunset dependencies named.

### 4.3 What RAN assurance does and does not buy for IMSI-catcher defence

- **Buys:** integrity of the legitimate path's key custody, record trustworthiness for attribution (Module 03 Lesson 05), and resistance to Adversary C classes.
- **Does not buy:** TB-1 presentation protection (SUCI/admission/P3 discipline) or broadcast authenticity. Assurance and presentation closure are orthogonal; both are required and neither substitutes for the other.

### 4.4 Disaggregation note (forward reference)

CU/DU/RU and Open RAN splits multiply TB-2 interfaces (F1, fronthaul, O-RAN management/policy families). Assurance questions scale accordingly (Module 14), while the fallback model is unchanged (it lives at PLMN/RAT level, not at split topology).

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph CHAIN["Legacy dependency chain"]
        direction LR
        L1["LDC-1 Device capability (T-7)"]
        L2["LDC-2 Admission (policy)"]
        L3["LDC-3 Anchoring / voice continuity"]
        L4["LDC-4 Steering / service triggers"]
        L5["LDC-5 Weakest column presentation rows"]
        L1 --> L2 --> L3 --> L4 --> L5
    end
    REM["Remove any link → population protected<br/>(scope per link)"]
    CHAIN -.-> REM
```

*Figure 1 — The dependency chain with per-link owners implicit: device, admission, anchoring/voice, planning, presentation. Auditing walks the chain; remediation cuts it.*

```mermaid
flowchart TB
    subgraph RANASSUR["RAN assurance domains"]
        direction TB
        A1["Transport/peer (TB-2/TB-3)"]
        A2["Platform/O&M (TB-2)"]
        A3["Key custody/handover"]
        A4["Configuration truth (plan/steering/admission)"]
    end
    subgraph RESULT["Results"]
        B1["C-lane resistance"]
        B2["Attribution trustworthiness"]
        B3["Classification accuracy (L/R/C)"]
    end
    RANASSUR --> RESULT
    NOTE3["Not bought: TB-1 presentation protection<br/>(orthogonal control family)"]
    RESULT ~~~ NOTE3
```

*Figure 2 — Assurance outcomes vs. the orthogonal TB-1 family.*

## 6. Cellular Technologies Involved

- **2G GSM:** fallback destination rows; triplets; A5 classes; sunset programmes.
- **3G/4G:** interworking heritage and context transfer.
- **5G SA/NSA:** anchoring and IMS-vs-CSFB choice.
- **RAN platforms:** disaggregated architectures, virtualisation, O&M stacks.
- **Selection:** TS 23.122/36.304/38.304 rules shaping landing.

## 7. Protocols and Interfaces

Boundary table (research level): Abis/Iub/Iur (TB-2), F1/fronthaul (TB-2), S1-MME/S1-U/X2 (TB-3/TB-2), N2/N3/Xn (TB-3/TB-2), S6a/Nudm-Nausf (TB-4), MAP/Diameter/SBI roaming (TB-5). Full protocol-security treatment is Module 06; this lesson assigns assurance questions to each.

## 8. Authentication and Security Mechanisms

- Legitimate-path mechanisms: mutual AKA per regime; domain/peer protection per profile; key freshness per handover design.
- Fallback-path mechanisms: the weaker column's mechanisms apply (GSM one-way etc., Module 04).
- Assurance mechanisms: configurations, certificates, access control, monitoring, and change governance (defender-side) that determine whether specified protections are realised.
- Nothing in the fallback chain changes the AKA cryptography; it changes *which* cryptography runs.

## 9. Attack Surface Analysis

1. **RA-1 Transport/peer exposure (TB-2/TB-3).**
2. **RA-2 Platform/O&M exposure (TB-2), incl. disaggregated components.**
3. **RA-3 Key-custody exposure (arrows; TB-3/TB-4).**
4. **RA-4 Fallback reachability (LDC chain).**
5. **RA-5 Configuration-truth failure (plan/steering staleness) degrading classification and detection.**
6. **RA-6 Device-policy variance (T-7).**

All six are owned outside TB-1; none is a false-cell mechanism. Their inclusion prevents the classic error of answering an IMSI-catcher question with a RAN-hardening answer (or vice versa).

## 10. Threat Model

- **Adversary B (false cell):** exploits fallback reachability (RA-4) and weak-column presentation; does not touch RA-1…RA-3.
- **Adversary C (compromised legitimate):** exploits RA-1…RA-3 (node, transport, platform, custody).
- **Adversaries D/E:** RA-3 and configuration stores (TB-4/TB-5).
- **Adversary F/T-7:** RA-6 device policy.
- **Configuration/planning risk:** RA-5 (stale truth) degrades both classification and detection accuracy.
- **Assumptions under test:** interface inventory complete; profiles realised; custody access governed; admission/steering current; device classes scoped; sunset plan current.

## 11. Documented Vulnerabilities and Research

- **Standardised:** GSM column rows; interworking mechanisms; selection rules.
- **Demonstrated (lab/field-class):** false-cell presentation in LTE labs; RAT-transition measurements; paging/linkage measurements.
- **Implementation-dependent:** transport-profile realisation, O&M exposures, per-market fallback reach, device policy.
- **Documented incident class:** compromised legitimate node and signalling interconnection abuse (C/D lanes) reported in operator/regulator/vendor records.
- **Negative record:** no consensus content-decryption via fallback into mutual regimes; no consensus that RAN hardening reduces TB-1 presentation yield.

## 12. Offensive Security Research Perspective

Analytical questions only:

1. Which boundary does the claim concern (TB-1 presentation vs TB-2/TB-3 assurance vs TB-4/5 custody)?
2. Which LDC link does a fallback claim actually evidence?
3. Which artefact proves a protection is realised (profile, certificate, segmentation, log)?
4. Which population scope applies?

## 13. Defensive Security Analysis

- **RAN assurance:** verified transport profiles, O&M least privilege, platform patch discipline, custody governance, disaggregation supply-chain review.
- **Fallback risk:** admission restriction/sunset, IMS voice, steering alignment, device-class policy, per-population telemetry.
- **Configuration truth:** plan/steering/admission change control as a security control.
- **Orthogonality discipline:** each finding names its boundary and owner; no cross-credit.

## 14. Detection and Mitigation

- **Signals:** association/profile anomalies (RA-1), O&M access anomalies (RA-2), key-delivery relationship changes (RA-3), RAT-transition volumes (RA-4), plan diffs (RA-5).
- **Limits:** faults, maintenance, coverage, and device mix confound; corroboration per Module 03 Lesson 05 workflow.
- **Mitigation order:** admission/path closure → presentation closure → custody/transport assurance → platform hardening → telemetry.

## 15. Research Exercise

1. Complete the assurance-domain table with artefact per domain and boundary per domain.
2. For a fictional estate (SA handsets, NSA district, GSM fleet, CSFB legacy, CU/DU split), enumerate LDC links and mark standing links; list remediation options with service trade-offs.
3. Rewrite three claims: (a) "2G is the whole risk"; (b) "our RAN hardening stops IMSI catchers"; (c) "2G is gone, so fallback is moot". Each: boundary, evidence, grade.
4. Draft the five fallback-risk questions for a fictional operator assessment interview (admission, anchoring/voice, steering, device scope, telemetry).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Two findings, two owners

Fictional review finds (a) expired certificate on a redundant S1 transport link and (b) GSM fallback admitted for a handset fleet. Findings: (a) TB-3 assurance, C-lane, transport owner; (b) LDC-2/LDC-5 fallback reach, admission/planning owner. Neither resolves the other. **Lesson:** orthogonal controls reported separately.

### Scenario B — Sunset scoping

Fictional market completes 2G sunset for consumer handsets but retains GSM for machine estate. Fallback risk statement scopes populations; no estate-wide claim. **Lesson:** prevalence is per-population by construction.

### Scenario C — Assurance does not imply presentation closure

Fictional operator's RAN passes transport/O&M assurance review; SA provisioning audit remains open. Report states both; no credit transfer. **Lesson:** TB-2 is not TB-1.

### Scenario D — Plan truth failure

Stale plan data produces false positives in cell classification and hides one real anomaly. Remediation: plan-currency SLA. **Lesson:** RA-5 is a detection control failure, not a rogue-BTS event.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| LDC-1…LDC-5 | Legacy dependency chain links (capability, admission, anchoring/voice, steering, presentation) |
| RAN assurance domains | Transport/peer, platform/O&M, key custody, configuration truth |
| Conditional-standardised risk | Standardised consequence under deployment-configured reachability (§3.3) |
| Orthogonality | Independence of TB-1 presentation controls and TB-2/3 assurance controls |
| Sunset scoping | Population-limited removal of legacy columns |

## 18. Technical Interview Questions

1. Distinguish TB-1 presentation security from TB-2/TB-3 RAN assurance with one owner and one artefact each.
2. Walk the LDC chain for a roaming handset in a mixed market; where can each link be cut?
3. Why is 2G fallback risk conditional-standardised rather than implementation-dependent simpliciter?
4. What does a compromised legitimate RAN node hold that a false cell does not?
5. Which telemetry measures realised fallback reach?
6. How do CU/DU/RU disaggregation and Open RAN change assurance questions but not the fallback model?
7. Write the two-sentence correct response to "RAN hardening stops IMSI catchers".

## 19. Knowledge Assessment

**Short answers:**

1. Name the four RAN assurance domains.
2. Name the five LDC links.
3. Which adversary class owns key-custody exposure?
4. Which column's rows apply during GSM fallback?

**Applied:**

5. Classify: (a) F1 transport without protection; (b) idle reselection mass event post steering change; (c) O&M shared credentials at a gNodeB; (d) IMSI presented in a GSM voice episode.
6. Write the 150-word fallback-risk statement for fictional Operator Fictional-01 with population scoping and grades.

**Answer-key outline:** (1) Transport/peer; platform/O&M; key custody; configuration truth. (2) Device capability; admission; anchoring/voice; steering; presentation. (3) Adversary C (with D/E adjacent). (4) GSM rows. (5) (a) TB-2 assurance; (b) LDC-4 measured; (c) TB-2 platform; (d) LDC-5 standardised. (6) Population-scoped: handset SA (presentation closed, provisioning state), NSA district (EPS rows), GSM fleet (fallback conjuncts), CSFB paths; evidence tiers named; owners listed; no estate adjective.

## 20. Summary

RAN assurance and fallback reach are orthogonal, owner-separated control families: the first determines whether the legitimate path is trustworthy and attributable, the second whether modern subscribers are pulled into legacy presentation regimes. The LDC chain enumerates every auditable link; 2G fallback risk is a conditional-standardised statement requiring per-population scoping. Lesson 06 closes Module 05 with the consolidated LTE-vs-5G evidence-graded comparison.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.102, *3G security; Security architecture* (UMTS/GSM regime rows) — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
2. 3GPP TS 33.401, *SAE Security architecture* (EPS rows) — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (SA rows) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* (selection) — https://www.3gpp.org/ftp/Specs/html-info/23122.htm
5. 3GPP TS 36.304, *UE procedures in idle mode* (LTE) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
6. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* (NR) — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
7. 3GPP TS 23.272, *CS fallback in EPS; Stage 2* (voice interworking heritage) — https://www.3gpp.org/ftp/Specs/html-info/23272.htm

**Research context**

8. RAN-assurance incident records, fallback-measurement studies, and downgrade-composition research are reviewed with full, verified citations in Modules 08, 10, 11, 14, and 15. No prevalence claim is asserted here.

---
