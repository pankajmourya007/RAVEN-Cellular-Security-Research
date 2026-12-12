# Lesson 06: Identity Allocation, Home Networks, and Privacy Properties

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe identity allocation end-to-end: numbering governance (IMSI/MCC/MNC/MSIN; IMEI/TAC), operator personalisation, home-record creation, and serving-node temporary allocation.
2. Explain the home network's custody role across HLR → HSS → UDM/UDR evolution, including SUCI resolution custody and authentication-data generation.
3. Apply formal privacy properties — unlinkability, transparency, intervenability (in the Pfitzmann–Hansen sense used in privacy literature) — plus confidentiality/integrity of bindings, to cellular identity mechanisms.
4. Evaluate allocation policies (MSIN structure, temporary-value generation, mapping retention) as privacy controls with audit artefacts.
5. State the privacy limits imposed by legitimate functions (lawful interception obligations, billing, safety) at architectural level, without operational detail, and their governance boundaries.
6. Produce a Module 02 exit assessment: per-identity typing, custody map, allocation-policy audit questions, and graded residual risks.

## 2. Introduction

Mechanisms do not allocate themselves. Behind every IMSI sits a numbering decision; behind every GUTI sits an allocation policy; behind every record sits a home database with custodians, retention rules, and access paths. IMSI-catcher research that stops at radio procedures misses the layer where much privacy is won or lost: *allocation and custody governance*.

This closing lesson of Module 02 joins the identity mechanics (Lessons 01–05) to their administrative reality — who assigns what, who stores which bindings, how long, under whose access — and to the formal privacy vocabulary needed to state claims precisely in Modules 09–12.

## 3. Technical Background

### 3.1 Allocation governance layers

- **International/national numbering:** MCC allocation (ITU framework) and MNC assignment (national regulators) bound the IMSI prefix space. TAC allocation for equipment types operates through the GSMA-administered regime (Lesson 02). These layers decide *who may issue* identities in a range — they do not assign individual subscribers.
- **Operator MSIN/subscription allocation:** the issuing operator assigns MSINs (and the associated home record, credentials, service profile) to subscriptions. Allocation structure (sequential blocks, randomisation, pooling across segments) is operator policy within numbering constraints, with churn/recycling considerations over decades-long estates.
- **Personalisation:** identities/credentials/policy data are written to modules under controlled conditions (Lesson 01), binding subscription ↔ module ↔ home record.
- **Serving allocation:** VLR/SGSN/MME/AMF create temporary identities and mappings at registration time (Lesson 03) — high-frequency allocation under serving-node policy, distinct governance from permanent assignment.

Each layer has different actors, timescales, and audit artefacts. Findings must name the layer: "predictable MSINs" (operator allocation) and "predictable GUTIs" (serving allocation) are different findings with different owners.

### 3.2 Home networks: HLR → HSS → UDM/UDR

Evolution of the authoritative subscriber store (Module 01 Lesson 04):

- **HLR (2G/3G):** permanent record + AuC credential generation; MAP-served.
- **HSS (4G):** unified CS/PS profile authority; Diameter-served (S6a); authentication-vector generation for EPS-AKA.
- **UDM/UDR (5G SA):** access/credential logic (UDM) split from stored structured data (UDR); SBI-served; home-only SUCI de-concealment; AUSF-partnered home-confirmed AKA.

Invariant across evolution: the home network is the *only* party holding both permanent identity and long-term credential, everywhere resolving permanent forms. Serving networks operate on temporary/concealed forms plus home-issued material. Privacy architecture is therefore custody architecture: SUCI strengthened it (visited exclusion from SUPI); virtualisation re-platformed it (TB-4 governance, Module 14).

### 3.3 Formal privacy properties (applied vocabulary)

Following established privacy-terminology usage (Pfitzmann & Hansen), adapted to cellular identity:

- **Unlinkability:** for an observer class, identity values/episodes cannot be linked beyond intended scope. Cellular instances: temporary-identity unlinkability (Lesson 03 conditions); SUCI presentation unlinkability (conditional); cross-RAT/cross-operator unlinkability (path-set dependent).
- **Transparency:** data subjects (and auditors) can know what is collected, where bindings reside, and under what policy. Cellular instances: allocation-policy disclosure to auditors, mapping-custody inventories, retention schedules. Opacity is itself a finding.
- **Intervenability:** subjects can influence/correct data concerning them (correction, deletion subject to legal retention, redress). Cellular instances are constrained by billing, safety, and lawful-interception law — intervenability is partial by design and must be honestly scoped.
- **Binding confidentiality/integrity (supporting properties):** temporary↔permanent mappings and IMSI↔IMEI bindings must remain secret from unauthorised parties and accurate for authorised ones. Most TB-4/TB-5 findings are binding-property failures.

## 4. Architecture and Internal Working

### 4.1 Allocation flows (conceptual)

**Permanent assignment (slow timescale):** numbering authority → operator block → subscription creation (home record + credential binding) → personalisation to module → entitlement to present. Recycling/retirement closes the loop under operator/regulator rules.

**Temporary allocation (session timescale):** registration event → serving-node value generation → mapping creation (temporary ↔ subscriber context) → delivery inside protected signalling → routine use → reallocation/invalidation → mapping retirement (retention-bounded).

**Equipment allocation (manufacture timescale):** TAC grant per device type → manufacturer serialisation → device custody → register status lifecycle (activation, barring) independent of subscription churn.

### 4.2 Custody map (who can link what)

| Binding | Custodians | Observer classes excluded (by design) | Failure effect if leaked |
| --- | --- | --- | --- |
| IMSI/SUPI ↔ person/subscriber account | Home operator (contractual identity) | All radio adversaries (A/B) on protected paths | Targeting disclosure |
| Temporary ↔ permanent (serving scope) | Serving node; translation functions | A/B (when lifecycle disciplined) | Retrospective session linkage |
| Temporary ↔ permanent (translated) | Interworking functions; both serving sides | A/B | Cross-regime linkage |
| IMSI/SUPI ↔ IMEI (association window) | Home/serving records; registers | A/B (post-activation placement) | Device↔person association graphs |
| SUCI → SUPI resolution capability | Home UDM only | Visited, A, B | Bulk permanent disclosure (TB-4 lane) |

### 4.3 Retention, minimisation, and legitimate-function tension

Bindings exist because networks must bill, route, secure, and comply with law. Privacy engineering therefore optimises *scope, lifetime, access, and auditability* of bindings rather than their abolition:

- Minimise fields joined per purpose (identity-type discipline, Lesson 05).
- Bound mapping retention to operational necessity (temporary mappings retire with context; translation logs expire).
- Govern access by role with immutable audit (TB-4 controls).
- Scope lawful-interception and safety obligations through legal process frameworks — architectural facts for assessors (what *may* be collected) without operational detail (how it is executed), treated in Module 11 boundaries.

Unbounded retention converts every historical passive observation into retrospectively linkable data (Adversary A gains from D/E leakage years later). Retention is thus a forward-looking security control, audited as such.

## 5. Architecture Diagram

```mermaid
flowchart TB
    subgraph GOV["Allocation governance (slow)"]
        direction LR
        NUM["Numbering authorities<br/>MCC / national MNC / TAC regime"]
        OP["Operator allocation<br/>MSIN & subscription creation"]
        PERS["Personalisation<br/>module binding (Lesson 01)"]
        NUM --> OP --> PERS
    end
    subgraph HOME["Home custody (HLR → HSS → UDM/UDR)"]
        direction LR
        HREC["Permanent record<br/>IMSI/SUPI + credentials"]
        RES["Resolution authority<br/>incl. SUCI de-concealment (5G)"]
        HREC --- RES
    end
    subgraph SERV["Serving allocation (fast)"]
        direction LR
        TEMP["Temporary values<br/>TMSI / GUTI / 5G-GUTI"]
        MAP3["Mapping store<br/>retention-bounded"]
        TEMP --- MAP3
    end
    PERS --> HREC
    HREC <-->|"vectors / context (TB-4/TB-5)"| SERV
    MAP3 -.->|"retrospective linkage risk<br/>if retained/leaked"| RISK["Linkability exposure"]
```

*Figure 1 — Three allocation timescales. Slow governance decides who may issue; home custody decides who can resolve; fast serving allocation decides observer unlinkability. Audit each timescale separately.*

```mermaid
flowchart LR
    subgraph PROPS["Privacy properties (audited per population)"]
        direction TB
        UNL["Unlinkability<br/>episodes not joinable<br/>by observer class"]
        TRA["Transparency<br/>custody/retention/policy known<br/>to auditors/subjects"]
        INT["Intervenability<br/>correction/redress within<br/>legal retention bounds"]
        UNL --- TRA --- INT
    end
    MECH["Mechanisms: SUCI, temporary lifecycle,<br/>minimisation, retention, access audit"]
    MECH --> PROPS
```

*Figure 2 — Property layer. Mechanisms (Lessons 02–05) deliver properties only under allocation/custody governance; Module 09 evaluates them against tracking threat models.*

## 6. Cellular Technologies Involved

- **Numbering plans:** TS 23.003 structures under ITU/national/GSMA-ecosystem governance (Lesson 02).
- **Subscriber-data systems:** HLR (MAP), HSS (Diameter), UDM/UDR (SBI) evolution with invariant home-authority role (Module 01 Lesson 04).
- **Serving allocation engines:** VLR/SGSN, MME, AMF temporary-identity generation and mapping stores; interworking translation functions.
- **Equipment registers:** EIR-lineage functions and modern equipment-status services (TB-4/TB-5 governance).
- **Virtualised custody:** cloud-native UDM/UDR and serving functions inherit platform/SBI governance requirements (Module 14); allocation *policy* is unchanged by platform, allocation *attack surface* grows.

## 7. Protocols and Interfaces

| Flow | Interfaces (research level) | Custody crossing |
| --- | --- | --- |
| Permanent record fetch / vector delivery | MAP (2G/3G); Diameter S6a (LTE); SBI Nudm/Nausf (5G) | TB-4, TB-5 roaming |
| SUCI resolution | UE→AMF (opaque) → AUSF/UDM (home) | TB-1 concealed → TB-4 home-only |
| Temporary allocation delivery | NAS inside security activation (TS 24.008/24.301/24.501 families) | TB-1 protected delivery |
| Context transfer | MAP retrieval; MME relocation; AMF interworking (N26-class) | TB-4 (incl. translation custody) |
| Register status checks | Equipment-identity procedures + register interfaces | TB-4/TB-5 governance |

Protocol weakness analysis is Module 06; evidentiary handling of the resulting records is Module 11. This lesson fixes allocation/custody semantics those modules depend on.

## 8. Authentication and Security Mechanisms

- **Allocation integrity:** permanent assignment binds identity↔credential↔module. Integrity failures (wrong binding, duplicate issuance, recycling errors) manifest as authentication anomalies and privacy misattribution — detected via AKA-failure and resolution-failure analytics scoped by allocation batch (privacy-preserving aggregates).
- **Home-confirmed authentication (5G):** AUSF confirmation strengthens binding integrity in roaming by preventing visited unilateral assertion (Lesson 04).
- **Temporary-allocation security:** unpredictability (generation quality), scope enforcement (validity windows/domains), and delivery protection (post-AKA confidentiality) are the three mechanism-level controls; all are policy-realised (Lesson 03).
- **Custody security:** home/serving stores require confidentiality, integrity, role-based access, and audit — classic TB-4 data-protection applied to identity bindings (Module 14 platform depth).

## 9. Attack Surface Analysis

Allocation/custody surfaces (extends Lesson 05 register):

1. **AL-1 Allocation predictability (permanent layer).** Structured MSIN assignment enabling census/existence inference by observers who learn fragments. Impact: targeting priors. Owner: operator numbering policy. (No enumeration procedures taught.)
2. **AL-2 Temporary-allocation predictability/staleness.** Serving-layer analogue (Lesson 03 F-2/F-3). Owner: serving-node policy/implementation acceptance.
3. **AL-3 Binding-store concentration (TB-4/TB-5).** Home records, serving mappings, translation logs, equipment registers. Lanes D/E/class-c. Bulk linkage impact. Owner: data governance + platform security.
4. **AL-4 Retention overreach.** Indefinite mapping/log retention retrospectively arms passive datasets. Owner: retention schedule enforcement (technical expiry, not policy paper).
5. **AL-5 Provisioning-binding errors.** Wrong SUCI key, wrong policy lists, mis-bound credentials (Lesson 01/04). Owner: personalisation QA.
6. **AL-6 Transparency gaps.** Undocumented custody (shadow mappings, unlogged joins) defeats audit. Owner: custody inventory + access logging completeness.

## 10. Threat Model

- **Assets:** binding confidentiality/integrity; unlinkability per observer class; allocation unpredictability expectations; retention-bounded exposure windows.
- **Adversary A:** benefits from AL-1/AL-2 predictability and from AL-4-retained datasets later joined (including via third-party leakage) — the *retrospective linkage* pattern (Module 09).
- **Adversary B:** allocation policy shapes bootstrap frequency (serving layer) and provisioning correctness bounds SUCI yield (permanent layer); B does not access stores.
- **Adversaries D/E/class-c:** own AL-3/AL-4/AL-6. Their impact is measured in bindings disclosed/linked, not radio events. Home concentration (SUCI resolution) raises both protection value and breach value — governance must scale accordingly.
- **Assumptions under test:** allocation layers inventoried (who issues what, where recorded); retention technically enforced; access logged completely; provisioning QA evidenced; transparency artefacts current.

## 11. Documented Vulnerabilities and Research

- **Temporary-allocation measurement studies:** published cellular-privacy research documents long-lived/predictable temporary values and permanent paging in studied deployments (Lesson 03 record). Grade: demonstrated per deployment; prevalence implementation-dependent.
- **Interconnection/record-exposure incidents:** SS7-class location/identity query abuse and subscriber-data exposure reporting establish AL-3/AL-5-class governance failures at TB-5/TB-4. Grade: documented class; per-estate evidence required.
- **SUCI deployment analyses:** provisioning and scheme-policy considerations identified as primary field risks (Lesson 04). Grade: implementation-dependent.
- **Numbering-structure research:** MSIN/TAC allocation observability analyses inform AL-1 grading; no enumeration methodology is reproduced. Grade: analytical.
- **Regulatory direction:** data-protection frameworks (for example GDPR-class obligations in applicable jurisdictions) impose minimisation/retention/transparency duties that map directly onto AL-4/AL-6 audit items. Legal specifics are jurisdiction matters for Module 11/12 scoping, not asserted universally here.

## 12. Offensive Security Research Perspective

Analytical questions (no procedures):

1. For a named operator estate (from published artefacts): what is the custody inventory — every store holding temporary↔permanent or subscription↔equipment bindings, with retention and access model?
2. What allocation policies govern MSIN structure, temporary generation quality, reallocation triggers, and mapping expiry — and what telemetry evidences enforcement?
3. Which privacy properties (unlinkability per observer class, transparency, bounded intervenability) can be evidenced, and which remain assertions?
4. Where do legitimate functions (billing, safety, lawful requirements) genuinely require bindings, and where is retention merely habitual?

## 13. Defensive Security Analysis

- **Custody inventory & minimisation:** enumerate binding stores; join fields only per purpose; separate planes (Lesson 05 typing) in schemas and access rights.
- **Retention engineering:** technical expiry for temporary mappings and translation logs; archival only under documented legal/operational basis with access gating.
- **Allocation quality:** MSIN-policy review (avoid gratuitous structure where regulation permits); cryptographically sound temporary generation; personalisation QA including SUCI key identity (Lesson 04).
- **Access governance:** role-based least privilege over home/serving stores; complete audit logging; periodic access recertification; TB-5 partner-rights exercised.
- **Transparency artefacts:** current allocation/custody/retention documentation available to auditors (and, in summary form, to subscribers/regulators) — closing AL-6.
- **Property targets:** state unlinkability goals per observer class (A/B vs. operator vs. lawful process) separately; never promise operator-unlinkability where service custody inherently resolves identity.

## 14. Detection and Mitigation

- **Allocation telemetry (aggregated, privacy-preserving):** temporary-lifetime distributions, reallocation compliance, paging-identity mix, SUCI resolution-failure by batch, mapping-store access anomalies, retention-expiry job health. Each metric maps to AL-1…AL-6.
- **Audit detection:** custody-inventory diffs (new stores/joins without registration), access-log completeness checks, provisioning-batch anomaly reviews.
- **Mitigation priority:** (1) inventory + minimise bindings (AL-3/AL-6) → (2) retention enforcement (AL-4) → (3) allocation quality (AL-1/AL-2) → (4) provisioning QA (AL-5) → (5) property-level retest under Module 12 (linkage resistance re-evaluated per observer class).
- **Limit:** governance controls bound *future* exposure; already-recorded passive datasets remain linkable if bindings leak — hence minimisation urgency precedes detection elegance (Module 09).

## 15. Research Exercise

Using Lessons 01–05 tables and synthetic custody maps only:

1. Draw the three-timescale allocation diagram for fictional Operator Fictional-01 (reuse fictional subscriber S-1001): numbering block → home record → module binding → serving temporary cycles → retirement. Label custodian + retention per artefact.
2. Property matrix: rows = observer classes (A passive, B false-cell, visited insider, home insider, lawful process); columns = unlinkability, transparency, intervenability. Fill with cellular-accurate entries and one-line justifications.
3. Draft the allocation-policy audit request list (artefacts only): MSIN policy summary, temporary-generation quality evidence, reallocation-trigger configuration summary, mapping-retention schedule + expiry mechanism, SUCI provisioning QA summary, binding-store inventory + access model.
4. Grade three claims: (a) "Operators cannot link temporary identities" (false — custody); (b) "SUCI gives anonymity from the visited network's metadata" (overreach); (c) "Retention is only a compliance issue" (refute via retrospective linkage).

## 16. Example Scenarios

Fictional **Operator Fictional-01** (home), **Operator Fictional-02** (visited); fictional subscriber **S-1001** (synthetic SUPI `000000000000000`, illustrative only).

### Scenario A — Three timescales, one registration morning (fictional)

S-1001's MSIN was allocated years ago (slow layer); the home UDM record bound it then. This morning, a visited AMF allocates 5G-GUTI label `G-501` (fast layer) after SUCI-home resolution. Mapping `G-501`↔S-1001 sits in visited custody with 24-hour technical expiry (fictional policy); home retains permanent record under contract schedule. **Lesson:** audit questions differ per timescale; a single "privacy policy" paragraph cannot answer all three.

### Scenario B — Retention arms the passive observer (fictional, hypothetical linkage)

Years of fictional temporary mappings are retained indefinitely in a serving log estate and later disclosed through an unrelated platform breach (fictional). Previously harmless passive pseudonym observations become retrospectively linkable. Finding: AL-4 with TB-4 owner; remediation is expiry enforcement plus breach-scope analysis by identity type (Lesson 05). **Lesson:** retention decisions are security decisions with delayed blast radius.

### Scenario C — Property-honest reporting (fictional)

Operator Fictional-01's privacy statement (fictional) claims: unlinkability *from radio observers and visited networks* for permanent identity (SUCI + lifecycle evidence attached); transparency via published custody inventory summary; intervenability bounded by billing/safety retention law (scoped, not absolute). **Lesson:** per-class properties, honestly bounded, are gradable; absolute anonymity claims are not.

### Scenario D — Module 02 exit classification drill (fictional)

Given a mixed synthetic log (temporary label, SUCI label, equipment procedure marker, legacy cleartext marker), the analyst types each row (Lesson 05 Figure 2), maps custody/retention (this lesson), and files findings per surface ID/AL number with owners. **Lesson:** Module 02 exit competence = typing + custody + property grading, without a single radio measurement.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| AL-1…AL-6 | Allocation/custody surface register (§9) |
| Binding | Stored association between identity values (temporary↔permanent; subscription↔equipment) |
| Custody inventory | Enumerated list of binding stores with retention/access models |
| HLR / HSS / UDM-UDR | Home subscriber authorities across generations (Lesson 04 lineage) |
| Intervenability | Subject ability to influence/correct data, within legal bounds |
| Personalisation | Controlled binding of identity/credential/policy into a module |
| Retrospective linkage | Joining old passive observations via later-leaked bindings |
| Transparency | Auditability/knowability of collection, custody, retention, policy |
| Unlinkability | Observer-class-scoped inability to join episodes/identities |

## 18. Technical Interview Questions

1. Walk the three allocation timescales. Which actors, artefacts, and audit questions belong to each?
2. How did HLR→HSS→UDM/UDR evolution change custody without changing home-authority invariance? Where does SUCI resolution sit?
3. Define unlinkability, transparency, intervenability in cellular terms, with one mechanism and one failure per property.
4. Why is retention a security control? Construct the retrospective-linkage argument in four steps.
5. A visited operator claims SUCI makes it blind. Correct the claim per observer class (visited vs. home vs. radio).
6. Mapping custody vs. allocation predictability: different layers, different owners — explain why conflating them misdirects remediation.
7. Draft the six-item allocation audit request list from Exercise 3 and justify each artefact in one line.

## 19. Knowledge Assessment

**Short answers:**

1. Name the three allocation timescales and one artefact per timescale.
2. Which home function de-conceals SUCI in 5G SA?
3. Define retrospective linkage in one sentence.
4. Which AL surface owns indefinite mapping retention?

**Applied:**

5. Complete the Exercise 2 property matrix rows for Adversary A and visited-insider (unlinkability/transparency/intervenability entries with justifications).
6. Fictional Operator Fictional-01 retains all temporary mappings indefinitely "for debugging". Write the finding (surface, lane, impact, remediation, retest artefact) in professional form.

**Answer-key outline:** (1) Slow (numbering/personalisation artefacts), home-custody (record/resolution logs), fast serving allocation (temporary generation/mapping config). (2) Home UDM. (3) Joining prior passive pseudonym observations to identities via later-disclosed retained bindings. (4) AL-4. (5) A: high unlinkability only with lifecycle+SUCI conditions, transparency n/a direct (auditor-mediated), intervenability none direct; visited insider: permanent unlinkability by SUCI design, temporary linkage inherent to serving, transparency/governance contractual. (6) AL-4/TB-4 (D/E-enabled retrospective linkage incl. A benefit); remediation: technical expiry + purpose-scoped debugging retention; retest: expiry-job evidence + inventory diff.

## 20. Summary

Identity privacy is allocated and custodied before it is transmitted. Numbering governance issues ranges; operators assign subscriptions and personalise modules; home networks (HLR/HSS/UDM-UDR) retain permanent records and, in 5G, exclusive SUCI resolution; serving nodes allocate short-lived temporaries under retention-bounded mapping custody. Formal properties — unlinkability per observer class, transparency of custody, bounded intervenability, binding confidentiality — convert mechanism descriptions (Lessons 01–05) into auditable claims. Module 02 concludes with surfaces AL-1…AL-6 and the typing+custody+property discipline every later module inherits. Module 03 now turns to the threat subject itself: what an IMSI catcher is, its history, and its architecture at threat-model level.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.003, *Numbering, addressing and identification* (allocation structures) — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
2. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* (UDM/UDR/AUSF custody placement) — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
3. 3GPP TS 24.001-series context via TS 24.008, *Mobile radio interface Layer 3 specification; Stage 3* (legacy allocation/use procedures) — https://www.3gpp.org/ftp/Specs/html-info/24008.htm
4. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (GUTI allocation/use) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
5. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (SUCI/5G-GUTI allocation/use) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
6. 3GPP TS 31.102, *Characteristics of the USIM application* (personalisation target) — https://www.3gpp.org/ftp/Specs/html-info/31102.htm

**Research context**

7. Privacy-terminology foundations follow the Pfitzmann–Hansen terminology tradition as applied in cellular privacy literature (Modules 09/15 give full citations). Allocation-measurement and interconnection-incident records are reviewed there; no prevalence claim is asserted in this lesson.

---
