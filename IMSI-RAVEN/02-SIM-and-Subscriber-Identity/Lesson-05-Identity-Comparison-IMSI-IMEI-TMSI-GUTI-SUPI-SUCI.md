# Lesson 05: Identity Comparison — IMSI, IMEI, TMSI, GUTI, SUPI, SUCI

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Compare IMSI, IMEI, TMSI, GUTI, SUPI, and SUCI across purpose, structure, custody, assignment, transmission, protection, authentication relationship, privacy implications, known weaknesses, and defensive mechanisms.
2. Classify any observed identity value by type, plane (subscription/equipment), permanence, scope, and protection state — correctly, under time pressure.
3. Apply the course's identity-reporting template (type-then-claim discipline) to synthetic observations.
4. Identify the five most consequential conflation errors in cellular identity analysis and the finding distortions they cause.
5. Explain why "temporary" and "concealed" are independent protection concepts, and why neither equals "anonymous".

## 2. Introduction

Modules 02 Lessons 01–04 introduced the custody layer (SIM/USIM), permanent and equipment identities (IMSI/IMEI), temporary identities (TMSI/GUTI), and 5G permanent/concealed identities (SUPI/SUCI). Professional errors in this field overwhelmingly take the form of *identity-type confusion*: treating an equipment identifier as a subscriber credential, a temporary pseudonym as anonymity, a concealed presentation as unlinkability, or any presentation as authentication.

This lesson is the discipline lesson. It consolidates the six identities into normative comparison tables and a reporting template that every later module (detection, forensics, assessment, case studies) is required to use.

## 3. Technical Background

### 3.1 The six identities in one view

| Identity | Plane | Names | Permanence |
| --- | --- | --- | --- |
| IMSI | Subscription | The subscription record (2G/3G/4G; SUPI form in 5G) | Lifetime of subscription |
| SUPI | Subscription | The 5G permanent identifier (dominantly IMSI-form) | Lifetime of subscription |
| SUCI | Subscription (presentation form) | Concealed SUPI presentation at SA initial registration | Per-presentation (scheme-dependent unlinkability) |
| TMSI | Subscription (alias) | Serving-scoped pseudonym (2G/3G) | Until reallocation/invalidation |
| GUTI | Subscription (alias) | Serving-scoped pseudonym with routing part (LTE; 5G-GUTI successor) | Until reallocation/invalidation |
| IMEI | Equipment | The physical device unit (model+serial) | Lifetime of device unit |

### 3.2 Three distinctions that decide analysis quality

1. **Identifier vs. authenticator.** All six <i>identify or alias</i>; none <i>authenticates</i>. Authentication is AKA possession proof (Module 04). Any sentence of the form "identity X proved/compromised access" is malformed on its face.
2. **Permanence vs. presentation.** SUPI is permanent but *presented* as SUCI; IMSI is permanent and (in legacy conditions) presented directly. Custody permanence and presentation exposure are separate axes — SUCI's entire contribution is moving the second without changing the first.
3. **Pseudonymity vs. anonymity.** TMSI/GUTI/5G-GUTI provide serving-scoped pseudonyms with governed mappings. Somebody (the serving/home operator, lawful processes) can always resolve them; passive observers may or may not link them depending on lifecycle discipline. "Anonymous" is never the correct term in professional cellular reporting.

## 4. Architecture and Internal Working

### 4.1 Master comparison table (normative for this course)

| Dimension | IMSI | IMEI | TMSI | GUTI | SUPI | SUCI |
| --- | --- | --- | --- | --- | --- | --- |
| Purpose | Subscription lookup key | Equipment lookup/status key | Routine-operation alias avoiding IMSI | Routine-operation alias + MME routing | 5G subscription lookup key | Concealed SUPI presentation (SA bootstrap) |
| Structure | MCC+MNC+MSIN (≤15 digits) | TAC(8)+serial(6)+Luhn check | Short opaque serving value | GUMMEI-class routing part + M-TMSI-class part | Type-tagged; dominantly IMSI form | Typed/scheme-tagged concealed form (construction in TS 33.501) |
| Custody | Module + home record | Device (ME) | UE + serving node mapping | UE + MME mapping | Module (USIM) + home UDM | Computed UE-side per presentation; resolvable only at home UDM |
| Assigned by | Operator under MCC/MNC governance | TAC regime (model) + manufacturer (serial) | VLR/SGSN | MME | Operator (as IMSI-form normally) | Derived per presentation (not assigned) |
| Typical transmission | Legacy bootstrap conditions (cleartext) | Equipment procedures; ordinarily post-activation in LTE/5G flows | Routine NAS procedures post-allocation | Routine attach/TAU/paging contexts | Never presented directly in SA (SUCI instead) | SA initial registration (pre-AKA) |
| Protection at transmission | None (cleartext conditions) | Flow-dependent (legacy exposure vs. post-activation) | Delivered protected; presented as pseudonym | Delivered in protected context; routing part intentionally plain | n/a (not presented) | Concealment by design; resolution home-only (provisioning-dependent grade) |
| Scope of validity | Global (home record) | Global (register SOT) | Serving domain | MME domain (routable) | Global (home record) | Home-resolution scoped |
| Authentication relationship | Record selector for AKA | None (status checking only) | Context-continuity assertion; AKA still governs | Same as TMSI | Record selector for 5G AKA | Pre-AKA presentation; AKA follows |
| Primary privacy subject | Person/subscription linkability | Device linkability; association binding | Session unlinkability (conditional) | Session unlinkability (conditional) | Person/subscription linkability (if disclosed) | Disclosure resistance; unlinkability conditional |
| Headline weakness class | Specified cleartext conditions (legacy paths) | Legacy-flow association exposure | F-1…F-6 lifecycle failures | F-1…F-6 + routing-part informativeness | Exposure only via non-SA paths or home compromise | Provisioning/scheme defects; path-set bypass via fallback |
| Headline defence | Path closure (SUCI/admission), request restraint | Post-activation placement; register governance | Reallocation+paging discipline | Same + transfer reliability | SUCI system correctness | Provisioning QA; scheme policy; path discipline |

*Table 1 — Master identity comparison (consolidates Lessons 02–04; specification anchors in Section 22). The 5G-GUTI is the GUTI-column successor in SA (AMF-allocated; Lesson 03/04).*

### 4.2 Custody and resolution map

- **Module-custodied:** IMSI/SUPI (permanent subscription), SUCI computation inputs (home public key), AKA keys.
- **Device-custodied:** IMEI/IMEISV/PEI-class equipment identity.
- **Serving-allocated:** TMSI/P-TMSI, GUTI, 5G-GUTI — with mappings custodied at VLR/SGSN, MME, AMF respectively.
- **Home-resolved:** IMSI/SUPI resolution (HLR/HSS/UDM); SUCI de-concealment (home UDM only).

Every identity observation in a report must carry: type + custodian + resolver + protection state + regime/path. Missing any element, the observation is ungraded (Module 01 discipline, identity instance).

### 4.3 Presentation protection states (ordered weakest → strongest for permanent identity)

1. **Cleartext permanent presentation** (IMSI legacy conditions): observer learns subscription key.
2. **Pseudonym presentation with weak lifecycle** (stale/predictable TMSI/GUTI, permanent paging): observer learns linkable pseudonym or permanent value via paging.
3. **Pseudonym presentation with disciplined lifecycle:** observer learns per-episode pseudonyms; linkage resistance is deployment-graded.
4. **Concealed permanent presentation** (SUCI, correct provisioning, SA path): observer learns no permanent identity; linkability still governed by temporary lifecycle + metadata.

No state on this ladder is "anonymous". States 2–4 differ in observer capability, not in operator resolvability.

## 5. Architecture Diagram

```mermaid
flowchart TB
    subgraph PERM["Permanent plane (lifetime custody)"]
        IMSI["IMSI<br/>module + HLR/HSS"]
        SUPI["SUPI (= IMSI-form dominantly)<br/>USIM + UDM"]
        IMEI["IMEI<br/>device + register"]
    end
    subgraph PRES["Presentation plane (per-episode)"]
        direction LR
        CLEAR["Cleartext presentation<br/>IMSI legacy conditions"]
        SUCI["SUCI presentation<br/>SA concealed"]
        TEMP["Temporary presentation<br/>TMSI / GUTI / 5G-GUTI"]
    end
    IMSI --> CLEAR
    SUPI --> SUCI
    SUPI -.->|"EPS/legacy episodes"| CLEAR
    IMEI -->|"equipment procedures"| TEMP
    TEMP -.->|"serving mapping"| MAP2["Temporary↔permanent<br/>binding (serving/home custody)"]
    CLEAR --> MAP2
    SUCI -->|"home-only resolution"| MAP2
```

*Figure 1 — Permanence lives in custody; exposure lives in presentation. SUCI changes the SUPI arrow's form; temporary identities replace the arrow per episode; IMEI sits on the equipment plane throughout.*

```mermaid
flowchart LR
    OBS["Observed identity value<br/>(synthetic/logged)"]
    T1{"Type?<br/>subscription / equipment /<br/>temporary / concealed"}
    T2{"Custody + resolver?"}
    T3{"Protection state?<br/>(ladder position, §4.3)"}
    T4{"Regime/path?<br/>(anchoring, RAT, serving scope)"}
    CLAIM["Gradeable claim<br/>+ lane + owner"]
    OBS --> T1 --> T2 --> T3 --> T4 --> CLAIM
    T1 -->|"untyped"| UNG["Ungraded — return for typing"]
    T2 -->|"unknown"| UNG
    T3 -->|"unknown"| UNG
    T4 -->|"unknown"| UNG
```

*Figure 2 — Identity-observation classification flow (course reporting template, applied in Sections 14–16 and all later modules).*

## 6. Cellular Technologies Involved

- **Numbering:** TS 23.003 structures for IMSI/IMEI/TMSI-class/GUTI/SUPI; concealment construction family in TS 33.501 (referenced, not reproduced).
- **Regime mapping:** IMSI spans 2G/3G/4G columns; SUPI/SUCI exist only in 5G SA registration logic (NSA uses IMSI/GUTI columns); TMSI spans 2G/3G (+PS heritage); GUTI spans EPS with 5G-GUTI SA successor; IMEI spans all generations with placement variance.
- **Interworking:** identity translation functions (Module 01 Lesson 07) join columns; classification must follow the translation, recording both sides' types.
- **Equipment plane continuity:** IMEI→IMEISV (with SVN) and PEI-class terminology in 5G NAS preserve the equipment plane across generations; plane, not name, is the invariant.

## 7. Protocols and Interfaces

| Identity | Defining procedure families (research level) | Transmission boundary of concern |
| --- | --- | --- |
| IMSI | GSM/UMTS MM (TS 24.008 family); EPS NAS (TS 24.301) initial-attach conditions | TB-1 cleartext conditions |
| IMEI/IMEISV/PEI-class | Equipment-identity procedures per generation NAS | TB-1 flow-dependent; TB-4 register joins |
| TMSI/P-TMSI | TS 24.008-family mobility management | TB-1 pseudonym presentation/paging |
| GUTI/S-TMSI | TS 24.301 EPS NAS | TB-1 + paging |
| SUPI | Custody/resolution in TS 23.501 architecture; record in UDM (Nudr) | TB-4 home custody |
| SUCI | TS 24.501 registration presentation; TS 33.501 security architecture | TB-1 concealed presentation; TB-5 home-directed relay |

Full message placement is Module 06. The comparison discipline requires only correct family attribution at this level.

## 8. Authentication and Security Mechanisms

- **No identity in Table 1 authenticates.** AKA (Module 04) proves module possession of K/Ki against home-generated challenges; identities select records and scope contexts.
- **Protection mechanisms are identity-specific:** concealment (SUCI), pseudonymity-with-lifecycle (TMSI/GUTI/5G-GUTI), presentation minimisation by valid-context reuse (all temporary systems), register governance (IMEI plane), home-custody governance (IMSI/SUPI records). Transferring credit across mechanisms is the canonical comparison error (for example crediting GUTI hygiene for SUCI provisioning, or SUCI for paging discipline).
- **Composition rule:** end-to-end observer resistance equals the weakest *applicable* mechanism on the path (Module 01 weakest-column rule, identity instance). SA path: SUCI (disclosure) × 5G-GUTI lifecycle (linkage) × paging hygiene × fallback closure. Multiplying partial credits into estate adjectives is prohibited.

## 9. Attack Surface Analysis

Consolidated identity surfaces (register for Modules 08–10):

| ID | Surface | Identities | Lane | Primary control owner |
| --- | --- | --- | --- | --- |
| ID-1 | Cleartext permanent presentation conditions | IMSI (legacy columns) | A/B at TB-1 | Admission/path policy; serving request restraint |
| ID-2 | Temporary lifecycle failures F-1…F-6 | TMSI/GUTI/5G-GUTI | A (+B composition) | Serving-node allocation/paging policy |
| ID-3 | Concealment realisation defects | SUCI (provisioning/scheme/computation) | A/B residual | Personalisation QA; UDM scheme policy |
| ID-4 | Equipment-plane association | IMEI-class (+ bindings) | A (legacy flows); D/E (registers) | Flow placement; register governance |
| ID-5 | Mapping/record custody concentration | All bindings (TB-4/TB-5 stores) | D/E/class-c | Data governance, retention, audit |
| ID-6 | Analyst conflation | All (reporting layer) | Quality lane | This lesson's template; review gates |

Surfaces ID-1…ID-5 are technical; ID-6 is included deliberately because documented harm in this field repeatedly originates in reporting conflation (overclaiming immunity or vulnerability) that misdirects defensive investment.

## 10. Threat Model

Identity-instance threat model (consolidates Lessons 02–04):

- **Assets:** permanent-identity confidentiality (plane-specific), episode unlinkability, non-association across planes, mapping secrecy.
- **Adversary A** harvests whatever the path's presentation states expose (ladder §4.3). Temporary/concealed protections raise A's cost from "read permanent key" to "link pseudonyms/metadata" — a categorical, not marginal, improvement whose ceiling is set by lifecycle hygiene.
- **Adversary B** composes camping with bootstrap conditions. Identity types decide B's yield: IMSI-column paths yield permanent identity; SA/SUCI paths yield no permanent disclosure (residuals: fallback composition, implementation defects).
- **Adversaries D/E/class-c** target bindings and records (ID-5) where all planes legitimately join. Identity-type discipline defines blast radius: bulk joins defeat per-presentation protections retrospectively.
- **Assumptions under test:** typing correct; regime/path verified; lifecycle/provisioning artefacts current; mapping retention minimal; report reviewed against Table 1.

## 11. Documented Vulnerabilities and Research

- **IMSI cleartext conditions:** standardised; demonstrated harvesting/elicitation (GSM extensive; LTE laboratory). (ID-1)
- **Temporary-identity linkage findings:** peer-reviewed measurements of paging/reallocation failures in studied LTE/GSM deployments. (ID-2; Module 09/15)
- **SUCI deployment considerations:** provisioning/scheme/linkability research; no consensus cleartext-recovery demonstration for correct SA. (ID-3; Module 14/15)
- **Equipment-plane association studies:** legacy-flow IMEI exposure enabling device↔subscription binding in research observations. (ID-4)
- **Interconnection/record incidents:** SS7-class queries and subscriber-data exposures as TB-5/TB-4 governance failures. (ID-5; Modules 06/08)
- **Conflation as documented analytical failure:** NSA-as-SA, identifier-as-authenticator, pseudonym-as-anonymous, and capability-as-deployment errors recur across secondary literature and vendor material. (ID-6) This lesson's template is the corrective control.

## 12. Offensive Security Research Perspective

No procedure is taught. The research skill consolidated here is *classification before interpretation*:

1. Type every observed value (Table 1 row) before attaching significance.
2. Place it on the protection ladder (§4.3) for its regime/path.
3. Name custodian, resolver, and mapping custodian — identifying who *could* link what.
4. State the reachability conditions (anchoring, provisioning, lifecycle policy) that would have to hold for the claimed harm, and the artefact that evidences each.

Claims failing any step are returned ungraded (Figure 2). This gate is applied identically to alarming and reassuring claims.

## 13. Defensive Security Analysis

- **ID-1:** close/reduce cleartext paths (SUCI SA verification, admission scoping, serving request restraint).
- **ID-2:** lifecycle programme — reallocation freshness, unpredictability, paging hygiene, transfer reliability, mapping minimisation (Lesson 03 controls, audited per node class).
- **ID-3:** provisioning QA + UDM scheme enforcement + conformance evidence (Lesson 04 controls).
- **ID-4:** post-activation equipment procedures; IMEISV-class minimisation; register least-privilege/audit.
- **ID-5:** purpose-limited bindings, retention limits, access logging, translation-custody governance (Lessons 06/11).
- **ID-6:** mandatory Table-1 typing in templates, Figure-2 flow in review checklists, estate-adjective prohibition (Module 12 reporting standard).

## 14. Detection and Mitigation

- **Telemetry by identity type:** permanent-presentation rates (ID-1 signal), temporary-lifetime distributions + paging-identity mix (ID-2), SUCI resolution/scheme analytics (ID-3), equipment-procedure placement audits (ID-4), binding-store access anomalies (ID-5). Each metric maps to exactly one surface ID — no blended "identity health score".
- **Radio-side observation** (Module 10) must type observations through Figure 2 before inferring detection confidence; untyped signal observations remain ungraded.
- **Mitigation priority:** typing discipline in reporting (ID-6, immediate) → ID-1 path closure → ID-3 provisioning verification → ID-2 lifecycle programme → ID-4/ID-5 governance. Detection investment follows closure, never precedes it (Module 01 rule).

## 15. Research Exercise

Using Table 1 and synthetic observation cards only:

1. Classify: (a) value presented at GSM location updating with no valid TMSI; (b) value with GUMMEI-routing prefix seen in LTE paging; (c) SA registration presenter resolved only at home UDM; (d) 15-digit equipment value with Luhn-valid final digit; (e) serving-scoped 4-octet alias in UMTS. For each: type row, custodian, resolver, ladder state, lane.
2. Correct five conflations: (i) "IMEI harvesting = account takeover"; (ii) "GUTI = anonymous"; (iii) "SUCI ⇒ unlinkable"; (iv) "IMSI seen ⇒ authenticated"; (v) "5G radio ⇒ SUCI applies". One precise sentence each.
3. Draft the reporting header block (identity instance) for a synthetic LTE observation: type, regime/path, protection state, custodian/resolver, evidence grade, owner. Show the ungraded return path if path is unknown.
4. Map each ID-1…ID-6 surface to one audit artefact an operator could produce under NDA/authorisation, stated as a question to the operator (no procedures).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic SUPI/IMSI `000000000000000`, illustrative only); temporary/concealed values are labels.

### Scenario A — One morning, four identity types (fictional observation set)

Synthetic logs show: an LTE GUTI presentation `G-201` (temporary, MME-scoped); an equipment-identity procedure completing post-activation (equipment plane, IMEI-class label `E-301`); an SA registration presenting SUCI label `C-401` resolved at home; and a legacy GSM episode presenting IMSI-class cleartext (fictional path). Classification per Figure 2 yields four differently-graded statements and four different owners. **Lesson:** heterogeneity is normal; typing is what makes it analysable.

### Scenario B — Conflation caught in review (fictional)

Draft: "Attacker harvested IMEIs, therefore subscriber accounts were taken over; recommend treating IMEI as secret." Correction: identifiers ≠ authenticators; IMEI-plane controls are placement/register governance; account security rests on AKA custody. Severity and remediation rewritten. **Lesson:** ID-6 control operating as designed.

### Scenario C — Ladder movement by remediation (fictional)

An LTE area moves from permanent-identity paging (ladder state 2) to temporary paging with fresh reallocation (state 3); separately, handset population migrates NSA→SA with verified provisioning (state 4 for disclosure). Reports track ladder movement per population/identity type, never a blended score. **Lesson:** progress is vector-valued.

### Scenario D — The ungraded return (fictional)

A vendor claim arrives without anchoring/path information: "SUCI-protected 5G identity." Figure 2 returns it ungraded with a facts-request (anchoring, provisioning evidence, path set, temporary lifecycle). **Lesson:** politeness is not grading; artefacts are.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Conflation errors | The five canonical type/semantics confusions (Section 9/Exercise 2) |
| Custodian / resolver | Holder of the identity value / authority that maps it to a record |
| Equipment plane | IMEI-class identities (device-custodied, register-checked) |
| Identity instance | One observed/presented value with type, regime, protection state |
| Ladder (§4.3) | Protection-state ordering for permanent-identity exposure |
| Pseudonymity ≠ anonymity | Governed resolvability vs. true unlinkability to all parties |
| Subscription plane | IMSI/SUPI-class identities (module-custodied, home-resolved) |
| Typing discipline | Mandatory Table-1 classification before interpretation (Figure 2) |

## 18. Technical Interview Questions

1. Reproduce Table 1's distinguishing columns (custody, transmission, protection) for all six identities without notes.
2. Place each identity on the §4.3 ladder for its *best* and *worst* specified path. Where does IMEI sit, and why is the ladder subscription-centric?
3. "SUCI ⇒ unlinkable": refute in two sentences naming the missing mechanisms.
4. "GUTI ⇒ anonymous": refute via custodian/resolver analysis.
5. An observation lacks regime information. Walk Figure 2 and state the disposition.
6. Map ID-1…ID-6 to owners. Which surface is purely analytical, and why is it in a technical register?
7. Why does weakest-mechanism composition (§8) forbid blended identity-health scores?

## 19. Knowledge Assessment

**Short answers:**

1. Which identities are module-custodied? Which are serving-allocated? Which is device-custodied?
2. Which function resolves SUCI, and which resolves GUTI?
3. Name the ladder's strongest state and its two conditions.
4. Which single sentence pattern is "malformed on its face" in identity reporting (§3.2)?

**Applied:**

5. Classify Exercise 1 items (a)–(e) fully (type, custodian, resolver, ladder, lane).
6. Rewrite draft claim: "Temporary identities failed, so 5G privacy is fictional." — into per-identity, per-condition graded statements.

**Answer-key outline:** (1) IMSI/SUPI (+SUCI inputs); TMSI/GUTI/5G-GUTI; IMEI-class. (2) Home UDM; serving MME (with home context). (3) Concealed presentation (state 4): correct provisioning + SA path (linkage still lifecycle-governed). (4) "Identity X proved/compromised access" — identifiers never authenticate. (5) (a) IMSI cleartext, module/home, state 1, A/B; (b) GUTI temporary, MME, state 2–3 by lifecycle, A; (c) SUCI, home UDM, state 4, A/B-residual; (d) IMEI equipment, device/register, plane-separated, A/D by flow; (e) TMSI, VLR/SGSN, state 2–3, A. (6) Separate ID-1/ID-2/ID-3/ID-4 statements with conditions; SUCI disclosure closure credited only where SA+provisioning verified; linkage graded by lifecycle evidence.

## 20. Summary

Six identities, two planes, three protection concepts (permanence, presentation, pseudonymity) — and one reporting discipline (type → custody/resolver → protection state → regime → graded claim). IMSI/SUPI anchor subscription identity in module+home custody; SUCI conceals SUPI presentation on SA paths with home-only resolution; TMSI/GUTI/5G-GUTI provide serving-scoped pseudonyms whose privacy is lifecycle-conditional; IMEI anchors the equipment plane and endangers privacy through association. The consolidated register ID-1…ID-6 assigns each failure class an owner and forbids blended verdicts. Lesson 06 closes Module 02 by treating allocation governance and formal privacy properties — the policy layer that decides whether these mechanisms deliver their design guarantees in deployment.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.003, *Numbering, addressing and identification* (all six identities' structures/scopes) — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
2. 3GPP TS 24.008, *Mobile radio interface Layer 3 specification; Core network protocols; Stage 3* (TMSI-class procedures) — https://www.3gpp.org/ftp/Specs/html-info/24008.htm
3. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (GUTI procedures) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
4. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (SUCI/5G-GUTI procedures) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
5. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
6. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm

**Research context**

7. Per-identity research records (cleartext presentation, temporary-identity linkage, SUCI implementation, equipment-plane association) are reviewed with full, verified citations in Modules 09, 14, and 15. This synthesis lesson asserts no prevalence claim.

---
