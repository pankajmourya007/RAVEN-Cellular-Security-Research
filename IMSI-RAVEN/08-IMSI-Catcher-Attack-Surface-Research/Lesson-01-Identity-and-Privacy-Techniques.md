# Lesson 01: Identity and Privacy Techniques — IMSI/SUPI Exposure and Temporary-Identity Weaknesses

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Record each technique class in the course's 13-field per-technique structure (definition through references).
2. Separate permanent-identity exposure techniques (T01, T05) from temporary-identity/linkage weakness techniques (T02–T04) and from custody-based classes (T06).
3. Grade each technique as theoretical, experimentally demonstrated, documented in real incidents, or standardised behaviour, with conditions attached.
4. State defender-observable indicators and operator detection methods per technique, and distinguish them from non-indicators.
5. Map techniques to identity surfaces (Module 02 ID-1…ID-6) and privacy properties (Module 02 Lesson 06).

## 2. Introduction

Module 02 gave the identities; Module 03–05 the false-cell and downgrade models; Module 04 the walls. This module now applies the master instruction's per-technique record to the documented technique families, one structure at a time, with evidence grading as its central discipline. This lesson covers the identity-and-privacy family.

## 3. Technical Background

The per-technique records below instantiate the course's 13-field structure for the identity-and-privacy family; grades follow the Module 03 evidence vocabulary.

### T01 — Permanent-identity exposure at initial access (IMSI presentation)

1. **Technique:** a false cell occupies the camped position and the UE presents its permanent identity during pre-AKA procedures.
2. **Underlying weakness:** identity presentation precedes authentication (ordering); cleartext presentation permitted in specified 2G/3G/4G initial-access circumstances.
3. **Affected generations:** GSM (specified), UMTS/LTE (conditional), 5G NSA (EPS column), 5G SA (blocked by SUCI as specified).
4. **Protocol/component:** NAS mobility-management identity procedures over Uu/Um; serving-node request policy; Module 01 phases P2–P3.
5. **Adversary objective:** learn the subscription's permanent identifier for targeting/linkage.
6. **Prerequisites (abstract):** campable environment; target in bootstrap state (no accepted temporary identity) or request-policy conditions; certified legacy columns reachable.
7. **Security assumptions involved:** broadcast-claim trust (T-1); bootstrap presentation trust (T-2); GSM network-authentication absence (T-3).
8. **Potential impact:** permanent-identity disclosure enabling correlation with other datasets; no credential compromise by itself.
9. **Evidence status:** **standardised** conditions; **experimentally demonstrated** in laboratory false-cell research (GSM extensively, LTE mid-2010s onward); field prevalence implementation-dependent. (Module 15 Lessons 02–03.)
10. **Defender indicators:** permanent-presentation rate anomalies at serving nodes; broadcast-plan inconsistency; P4-termination clusters near a claimed cell.
11. **Operator detection:** identity-request telemetry, plan-diff monitoring, corroborated multi-indicator workflow (Module 10).
12. **Mitigation:** SUCI presentation (SA), serving request restraint, context validity, admission/path closure, corroborated detection.
13. **Relevant research/specs:** TS 24.008/24.301/24.501 families; TS 33.401/33.501; Module 15 Lesson 03 record.

### T02 — Temporary-identity reuse / insufficient reallocation

1. **Technique:** passive observer links a UE across time/place via stable temporary identities (TMSI/GUTI/5G-GUTI).
2. **Underlying weakness:** lifecycle discipline is operator policy; reallocation frequency can be low.
3. **Affected generations:** all (2G–5G).
4. **Protocol/component:** serving-node allocation (VLR/SGSN/MME/AMF), NAS procedures.
5. **Adversary objective:** long-term tracking/linkage without permanent disclosure.
6. **Prerequisites:** passive vantage(s); valid temporary presentation; absence of reallocation.
7. **Assumptions involved:** temporary values unpredictable, fresh, scoped (T-4).
8. **Impact:** presence/linkability; privacy harm at scale.
9. **Evidence status:** **experimentally demonstrated** in studied deployments (paging/linkage measurements); prevalence implementation-dependent.
10. **Indicators:** stable temporary-value persistence in records (defender telemetry analogue: lifetime distributions).
11. **Detection:** lifecycle telemetry audits (reallocation triggers, lifetime distributions).
12. **Mitigation:** reallocation on attach/security events, unpredictability, paging hygiene, mapping minimisation.
13. **Specs/research:** TS 23.003/24.301/24.501; Module 09/15 privacy literature.

### T03 — Permanent-identity paging

1. **Technique:** the network pages an idle UE by IMSI/SUPI-class identity, disclosing it over broadcast channels.
2. **Underlying weakness:** paging-identity policy is configured; permanent paging defeats temporary privacy.
3. **Affected generations:** 2G–5G (where performed).
4. **Protocol/component:** RAN paging procedures under serving-core policy.
5. **Adversary objective:** passive disclosure of permanent identity and presence.
6. **Prerequisites:** none beyond passive reception; network behaviour.
7. **Assumptions:** paging uses temporary identity by policy (fails).
8. **Impact:** wholesale loss of temporary-identity privacy for affected population.
9. **Evidence status:** **documented** class in cellular privacy research; prevalence deployment-dependent.
10. **Indicators:** paging-identity type mix in operator telemetry; observed permanent paging by passive study.
11. **Detection:** paging record audits.
12. **Mitigation:** prohibit permanent paging outside justified exceptions; monitor.
13. **Specs/research:** NAS/paging families; Module 09/15.

### T04 — Paging/temporary correlation and metadata linkage

1. **Technique:** correlating paging events, mobility patterns, and metadata to build presence timelines, even without permanent disclosure.
2. **Underlying weakness:** inherent metadata emissions (paging, area updates, activity patterns); linking enabled by stable temporaries and overlapping observations.
3. **Affected generations:** all.
4. **Protocol/component:** idle-mode signalling, area updates, paging.
5. **Adversary objective:** location/behaviour inference.
6. **Prerequisites:** passive multi-vantage observation; baseline datasets.
7. **Assumptions:** temporary freshness/scope discipline limits linkage (partially).
8. **Impact:** privacy inference (location/activity), strengthened by IMSI↔IMEI association records.
9. **Evidence status:** **experimentally demonstrated** in measurement research; precision deployment-dependent.
10. **Indicators:** not adversary-visible at network; defender data uses transition/paging volumes.
11. **Detection:** aggregate transition analytics; privacy-preserving audits.
12. **Mitigation:** lifecycle discipline, paging hygiene, metadata minimisation (records), retention limits.
13. **Specs/research:** TS 23.122/36.304/38.304; Module 09.

### T05 — SUPI exposure via SUCI realisation defects

1. **Technique:** a provisioning/implementation defect (wrong home key, null scheme, computation defect) allows cleartext-class presentation or resolution failure that degrades privacy policy.
2. **Underlying weakness:** SUCI assurance is provisioning-bound; specification capability ≠ field realisation.
3. **Affected generations:** 5G SA only (where SUCI applies).
4. **Protocol/component:** USIM/ME concealment inputs; UDM resolution/scheme policy.
5. **Adversary objective:** regain permanent-identity disclosure against a nominally protected path.
6. **Prerequisites:** a defect exists (batch/policy/device class) and is reachable in the observation path.
7. **Assumptions:** home public key correct; null scheme disallowed; computation conformant (all under test).
8. **Impact:** as T01 for the affected population; policy failure.
9. **Evidence status:** **implementation-dependent research class**; no consensus general defeat of correct SA. (Module 14/15 Lesson 04.)
10. **Indicators:** resolution-failure rates by batch; null-scheme presentation rates.
11. **Detection:** SUCI telemetry (privacy-preserving), provisioning QA.
12. **Mitigation:** key identity verification at personalisation; scheme enforcement; conformance evidence.
13. **Specs/research:** TS 33.501; TS 24.501; Module 14.

### T06 — Association harvesting via custody records (infrastructure lane)

1. **Technique:** obtaining IMSI↔IMEI↔temporary bindings from records/insider/platform access rather than radio.
2. **Underlying weakness:** binding stores concentrate linkage; access governance may fail.
3. **Affected generations:** all.
4. **Protocol/component:** HLR/HSS/UDM/UDR, serving mapping stores, translation logs, registers.
5. **Adversary objective:** retrospective identification at scale.
6. **Prerequisites:** TB-4/TB-5 access position (Adversary D/E lanes) — NOT a false cell.
7. **Assumptions:** least privilege, audit, retention, segmentation hold (under test).
8. **Impact:** bulk linkage.
9. **Evidence status:** **documented incident class** for data/interface exposure; per-estate evidence.
10. **Indicators:** access anomalies, retention anomalies.
11. **Detection:** record auditing (Module 11).
12. **Mitigation:** minimisation, expiry, access control, audit.
13. **Specs/research:** Modules 01/04 records; Module 11 governance.

## 4. Architecture and Internal Working

The six techniques distribute across the course's model elements:

- **Presentation layer (TB-1):** T01 (permanent presentation), T05 (presentation-defect).
- **Temporary/linkage layer:** T02–T04 (lifecycle, paging, metadata).
- **Custody layer (TB-4/TB-5):** T06.

Reading the distribution is the lesson's analytical core: only two of six classes concern the false-cell permanent-identity mechanism this course is named for; three concern the *follow-on* linkage that survives even when permanent disclosure is blocked (5G SA estates remain ID-2/ID-3-relevant); one is an infrastructure class that must not be merged. A "complete" IMSI-catcher assessment addresses all six registers separately.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph PRES["Presentation (TB-1)"]
        direction TB
        T01["T01 IMSI at initial access"]
        T05["T05 SUCI defect (SA)"]
    end
    subgraph LINK["Temporary / linkage"]
        direction TB
        T02["T02 Temp reuse"]
        T03["T03 Permanent paging"]
        T04["T04 Metadata correlation"]
    end
    subgraph CUST["Custody (TB-4/TB-5)"]
        direction TB
        T06["T06 Binding records"]
    end
    PRES --> LINK
    CUST -.->|"retrospective join"| LINK
```

*Figure 1 — Technique distribution across layers. T06 joins T02–T04 retrospectively if custody fails.*

## 6. Cellular Technologies Involved

T01: GSM/UMTS/LTE/NSA (blocked SA). T02–T04: all. T05: SA. T06: all. Specification anchors per record (field 13).

## 7. Protocols and Interfaces

NAS mobility management (identity, paging, allocation) and RRC paging/broadcast families; home/serving data interfaces for T06. No message contents are reproduced (Module 06 treatment).

## 8. Authentication and Security Mechanisms

Techniques do not defeat AKA by themselves: T01 exploits pre-AKA presentation; T02–T04 concern post-AKA pseudonym/metadata; T05 concerns provisioning of presentation protection; T06 is outside the radio. The P4 wall and SUCI wall remain the reference architecture (Module 04 Lesson 06 Table §8).

## 9. Attack Surface Analysis

Mapping to Module 02 Lesson 05 register: T01→ID-1; T02/T03/T04→ID-2; T05→ID-3; T06→ID-5. T02/T04 compound with ID-4 (equipment association) where recorded. All technique records carry their lane; none changes another's lane.

## 10. Threat Model

- Adversary B enables/nears T01/T05; Adversary A enables T02–T04 passively; Adversaries D/E own T06. Defender assumptions: request restraint, lifecycle programme, provisioning QA, custody governance, and corroborated detection.
- Benign confounders for indicators: faults, maintenance, plan-lag, device mix (Module 03 Lesson 05 workflow).

## 11. Documented Vulnerabilities and Research

Field 9 *is* the record: T01 standardised+demonstrated (lab); T02 demonstrated (measurement); T03 documented class; T04 demonstrated (measurement); T05 implementation-dependent; T06 documented incident class. Negative records: no consensus SA cleartext-SUPI elicitation against correct provisioning; no consensus temporary-identity unlinkability without lifecycle conditions.

## 12. Offensive Security Research Perspective

The professional use of these records is defensive: read a claim, find its T-number(s), check field 9 grade and field 7 conditions, then route to the owner in field 12. No elicitation, harvesting, or linkage procedure is described in this course.

## 13. Defensive Security Analysis

Control priority across the family: close presentation (T01/T05: SUCI correctness, request restraint, path closure) → lifecycle/paging/metadata discipline (T02–T04) → custody governance (T06) → corroborated detection. Each control maps to exactly one register, consistent with Module 05 Lesson 06 row discipline.

## 14. Detection and Mitigation

Per record fields 10–11. Cross-cutting limit: passive classes (T02–T04) are prevention-weighted; active classes (T01/T05) have serving-node and plan telemetry; T06 is audit-driven.

## 15. Research Exercise

1. Complete a table: T-number | ID surface | adversary lane | evidence grade | owner. Justify each cell in one line.
2. Rewrite three claims into T-numbered form: (a) "LTE leaks IMSIs"; (b) "5G fixed tracking"; (c) "IMSI catchers read messages from records".
3. For T03, write the two-sentence operator audit question (paging type mix artefact, exception justification).
4. For T05, list the three provisioning artefacts and the failure signal each would produce.

## 16. Example Scenarios

Synthetic operator Fictional-01; synthetic SUPI `000000000000000`.

### Scenario A

A fictional LTE trace shows an identity response pre-NAS-security. Record: T01 with conditions (no valid context per trace), grade standardised+demonstrated-lab, owner serving policy/SUCI. **Lesson:** T-numbered grading replaces adjectives.

### Scenario B

A fictional SA trace shows SUCI-only presentation but a batch of resolution failures. Record: T05 (provisioning hypothesis) with resolution telemetry artefact. **Lesson:** SA defects are provisioning-shaped, not protocol-shaped.

### Scenario C

A fictional paging log shows permanent paging. Record: T03, owner paging policy. **Lesson:** one log line, one auditable control.

### Scenario D

A fictional report merges T06 record access with T01 radio elicitation. Correction: two records, two lanes, two owners. **Lesson:** lane merge is the recurring error the structure prevents.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Evidence grade (field 9) | Standardised / demonstrated / documented / implementation-dependent / hypothetical |
| Lane | Adversary class (A passive, B false cell, C node compromise, D signalling, E insider) |
| Register (ID-n) | Module 02 identity surface register |
| T-number | Per-technique record identifier in Module 08 |
| Temporary lifecycle | Reallocation/paging/mapping discipline (ID-2) |

## 18. Technical Interview Questions

1. Decompose T01 by achievement (i–iv): which are attained per generation?
2. Why do T02–T04 remain relevant in an SA estate where T01 is blocked?
3. What distinguishes T05 from T01 in evidence grading?
4. Why is T06 excluded from false-cell reporting?
5. Which fields make a technique record falsifiable?
6. Give one benign confounder each for T01's P4-cluster indicator and T04's transition analytics.
7. Which control ordering does the family imply, and why?

## 19. Knowledge Assessment

**Short answers:**

1. Which T-record addresses permanent paging?
2. Which T-record is SA-only?
3. Which register owns binding-store custody?
4. Which grade requires published reproducible conditions?

**Applied:**

5. Grade: (a) "IMSI presented pre-AKA in GSM" (standardised + demonstrated); (b) "GUTI stable for weeks in one studied MME" (implementation-dependent measurement); (c) "SUPI recovered from correct SA by radio" (rejected: no consensus, ceiling violation).
6. For fictional Operator Fictional-01, list the six T-registers with owner and one artefact each.

**Answer-key outline:** (1) T03. (2) T05. (3) ID-5 (T06). (4) Experimentally demonstrated (X). (5) As in the records; (c) is returned as over-ceiling.

## 20. Summary

The identity-and-privacy family comprises two presentation techniques (T01 permanent presentation, T05 SA concealment defects), three linkage techniques (T02 reuse, T03 permanent paging, T04 metadata correlation), and one custody class (T06). Each is recorded in the 13-field structure with an evidence grade and conditions, and mapped to the Module 02 register and adversary lanes. The family shows precisely why the course's "IMSI catcher" subject is multi-register: permanent disclosure and linkability are different harms with different controls, and custody breaches are a third. Lesson 02 applies the same structure to rogue-base-station techniques (impersonation and downgrade evidence).

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.008, *Mobile radio interface Layer 3 specification; Core network protocols; Stage 3* (Release 1999 onward) — https://www.3gpp.org/ftp/Specs/html-info/24008.htm
2. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
3. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
4. 3GPP TS 33.401, *SAE Security architecture* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
5. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
6. 3GPP TS 23.003, *Numbering, addressing and identification* (temporary identity structures) — https://www.3gpp.org/ftp/Specs/html-info/23003.htm

**Research context**

7. The primary literature behind T01–T06 (false-base-station studies, paging/linkage measurements, SUCI deployment analyses, interconnection/record incident reporting) is reviewed with full, verified citations in Module 15 (Lessons 02–06) and Module 09. No prevalence claim beyond studied deployments is asserted here.

---
