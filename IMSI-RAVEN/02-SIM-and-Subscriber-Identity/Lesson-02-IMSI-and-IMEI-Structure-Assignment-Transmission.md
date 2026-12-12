# Lesson 02: IMSI and IMEI — Structure, Assignment, and Transmission

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. State the structure of the International Mobile Subscriber Identity (IMSI) (Mobile Country Code (MCC), Mobile Network Code (MNC), Mobile Subscriber Identification Number (MSIN)) and its specification basis (3GPP TS 23.003).
2. State the structure of the International Mobile Equipment Identity (IMEI) (Type Allocation Code (TAC), Serial Number, and check-digit conventions at research level) and distinguish IMEI from IMEISV and from subscriber identities.
3. Explain assignment and administration: IMSI allocation to operators/subscriptions under national/international numbering governance; IMEI allocation to device models/manufacturers and unit serialisation.
4. Describe when and how IMSI and IMEI are transmitted (initial access, identity request/response, equipment-identity procedures, post-security exchanges) per generation regime, and the protection state at each point.
5. Analyse privacy implications separately for subscription identity (person-linkable) and equipment identity (device-linkable), including substitution/module-move cases.
6. Grade common claims ("IMEI is the phone number", "IMSI never appears after first attach", "IMEI and IMSI are interchangeable") as correct, incorrect, or conditional, with specification basis.

## 2. Introduction

Module 01 established that networks must learn *which subscription* is present before AKA, and Module 02 Lesson 01 established that the module custodies that answer. This lesson examines the two oldest identity numbers in cellular systems: the IMSI, which names the subscription, and the IMEI, which names the equipment. Keeping them conceptually apart — different issuers, different trust, different privacy subjects, different procedures — is foundational to every later module, from temporary identities (Lesson 03) to 5G SUPI/SUCI (Lesson 04) to detection (Module 10).

## 3. Technical Background

### 3.1 IMSI structure (TS 23.003)

The IMSI is a digit string of at most 15 digits (structure standardised in 3GPP TS 23.003, *Numbering, addressing and identification*):

- **MCC (3 digits):** Mobile Country Code — identifies the country of the issuing PLMN (Public Land Mobile Network) under ITU allocation.
- **MNC (2 or 3 digits):** Mobile Network Code — identifies the issuing network within that country. Length variance (2 vs. 3 digits) is a long-standing numbering reality analysts must handle by parsing against allocation knowledge, not by assuming fixed width.
- **MSIN (remaining digits):** Mobile Subscriber Identification Number — the operator-assigned subscriber serial within its MCC+MNC allocation. MSIN assignment policy (sequentiality, structure, pooling) is operator-internal and is itself privacy-relevant (Lesson 06): predictable allocation aids enumeration inferences in threat models, while remaining an operator prerogative.

Fictional illustration only (not an allocated range, no check digit exists): MCC `999` + MNC `99` + MSIN `0123456789` → synthetic IMSI `999990123456789`. This course's running example (`000000000000000`) follows the same illustrative convention.

The IMSI identifies the *subscription record* in the home network (HLR/HSS/UDM). Multiple IMSIs may exist per person (multiple subscriptions), and one IMSI persists across devices when the module moves — the human/subscription/device separation that follow-on lessons exploit.

### 3.2 IMEI structure and variants

The IMEI is a 15-digit equipment identifier:

- **TAC (8 digits):** Type Allocation Code — identifies the device model/type approved under global allocation (GSMA-administered TAC assignment ecosystem, with 3GPP TS 23.003 defining the numbering structure).
- **Serial Number (6 digits):** unit serial within the type.
- **Check digit (1 digit):** Luhn-algorithm check digit computed over the preceding digits. The check digit validates transcription arithmetic; it is not a security mechanism and proves nothing about authenticity.

Fictional illustration only: TAC `00000000` + serial `000001` + illustrative check digit → synthetic `IMEI-Fictional-000001`. Real TACs are allocated; no real TAC is used in this course.

Related identifiers, kept distinct:

- **IMEISV:** IMEI plus a 2-digit Software Version Number (17 digits total) — equipment identity including software revision; used in specific equipment-identity procedures.
- **IMEI (no check digit in some transmissions):** procedures may transmit IMEI without the check digit depending on generation/message definition (Module 06 detail). Analysts must record *which form* was observed.

### 3.3 Assignment governance (research level)

- **IMSI:** MCCs allocated internationally; MNCs assigned nationally; MSINs assigned by operators to subscriptions. Home-network identity therefore embeds jurisdiction + operator + serial.
- **IMEI/TAC:** TACs allocated per device type through the global TAC regime; serials assigned by manufacturers. Equipment identity embeds model + unit serial, independent of subscriber arrangements.
- **Separation consequence:** an IMSI lookup answers "whose subscription record?"; an IMEI lookup answers "which physical unit model/serial?" Conflating them corrupts investigations (Module 11 separation of identity types).

## 4. Architecture and Internal Working

### 4.1 Where each identity lives

- **IMSI:** stored in the module application (SIM/USIM) and home subscriber record (HLR/HSS/UDM). Presented by the ME under generation-specific initial-access conditions (Lesson 04 below); also the basis of SUPI in 5G (Lesson 04).
- **IMEI:** stored in ME hardware/firmware (device), reported by the ME in equipment-identity procedures. The module does not custody the IMEI; moving a module to another device preserves IMSI, changes IMEI — a designed property with investigative significance (Module 11).

### 4.2 IMSI transmission by regime

- **2G GSM:** transmitted during location updating/call setup when the network cannot accept the TMSI (or no valid TMSI), in cleartext on Um before ciphering; also referenced in paging contexts under specified conditions. One-way authentication means presentation precedes any network proof (Module 01).
- **3G UMTS:** IMSI requested in cleartext when no valid TMSI is available at initial access; mutual AKA follows. Presentation-before-proof persists as an ordering fact even though proof later becomes mutual.
- **4G LTE:** at initial attach with no valid GUTI/context, specified procedures can involve IMSI transmission before NAS security activation (Module 01 Lesson 08; laboratory-demonstrated elicitation class). With valid EPS context, GUTI-based procedures avoid permanent presentation.
- **5G SA:** SUPI is *not* presented as IMSI; SUCI-concealed form crosses TB-1 (Lesson 04). The IMSI-as-SUPI still exists inside home/module custody; only its presentation form changed.
- **5G NSA / EPS fallback episodes:** EPS presentation conditions apply for those registrations (Module 01 Lesson 07).

### 4.3 IMEI transmission by regime

Equipment identity is requested by the network for device management purposes (type approval enforcement, stolen-device registers/EIR-class functions in 2G/3G heritage, capability and fraud controls in later generations). Transmission points:

- **2G/3G:** IMEI/IMEISV obtained via identity procedures during call/mobility handling, with protection depending on ciphering state at that point (GSM: often effectively cleartext-era exposure properties; UMTS: after security activation in normal flows).
- **LTE/5G:** equipment identity conveyed within NAS procedures (for example during registration/attach-related exchanges) ordinarily after security activation in normal flows; initial NAS messages pre-security carry registration identities (IMSI/SUCI-class), not IMEI as the bootstrap key.

Privacy reading: IMEI disclosure binds a *device* to a session/place/time. Combined with IMSI-class presentation (legacy) or temporary-identity linkage, it enables device↔subscription association in observer records. That association power — not the IMEI alone — is the privacy harm Module 09 formalises.

### 4.4 What each identity proves (and does not)

- **IMSI presentation proves nothing cryptographically.** It is a lookup key: "find this record". Proof of possession is AKA (Module 04). Any party who learns an IMSI learns *which record to target*, not a reusable credential.
- **IMEI presentation proves nothing cryptographically either.** It is a claim about equipment, checkable against registers for status (barred/allowed) but not a device-authentication secret. Networks must therefore treat both as identifiers, never as authenticators — a design truth whose violation appears in flawed secondary claims.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph SUB["Subscription identity (person/service record)"]
        IMSI["IMSI<br/>MCC + MNC + MSIN<br/>(TS 23.003)"]
        IMSI --> HREC["Home record lookup<br/>HLR / HSS / UDM"]
    end
    subgraph EQ["Equipment identity (physical unit)"]
        IMEI["IMEI<br/>TAC + Serial + check digit<br/>(TS 23.003 structure)"]
        IMEI --> EREG["Equipment register status<br/>(allowed / barred classes)"]
    end
    MOD["Module (SIM/USIM)<br/>custodies IMSI + key"]
    ME["ME / UE modem<br/>custodies IMEI; presents both<br/>under procedure rules"]
    MOD -->|"identity inputs"| ME
    ME -->|"IMSI presentation (legacy cond.)<br/>or SUCI (5G SA)"| NET1["Network"]
    ME -->|"IMEI/IMEISV in equipment<br/>identity procedures"| NET1
    NET1 --> HREC
    NET1 --> EREG
```

*Figure 1 — Two identity planes. Subscription identity is module-custodied and home-resolved; equipment identity is device-custodied and register-checked. Neither presentation is cryptographic proof.*

```mermaid
flowchart TB
    START["Initial access (per regime)"]
    TEMP{"Valid temporary<br/>identity accepted?"}
    PERM["Permanent identity involved<br/>IMSI cleartext (2G/3G/4G cond.)<br/>SUCI-concealed (5G SA)"]
    AKA["AKA runs; security context<br/>activated (Module 04)"]
    EQID["Equipment identity procedures<br/>IMEI/IMEISV (ordinarily post-activation\nin LTE/5G normal flows)"]
    START --> TEMP
    TEMP -->|"yes"| AKA
    TEMP -->|"no"| PERM --> AKA
    AKA --> EQID
```

*Figure 2 — Presentation ordering (conceptual). Permanent-identity involvement concentrates at the pre-AKA step in legacy regimes; SUCI changes the form, not the existence, of that step in 5G SA.*

## 6. Cellular Technologies Involved

- **Numbering governance:** ITU MCC allocation; national MNC assignment; operator MSIN policy; GSMA-ecosystem TAC allocation. Structure is standardised (TS 23.003); allocation policy is administrative.
- **2G/3G procedures:** TMSI-based mobility with IMSI request conditions; EIR-class equipment checking heritage.
- **LTE:** GUTI-based context reuse avoiding permanent presentation where valid; equipment identity in NAS/security-activated flows.
- **5G:** SUPI (IMSI-form) custody unchanged; SUCI presentation; PEI (Permanent Equipment Identifier) terminology in 5G NAS for equipment identity (IMEI-based) — treated at research level; Module 06 gives message placement.
- **Interworking:** module moves preserve IMSI across MEs (IMEI changes); RAT changes preserve subscription, change presentation regime (Module 01 path sets).

## 7. Protocols and Interfaces

| Procedure (research level) | Generations | Identity carried | Protection state at transmission |
| --- | --- | --- | --- |
| Location updating / initial access identity request | 2G/3G | IMSI when TMSI invalid/absent | Pre-ciphering on Um/Uu (cleartext) |
| Initial attach | LTE | IMSI under specified no-context conditions | Pre-NAS-security activation |
| Initial registration | 5G SA | SUCI (concealed SUPI) | Concealed form; resolution home-only |
| Identity response (equipment) | 2G–5G varies | IMEI / IMEISV / PEI-class | Generation/flow-dependent; ordinarily post-activation in LTE/5G |
| Paging | 2G–5G varies | Temporary identity normally; permanent-identity paging is a weakness topic | See Lesson 03/Module 09 |

Message-level placement, information elements, and exceptions (including emergency/limited-service flows) are Module 06 subjects. This lesson fixes *which identity*, *whose custody*, and *what protection state* — the three questions every later claim must answer.

## 8. Authentication and Security Mechanisms

- **IMSI↔AKA relationship:** IMSI selects the home record whose key K/Ki the module must prove possession of. Disclosure of IMSI without K yields no authentication capability — but yields targeting, tracking-linkage, and social-engineering priors (Module 09). Confidentiality of IMSI is a *privacy* property, not an authentication-secret property.
- **IMEI↔register relationship:** IMEI presentation enables allow/bar status decisions (stolen-device and type-approval ecosystems). Status checking is authorisation hygiene, not subscriber authentication. Analysts must not report IMEI knowledge as account compromise.
- **Check digits and structure:** IMSI has no check digit; IMEI's Luhn digit detects transcription error only. Neither structure provides unguessability: MSIN/TAC/serial spaces are allocated, structured, and partially predictable by design (registries exist precisely because models are enumerable). Privacy must come from *non-transmission/concealment* (temporary identities, SUCI), not from obscurity of format.
- **5G continuity:** SUPI normally *is* an IMSI (Lesson 04). The 5G reform changed presentation (SUCI), home resolution placement, and AKA confirmation — not the underlying subscription numbering.

## 9. Attack Surface Analysis

1. **S-IMSI-1 Cleartext presentation conditions (TB-1).** Specified IMSI-transmission circumstances in 2G/3G/4G initial access (Module 01 surface S-1). Passive (A) and false-cell (B) lanes both relevant; SUCI closes SA presentation as specified.
2. **S-IMSI-2 Allocation predictability.** Sequential/structured MSIN assignment enables density/enumeration inferences in threat models (record-existence priors). Operator policy surface (Lesson 06); no enumeration procedures are taught.
3. **S-IMEI-1 Device-linkage disclosure.** IMEI/IMEISV presentation binds equipment to sessions/places; combined with subscription linkage it enables device↔person association graphs (Module 09). Protection is flow-dependent; pre-activation exposure is the legacy concern.
4. **S-IMEI-2 Register-trust abuse (infrastructure lane).** Equipment-register interfaces and status-checking paths are TB-4/TB-5 governance surfaces (Adversary D/E), not radio surfaces. Stolen-device barring effectiveness is a policy/implementation question.
5. **Analyst conflation surface.** Reports that swap IMSI/IMEI semantics (for example treating IMEI harvesting as subscription takeover, or IMSI knowledge as authentication) manufacture false severity. Control: Lesson 05 comparison discipline.

## 10. Threat Model

- **Assets:** subscription unlinkability (IMSI↔person/session separation), device unlinkability (IMEI↔session separation), and non-association (IMSI↔IMEI binding secrecy from unauthorised observers).
- **Adversary A (passive):** harvests presentations in cleartext conditions (S-IMSI-1) and equipment presentations where flows expose them (S-IMEI-1); builds association graphs passively. SUCI + temporary discipline + minimal pre-activation equipment procedures are the mitigations.
- **Adversary B (false cell):** elicits permanent-identity presentation under regime conditions (legacy columns); equipment-identity elicitation compounds linkage. B learns identifiers, not credentials; AKA completion still blocked in mutual generations.
- **Adversary D/E (infrastructure):** targets registers/HSS-class records where IMSI↔IMEI↔MSISDN bindings legitimately concentrate (TB-4/TB-5). Impact is bulk association disclosure — a governance breach, not a radio event.
- **Assumptions under test:** MSIN allocation unpredictability expectations; temporary-identity validity handling at serving core; equipment-procedure placement post-activation; register access governance.

## 11. Documented Vulnerabilities and Research

- **IMSI cleartext conditions (2G/3G/4G):** standardised behaviour; passive collection and false-cell elicitation demonstrated in published research (GSM extensively; LTE under laboratory initial-attach conditions). Full record: Module 15.
- **Paging-by-permanent-identity weaknesses:** documented in cellular privacy research as a temporary-identity-system failure mode (permanent identity broadcast for reachability undermines TMSI/GUTI protections). Treated in Lesson 03; prevalence implementation-dependent.
- **Equipment-identity linkage research:** academic cellular-privacy literature documents IMEI-class identifiers as tracking/association vectors in legacy flows and evaluates post-activation placement in LTE/5G. Grade: standardised placement + implementation-dependent exposure.
- **Numbering-structure analyses:** MCC/MNC parsing pitfalls (variable MNC length) and TAC registry semantics are documented analyst-error sources. Grade: standardised facts; errors are analytical, addressed by Lesson 05 discipline.
- **No specification basis** exists for claims that IMSI or IMEI presentation alone authenticates a subscriber/device. Any such claim is graded incorrect as stated.

## 12. Offensive Security Research Perspective

Analytical only. Research questions this lesson equips the learner to ask:

1. For a named regime/path: in which exact procedure, under which conditions, with what protection state, is IMSI (or its concealed form) presented? Cite TS 23.003 for structure, TS 33.xxx/NAS families for procedure placement.
2. For equipment identity: which form (IMEI, IMEI-without-check-digit in transmission, IMEISV, PEI-class) appears in which flow, and what association does its observation enable?
3. What does allocation structure (MSIN policy, TAC registry) permit an observer to infer — and what inference is overreach?
4. Where do subscription and equipment planes intersect in records (TB-4 stores), and which adversary lane owns that intersection?

No harvesting, elicitation, allocation-enumeration, or register-query procedure is described or exercised in this course.

## 13. Defensive Security Analysis

- **Presentation minimisation (subscription plane):** SUCI correctness in SA; valid-temporary-identity maximisation and serving-node request restraint in LTE/3G; legacy-column admission scoping (Module 01 path sets).
- **Equipment-plane minimisation:** ensure equipment-identity procedures execute post-activation where specifications permit; minimise IMEISV-class over-collection; govern register access (least privilege, audit) at TB-4/TB-5.
- **Allocation hygiene:** MSIN assignment policies that avoid gratuitous predictability where operator numbering regulation permits; TAC/serial handling recognised as public-structure data (no obscurity reliance).
- **Record-separation controls:** purpose-limited joining of IMSI↔IMEI bindings in operational records; retention limits; access logging (Module 11 evidence ethics applied defensively).
- **Analyst controls:** mandatory identity-type labelling (subscription vs. equipment vs. temporary vs. concealed) in every artefact — Lesson 05 comparison table is the reporting template.

## 14. Detection and Mitigation

- **What detection can see:** anomalous identity-request *rates/conditions* at serving cores (permanent-identity involvement spikes), equipment-procedure anomalies, register-access anomalies (TB-4 lane). Module 10 develops radio-side observation; Module 11 core-record handling.
- **What detection cannot see:** passive collection of cleartext presentations (no transmission). Mitigation is presentation closure, not monitoring — repeated because conflating the two is a live procurement/reporting error.
- **Mitigation priority:** (1) close cleartext presentation paths (SUCI/admission/request-restraint); (2) discipline temporary identities (Lesson 03); (3) minimise/govern equipment-plane collection and registers; (4) detect procedural anomalies with corroboration.

## 15. Research Exercise

Using only TS 23.003 (Section 22) and this lesson's tables (synthetic values only):

1. Parse the fictional IMSI `999990123456789` into MCC/MNC/MSIN under both 2-digit and 3-digit MNC assumptions; state why allocation knowledge, not width assumption, decides the parse.
2. For fictional IMEI `TAC-00000000 + SN-000001` (illustrative check digit omitted), identify which fields an observer could legitimately infer (model class vs. unit) and which inferences would be overreach.
3. Complete a regime table (GSM/LTE/5G SA/NSA-fallback): permanent-identity presentation form | pre/post-AKA | equipment-identity typical placement | association risk. Cite specification families per row.
4. Rewrite three claims with grades: (a) "IMSI is like a password"; (b) "IMEI identifies the subscriber"; (c) "After first attach the IMSI is never transmitted again."

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only); fictional devices **D-2001/D-2002** (synthetic equipment references only).

### Scenario A — Module moves, identities diverge (fictional)

S-1001's module moves from fictional device D-2001 to D-2002. Subscription identity (IMSI) is unchanged; equipment identity changes. A later record joins IMSI↔IMEI(D-2002) for that era only. **Lesson:** association records are time-scoped bindings, not identities — Module 11 timeline discipline depends on this separation.

### Scenario B — Presentation states across regimes (conceptual)

The same fictional subscription registers: (i) on GSM with no valid TMSI — IMSI presented pre-ciphering; (ii) on LTE with valid EPS context — GUTI-based, no permanent presentation; (iii) on 5G SA — SUCI presented, SUPI resolved only at home. **Lesson:** one subscriber, three presentation states; exposure grading follows the regime path (Module 01), never the person.

### Scenario C — Identifier ≠ authenticator (fictional review)

A draft report states an observer "compromised accounts" by learning fictional IMSIs. Correction: learning IMSIs yields targeting/linkage capability; account authentication still requires AKA possession inside modules. Severity restated as privacy/linkage exposure with per-regime conditions. **Lesson:** correct semantics produce correct severity and correct fixes.

### Scenario D — Equipment-plane association (fictional)

In a legacy-flow record set (fictional), IMEI-class presentation is observed alongside subscription linkage in the same session window, enabling device↔subscription association for that window. In a modern-flow set (fictional), equipment procedures occur post-activation and association requires core-record access (TB-4 lane). **Lesson:** lane and placement decide who can associate — radio observer vs. records insider (Module 09).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| EIR (heritage) | Equipment Identity Register function class checking IMEI status (2G/3G lineage) |
| IMEI / IMEISV | Equipment identity (15 digits) / IMEI + software version (17 digits) |
| IMSI | International Mobile Subscriber Identity: MCC+MNC+MSIN subscription identifier |
| MCC / MNC / MSIN | Country code / network code / subscriber number within operator allocation |
| MSISDN | Telephone number associated with subscription (distinct from IMSI; context only here) |
| PEI | Permanent Equipment Identifier (5G NAS equipment-identity concept; IMEI-based) |
| PLMN | Public Land Mobile Network identified by MCC+MNC |
| SUPI | 5G permanent subscription identifier (normally IMSI-form; Lesson 04) |
| TAC | Type Allocation Code (8-digit device-type prefix of IMEI) |

## 18. Technical Interview Questions

1. Parse IMSI structure and explain why MNC length cannot be assumed. What governance assigns each component?
2. Parse IMEI structure including the check digit's exact (non-)security role. Distinguish IMEI from IMEISV.
3. Why is IMSI presentation not authentication? What does AKA add, and what harm does IMSI disclosure cause without it?
4. Trace IMSI presentation states for GSM, LTE-with-context, LTE-initial-attach, and 5G SA. Which step does SUCI change?
5. Where is IMEI custodied, where is IMSI custodied, and what happens to each when a module moves devices?
6. How can equipment-identity observation enable device↔subscription association, and in which adversary lanes?
7. Correct this sentence: "The IMEI authenticates the subscriber to the network."

## 19. Knowledge Assessment

**Short answers:**

1. Expand MCC, MNC, MSIN, TAC.
2. Which TS standardises IMSI/IMEI numbering structure?
3. Does the IMSI contain a check digit? Does the IMEI, and what is it for?
4. In 5G SA, what presentation form replaces cleartext SUPI/IMSI?

**Applied:**

5. Given fictional IMSI `999990123456789`, show both parses and state the resolving authority.
6. Classify by lane/boundary/grade: (a) passive observation of GSM IMSI presentation; (b) TB-4 bulk register join of IMSI↔IMEI; (c) claim that IMEI possession authenticates a subscriber.

**Answer-key outline:** (1) Mobile Country Code; Mobile Network Code; Mobile Subscriber Identification Number; Type Allocation Code. (2) TS 23.003. (3) No; yes — Luhn transcription check only. (4) SUCI. (5) 999|99|0123456789 vs. 999|990|123456789; national MNC allocation records resolve. (6) (a) TB-1/A, standardised conditions; (b) TB-4/D-E governance; (c) incorrect as stated — identifier, not authenticator.

## 20. Summary

IMSI (MCC+MNC+MSIN, TS 23.003) names the subscription under layered numbering governance; IMEI (TAC+serial+check digit) names the equipment unit. Custody differs (module vs. device), issuers differ (operator/national vs. model allocation), proofs differ (neither presentation authenticates; AKA proves subscription possession), and privacy subjects differ (person-linkable record vs. device-linkable unit, dangerous in association). Presentation states are regime properties: cleartext IMSI conditions in 2G/3G/4G initial access, GUTI-avoidance where context is valid, SUCI concealment in 5G SA — with equipment procedures ordinarily post-activation in modern flows. Lesson 03 now examines the temporary identities (TMSI/GUTI) designed to keep permanent identities off the air, and the limits of that design.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.003, *Numbering, addressing and identification* (IMSI, IMEI, and related numbering structures) — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
2. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* — https://www.3gpp.org/ftp/Specs/html-info/23122.htm
3. 3GPP TS 24.501, *NAS protocol for 5G System (5GS); Stage 3* (registration identity presentation, incl. SUCI/PEI-class handling) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
4. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
5. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm

**Research context**

6. Cellular privacy literature on IMSI/IMEI presentation, paging, and association (GSM/LTE eras) and 5G identity-presentation research are reviewed with full, verified citations in Modules 09 and 15. No prevalence claim about any commercial network is made in this lesson.

---
