# Lesson 01: 5G Identity Protection in Depth - SUCI Deployment Considerations

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Distinguish SUCI capability (specified) from SUCI assurance (deployment-evidenced) and list the elements of the latter (anchoring, key identity, scheme policy, conformance, path closure, lifecycle).
2. Analyse the SUCI assurance chain link by link (personalisation → computation → resolution → policy → telemetry → audit) with failure modes and artefacts.
3. Evaluate scheme/null-policy considerations at governance level without construction detail.
4. Map deployment residuals to the observer-class residual matrix and to the Module 08 T-register (T05), stating grades.
5. Compare NSA/EPS/legacy path interactions with SA protections (episode scoping) as Advanced-5G subject matter.
6. Grade advanced SUCI claims (linkability, roaming privacy, interworking bypass) precisely.

## 2. Introduction

Module 02 Lesson 04 introduced SUPI/SUCI; Module 09 Lesson 03 studied its privacy research posture; this lesson is the deployment-engineering treatment the Advanced module exists for: what must be true, evidenced, and monitored for the specified concealment to deliver field value - and what remains open research. It stays at property level: no key formats, schemes' internals, or procedures appear.

## 3. Technical Background

### 3.1 Capability vs. assurance

Capability: TS 24.501/TS 33.501 define concealed presentation and home-only resolution. Assurance: the deployment actually provisions the intended home key material, enforces expected scheme handling, computes correctly across device classes, and retains the protection along all paths a population uses. Only the first is standardised; the second is audited.

### 3.2 Assurance chain (link view)

- **L1 Personalisation:** correct home public key + scheme configuration written to USIM; dual control; per-batch records.
- **L2 Computation:** USIM/ME compute per presentation; conformance per device class.
- **L3 Resolution:** UDM alone unwraps; resolution-failure telemetry; private-key custody (TB-4).
- **L4 Policy:** expected-scheme enforcement; null-concealment justification; UDM acceptance rules.
- **L5 Paths:** SA anchoring completion; fallback/interworking inventory; admission policy.
- **L6 Telemetry/audit:** batch-level failure analytics, scheme mix, path-transition volumes, 5G-GUTI lifetime distributions.

Weakest audited link determines field grade (Module 09 Lesson 03 rule).

### 3.3 Research considerations (graded)

- **Presentation linkability:** scheme/implementation-scoped empirical question (no position asserted here; Module 15 Lesson 04 record).
- **Provisioning errors:** recurring class; primary modern risk (I-grade).
- **Null-scheme policy:** governance decision with privacy consequence; audit item.
- **Downgrade/interworking:** path composition re-exposes EPS/GSM rows (S mechanisms + I reach).
- **Home concentration:** protection and custody risk (TB-4).
- **Device variance:** conformance-class scoped.

### 3.4 What SUCI does not change (rows restated once)

Location/metadata (Module 09 Lessons 01-02), temporary-identity linkage (ID-2), broadcast trust (T-1), AKA exchange protection (T-3 achievement separation), and custody classes (V/H/P/L). Advanced treatment means all rows together, per population, never an estate adjective.

## 4. Architecture and Internal Working

### 4.1 Assurance evidence package (what an assessor requests)

Per population: (E1) personalisation QA summary incl. key identity verification method and batch coverage; (E2) scheme policy statement incl. null-concealment justification and enforcement point; (E3) device-class conformance summary; (E4) SA anchoring evidence for the population; (E5) path/interworking inventory with exclusions; (E6) lifecycle telemetry summary (reallocation, paging, GUTI lifetimes); (E7) resolution-failure and scheme-mix analytics. Each element answers exactly one assurance claim; missing elements keep that claim open (not refuted).

### 4.2 Mapping evidence to grades

E1/E2/E4/E5 move the relevant I-grade rows toward verified; E6 addresses separate linkage rows; E7 is detection/quality signal, not proof. No single artefact upgrades the whole SUCI claim (weakest-link rule).

### 4.3 Interworking rows for Advanced analysis

SA protected presentation → EPS episode (IMSI/GUTI rows) → GSM episode (one-way rows). Each transition is a separate finding with owner (planning/voice/interworking). N26-class translation custody is a TB-4 privacy item (retention/access). The Advanced lesson treats these as *rows of one table*, not as refutations of the SA claim.

### 4.4 Open research questions (stated, not answered)

Scheme-level unlinkability properties under real-world observation; null-scheme acceptance prevalence; SUCI-handling defects across device classes; interworking translation retention practice. The course records their status as research-scoped (Module 15 Lesson 04) and asserts no results here.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph CHAIN["SUCI assurance chain"]
        direction LR
        L1["L1 Personalisation<br/>(key identity, scheme)"] --> L2["L2 Computation<br/>(device classes)"]
        L2 --> L3["L3 Resolution<br/>(home UDM, custody)"]
        L3 --> L4["L4 Policy<br/>(expected scheme, null rules)"]
        L4 --> L5["L5 Paths<br/>(SA, fallback, interworking)"]
        L5 --> L6["L6 Telemetry / audit"]
    end
    W["Field grade = weakest audited link"]
    CHAIN ~~~ W
```

*Figure 1 - Six-link assurance chain.*

```mermaid
flowchart TB
    subgraph OBS["Residual matrix (template)"]
        direction TB
        A1["A passive: no permanent disclosure; linkage residual"]
        B1["B false cell: P3-SA wall; fallback paths separate"]
        V1["V visited: SUPI excluded; serving metadata"]
        H1["H home: resolution custody governed"]
        P1["P platform: custody-dependent"]
        L1b["L lawful: legal-framework"]
    end
    NOTE2["Fill per population from artefacts, never from the generation label"]
    OBS ~~~ NOTE2
```

*Figure 2 - Residual matrix application template.*

## 6. Cellular Technologies Involved

SA registration (5GMM), AUSF/UDM home control, USIM concealment inputs, SEPP-mediated roaming, N26-class interworking, NSA anchoring, legacy RAT admission. All are 5G-era technologies; the lesson is their joint deployment posture.

## 7. Protocols and Interfaces

Verified anchors: TS 24.501 (presentation/procedures), TS 33.501 (security architecture), TS 23.501/23.502 (architecture/procedures), TS 29.500 (SBI realisation), TS 33.310 (PKI context), TS 23.122 (selection), TS 23.272 (CSFB lineage). No message contents are reproduced.

## 8. Authentication and Security Mechanisms

SUCI (presentation concealment), 5G AKA with home confirmation (exchange authenticity), temporary identities (routine pseudonymity), SEPP/TLS (inter-PLMN transport). Each row is independent: no mechanism's presence is evidence for another's. This independence is the lesson's governing principle and the repeated failure mode in secondary claims it corrects.

## 9. Attack Surface Analysis

- AS5-1 provisioning surface (L1/L4 artefacts).
- AS5-2 computation surface (L2 device classes).
- AS5-3 resolution/custody surface (L3; D/E lane).
- AS5-4 path surface (L5; composition).
- AS5-5 linkage surface (L6; ID-2).
- AS5-6 claim surface (ID-6 conflation).
- AS5-7 telemetry surface (E7 misuse as proof).
Controls in §13.

## 10. Threat Model

- **Adversaries:** A (passive; residual linkage), B (false cell; SA wall, fallback rows), C (node/transport custody), D (SBI/signalling reach), E (home store insider), F (device classes), plus configuration risk (paths, scheme policy).
- **Assets:** SUPI confidentiality outside home; linkage residuals; provisioning integrity; resolution custody.
- **Assumptions under test:** E1-E7 evidence elements; row independence; path inventory; lifecycle discipline.
- **Confounders:** interworking episodes, device mix, scheme differences, plan lag.

## 11. Documented Vulnerabilities and Research

- Standardised: concealment/home resolution (TS families).
- Demonstrated/analysed: provisioning pitfalls, scheme linkability analyses, downgrade compositions (Module 15 Lesson 04 record, scoped).
- Documented class: home/core custody incidents.
- Negative: no consensus permanent-SUPI recovery from correct SA presentation by radio observers/false cells.
- Implementation-dependent: every field-grade element.

## 12. Offensive Security Research Perspective

Questions (no procedures): Which link is unaudited? Which artefact would verify it? Which row does a claim actually concern? Which population? Which path? Which alternative explanation remains? The Advanced-level skill is holding six rows open simultaneously without letting any one close another by rhetoric.

## 13. Defensive Security Analysis

- L1/L4: personalisation QA (key identity), scheme policy enforcement, null justification.
- L2: device-class conformance scope.
- L3: UDM custody/access audit.
- L5: path closure inventory, admission policy, IMS voice.
- L6: telemetry with privacy-preserving aggregation.
- Claim layer: six-element gate (Module 09 Lesson 03) in every sentence.

## 14. Detection and Mitigation

Resolution-failure analytics by batch; scheme mix; NULL incidence; SA-EPS transition volumes; GUTI lifetime distributions; SBI/certificate anomalies. Mitigation order: provisioning → paths → lifecycle → custody → corroborated detection. Retest via E1-E7 refresh.

## 15. Research Exercise

1. For fictional Operator Fictional-01, assemble the E1-E7 evidence request list with owners (no procedures).
2. Fill the residual matrix for one population from available (fictional) artefacts; mark each cell verified/open.
3. Grade three claims: (a) "SUCI deployed so SA privacy verified"; (b) "SUCI unlinkability is impossible"; (c) "Interworking episodes are separate findings, not refutations".
4. Write the one-paragraph summary that a regulator could read without regrading: population, rows, grades, residuals, retest.

## 16. Example Scenarios

### Scenario A - Assurance package accepted

All E-elements provided for the SA handset population (fictional); claim graded as field-verified for that population; residual linkage rows listed as separate findings. **Lesson:** weakest-link rule satisfied with explicit row separation.

### Scenario B - Missing scheme policy

E2 absent: the concealment claim stays open; null-scheme question filed. **Lesson:** missing evidence keeps claim open, not refuted.

### Scenario C - Path bypass

NSA district inside "5G estate": separate row set, separate owner; SA claim scoped. **Lesson:** episode rows.

### Scenario D - Linkability overclaim repaired

"SUCI guarantees anonymity" corrected to per-class residual statement with lifecycle rows.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Assurance chain | Six links from personalisation to audit (§3.2) |
| Evidence element (E1-E7) | One artefact per assurance claim (§4.1) |
| Field grade | Deployment-evidenced level after audit |
| Null concealment | Presentation without concealment where policy permits (governance item) |
| Residual matrix | Per-observer-class remaining powers after SA protection |
| Weakest-link rule | Field grade determined by the weakest audited link |

## 18. Technical Interview Questions

1. Distinguish SUCI capability from assurance with one example each.
2. Name the six chain links and one failure per link.
3. Which evidence element addresses scheme policy, and what does its absence do to the claim?
4. Why does no single artefact upgrade the whole claim?
5. How are interworking rows reported relative to the SA claim?
6. Which residual rows remain after full SA assurance, per observer class?
7. Which open research question would change the matrix if resolved, and how?

## 19. Knowledge Assessment

**Short answers:**

1. Where is SUCI resolved?
2. Which artefact evidences key identity?
3. What does NULL acceptance affect?
4. Which lane owns UDM custody?

**Applied:**

5. Given (fictional): E1 yes, E2 yes, E3 open, E4 yes, E5 yes, E6 open, E7 partial - write the graded claim and the two open-item requests.
6. Grade "roaming SUCI privacy is stronger than home SUCI privacy" (hint: visited excluded; home governs).

**Answer-key outline:** (1) Home UDM, TB-4. (2) Provisioning QA summary w/ verification method. (3) Privacy policy compliance of presentation. (4) D/E platform/store lane. (5) Claim: presentation concealment field-verified with device-class scope pending; requests: E3 conformance summary, E6 lifetime telemetry. (6) Returned/misframed: visited exclusion is architectural; remaining privacy depends on home governance - not "stronger" by observer class without artefacts.

## 20. Summary

Advanced SUCI analysis is assurance engineering: six chain links, seven evidence elements, weakest-link grading, row independence, and path scoping. Capability is standardised; field value is evidenced. Residual linkage, metadata, custody, and interworking rows remain separate findings with owners. This lesson prepares Lessons 02-05 (roaming/interworking, slicing/cloud, Open RAN, 5G-Advanced/6G) which extend the same posture to infrastructure topics.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
2. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
3. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23501.htm
4. 3GPP TS 23.502, *Procedures for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23502.htm
5. 3GPP TS 23.003, *Numbering, addressing and identification* - https://www.3gpp.org/ftp/Specs/html-info/23003.htm
6. 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/29500.htm
7. 3GPP TS 33.310, *Network Domain Security (NDS); Authentication Framework (AF)* - https://www.3gpp.org/ftp/Specs/html-info/33310.htm
8. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* - https://www.3gpp.org/ftp/Specs/html-info/23122.htm

**Research context**

9. SUCI scheme-linkability analyses, provisioning-pitfall studies, and downgrade-composition research are reviewed with full, verified citations in Module 15 (Lesson 04). No scheme-specific linkage claim is asserted here.

---
