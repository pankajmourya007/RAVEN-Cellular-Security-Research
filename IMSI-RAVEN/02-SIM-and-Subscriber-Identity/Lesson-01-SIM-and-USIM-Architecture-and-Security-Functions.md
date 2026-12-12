# Lesson 01: SIM and USIM Architecture and Security Functions

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Distinguish the physical/carrier concepts (SIM card, UICC, eSIM/eUICC) from the logical applications (GSM SIM application, USIM application in 5G/LTE/UMTS operation).
2. Describe the functional security roles of the subscriber module: permanent-identity storage, long-term key custody, AKA participation, operator-policy data, and (in 5G) SUCI computation inputs.
3. Explain the SIM/USIM–Mobile Equipment (ME) interface at architectural level (command/response model, access conditions) without operational card-interaction procedures.
4. State, per generation application, what the module proves, what it stores, and what assurance boundaries it creates — and what it cannot protect (for example, presentation of the IMSI before AKA in legacy regimes).
5. Identify documented vulnerability classes affecting subscriber modules at research level (implementation flaws, provisioning errors) and grade them implementation-dependent unless evidence states otherwise.
6. Explain why physical possession of a module, logical application selection, and network authentication are three separate concepts in assessment.

## 2. Introduction

Every identity procedure in Module 01 terminates, physically, inside a small tamper-resistant computer carried by the subscriber: the SIM or USIM. The network's long-term secrets, the permanent identity, operator selection policy, and the computation that proves "this subscription is present" all live there. IMSI-catcher research is therefore incomplete without understanding what the module is designed to protect, what it is designed to reveal, and where its protections end.

This lesson treats subscriber modules architecturally. It describes functions, specification families, and trust boundaries. It deliberately excludes any procedure for interrogating, modifying, or extracting data from real modules.

## 3. Technical Background

### 3.1 Terminology discipline: card, carrier, application

Popular usage collapses four distinct concepts. Professional analysis separates them:

- **UICC (Universal Integrated Circuit Card):** the physical smart-card platform and its terminal interface (3GPP TS 31.101, *UICC-terminal interface; Physical and logical characteristics*). Form factors include removable cards of several sizes and embedded soldered/eUICC implementations in eSIM-capable devices.
- **Application:** logical software resident on the UICC. The GSM-era **SIM application** (specified in the TS 51.011 family, *Specification of the Subscriber Identity Module – Mobile Equipment (SIM–ME) interface*, Release 4 and earlier; withdrawn from Release 5) and the **USIM application** (TS 31.102, *Characteristics of the Universal Subscriber Identity Module (USIM) application*, Release 1999 onward) are different applications with different security functions.
- **Subscription:** the operator's record (IMSI/SUPI and credentials) provisioned into the relevant application. One UICC may host multiple applications (for example USIM plus payment or M2M applications); the cellular subscription is identified by the application selected for network access.
- **ME/UE:** the Mobile Equipment (in 5G-era terminology, the User Equipment, UE) containing the modem/baseband that drives card interaction and radio procedures. The ME is *not* trusted with long-term keys: AKA computation occurs inside the module.

Ownership and lifecycle follow from this layering: operators personalise modules (writing identities/keys under controlled conditions), subscribers carry them, devices host them. Compromise models differ per layer (Lesson 03, Section 9).

### 3.2 What the module is for

Four security purposes, constant across generations:

1. **Identity custody:** store the permanent subscription identity (IMSI; in 5G operation, the SUPI and its concealment parameters).
2. **Secret custody and proof:** hold the long-term key (Ki in GSM heritage; K in UMTS/LTE/5G AKA) such that possession proofs (AKA responses) can be computed without revealing the key to the ME.
3. **Policy data:** store selection and service data the ME needs (PLMN preferences, access-class and related operator data) — integrity here affects network-choice behaviour (Lesson 07, Module 01).
4. **Access control:** gate sensitive functions behind PIN/PUK-style conditions. These protect against casual misuse of the device/module pair; they are not network-authentication mechanisms and must not be conflated with AKA.

In 5G operation the USIM additionally holds the home-network public key used to compute SUCI (Module 02, Lesson 04). That single provisioning item is why SUCI works — and why its mis-provisioning is a graded implementation risk rather than a specification weakness.

## 4. Architecture and Internal Working

### 4.1 Logical structure (research level)

A USIM application is organised, conceptually, as:

- **Identity and subscription data:** permanent identity and home-network parameters.
- **Credential material:** long-term key and algorithm configuration for AKA variants supported (GSM, UMTS, EPS-AKA, 5G AKA/EAP-AKA′ per deployment).
- **Operator policy data:** PLMN preference lists, equivalent-PLMN data, access/service parameters consumed by the ME for selection and registration behaviour.
- **Security state:** retry counters and access-condition state for protected functions.
- **5G concealment inputs:** home-network public key (and scheme identifiers) enabling SUCI computation inside the module/ME security boundary as specified (Module 02, Lesson 04; TS 33.501).

Physical file systems, elementary-file layouts, applet internals, and command scripts are implementation/specification detail for conformance work. This course references their existence and trust properties; it provides no access procedures.

### 4.2 The ME–module interface and trust placement

ME and module communicate over a local, short-range card interface specified at the level of physical/electrical characteristics and logical command/response behaviour (TS 31.101 family; GSM heritage in TS 51.011). Architectural properties that matter for security research:

- **Key non-exportability by design:** AKA responses are computed in-module; the long-term key is not designed to leave the module through the ME interface.
- **ME as untrusted courier:** the modem relays challenges/responses and presents identities the module authorises it to present. A compromised ME can misbehave procedurally (for example in selection/camping), but specification design denies it the keys needed to impersonate the subscription in AKA.
- **Presentation vs. proof:** identities the ME transmits at initial access (IMSI under legacy conditions; SUCI in 5G) are *presented* values. In legacy regimes presentation precedes proof — the ordering problem of Module 01, Lesson 01, visible here as a module-interface truth: the module authorises presentation of its permanent identity in GSM/LTE initial-access circumstances because the specifications require the ME to do so to bootstrap registration.

### 4.3 GSM SIM application vs. USIM application

| Aspect | SIM application (2G heritage) | USIM application (3G→5G) |
| --- | --- | --- |
| AKA supported | GSM authentication (one-way; SRES/Kc computation) | UMTS AKA, EPS-AKA, 5G AKA / EAP-AKA′ (per profile) |
| Network authentication support | No (network not authenticated to card) | Yes (AUTN verification in-module) |
| Integrity-key outputs | None (no integrity architecture) | IK/CK-class material feeding NAS/RRC contexts (Module 04) |
| Permanent identity | IMSI | IMSI / SUPI (+ SUCI inputs in 5G) |
| Specification anchor | TS 51.011 family (to Rel-4; legacy) | TS 31.102 (Rel-1999 onward) |

Multi-application UICCs let one physical module serve legacy and modern registrations. Assessment must therefore ask *which application was selected for the observed registration* — the module equivalent of Lesson 07's path-set discipline.

### 4.4 eUICC/eSIM note (architectural level only)

Embedded UICC (eUICC) platforms with remote provisioning (eSIM) replace card issuance logistics with operator-profile download under GSMA remote-provisioning architectures. Security questions shift accordingly: provisioning-session authentication, profile-target binding, and lifecycle authorisation become the audited properties (Module 14 touches supply-chain/provisioning themes). The AKA/identity functions of the installed USIM application are unchanged. This course treats eSIM academically; no provisioning procedures are described.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph UICC["UICC (physical platform, TS 31.101)"]
        direction TB
        SIMAPP["GSM SIM application<br/>(legacy; TS 51.011 family)"]
        USIM["USIM application (TS 31.102)<br/>identity + K custody<br/>AKA computation in-module<br/>5G SUCI inputs"]
        POL["Operator policy data<br/>PLMN prefs, ePLMN, access data"]
    end
    subgraph ME["Mobile Equipment / UE (modem) — untrusted for keys"]
        SEL["Application selection"]
        PRES["Identity presentation<br/>IMSI (legacy cond.) / SUCI (5G)"]
        RELAY["AKA relay<br/>(challenge in, response out)"]
        SEL --> PRES
        SEL --> RELAY
    end
    ME <-->|"local card interface<br/>commands/responses; keys stay inside"| UICC
    PRES -.->|"TB-1 initial access"| NET["Network"]
    RELAY -.->|"TB-1/TB-3 AKA exchange"| NET
```

*Figure 1 — Module/application/ME trust placement. The ME presents and relays; the module custodies and computes. Presentation of permanent identity in legacy regimes is specified ME behaviour authorised by the application profile.*

```mermaid
sequenceDiagram
    participant ME as ME / modem
    participant MOD as USIM application
    participant NET as Network (serving)
    Note over ME,MOD: Application selected for this registration
    ME->>MOD: Registration needs identity/presentation inputs
    MOD-->>ME: Authorised identity form<br/>(e.g., IMSI under legacy conditions;<br/>SUCI inputs/form in 5G SA)
    ME->>NET: Initial access / registration
    NET->>ME: AKA challenge material
    ME->>MOD: AKA computation request (in-module)
    MOD-->>ME: Response + session-key material handles<br/>(long-term key never leaves module)
    ME->>NET: AKA response
    Note over NET,MOD: From UMTS onward the module also verifies<br/>network-side AKA tokens (mutual authentication)
```

*Figure 2 — Conceptual AKA participation. Message-level detail is Module 04; no card commands are specified here.*

## 6. Cellular Technologies Involved

- **2G GSM:** SIM application, GSM one-way authentication; module proves subscription, network proves nothing to module.
- **3G UMTS:** USIM, UMTS AKA mutual authentication (module verifies AUTN-class network tokens); integrity keys introduced.
- **4G EPS:** USIM executed EPS-AKA; NAS/AS context derivation inside module+ME boundary per specification split (Module 04).
- **5G SA:** USIM with 5G AKA/EAP-AKA′ support and SUCI computation inputs; home public key provisioned at personalisation.
- **5G NSA/LTE operation:** USIM performs EPS-AKA in the EPC-anchored regime (Lesson 07); SUCI functions are dormant because no 5GC registration occurs.
- **Interworking:** multi-application UICCs and multi-mode MEs select among the above per registration path. The selected application is part of the regime path set.

## 7. Protocols and Interfaces

| Interface / spec family | Role | Security relevance (research level) |
| --- | --- | --- |
| UICC–terminal interface (TS 31.101) | Physical/logical card platform contract | Defines the local trust boundary: key custody inside, relay outside |
| USIM application (TS 31.102) | 3G→5G application characteristics | AKA computation, identity/policy storage, access conditions |
| SIM–ME interface (TS 51.011, legacy) | GSM application characteristics | One-way-authentication era custody model |
| AKA procedures (TS 33.102 / 33.401 / 33.501 families) | Network↔module proof protocols | Module verifies network tokens from UMTS onward; detailed in Module 04 |
| NAS idle-mode functions (TS 23.122) | Consumes module policy data (PLMN prefs/ePLMN) | Selection behaviour audited against provisioned policy |

No card-level command sets, file identifiers for sensitive data, or personalisation procedures are reproduced in this course.

## 8. Authentication and Security Mechanisms

- **Custody:** long-term key (K/Ki) is personalised into the module under operator control and matched to the home AuC/HSS/UDM record. AKA security reduces, at this layer, to custody integrity plus module computation correctness.
- **Proof without disclosure:** challenge–response computation inside the module demonstrates possession without exporting the secret — the foundational smart-card security pattern. GSM's weakness was directional (no network proof), not a custody failure; UMTS+ added in-module verification of network tokens.
- **Session material:** successful AKA yields cipher/integrity key material used by ME/network contexts (Module 04). The module's role ends at derivation/handover of session handles per specification; long-term key hygiene is lifecycle-scoped.
- **Access conditions (PIN/PUK class):** protect module functions against unauthorised *local* use. They neither authenticate the network to the subscriber nor conceal identity at TB-1. Reports must not credit (or blame) PIN mechanisms for AKA outcomes.
- **5G addition:** SUCI computation binds presentation to a home-network public key. Correctness depends jointly on module/ME computation and on provisioning of the *correct* home key — a personalisation-quality property audited under Module 12/14.

## 9. Attack Surface Analysis

Subscriber-module surfaces, each graded and lanelled:

1. **Personalisation/provisioning errors (implementation-dependent).** Wrong or weak identity/key/policy data written at issuance — including, in 5G, wrong SUCI home-network public key (defeats concealment without any protocol flaw). Owner: operator personalisation QA + acceptance testing (Modules 12/14).
2. **Module implementation flaws (implementation-dependent).** Historical public research has periodically reported smart-card implementation weaknesses (for example weak random generation or algorithm-implementation defects in specific card batches/eras). Such findings are vendor/batch-specific, never generation-universal. This course records the class and the grading rule; it presents no flaw details or exploitation path.
3. **ME-side procedural trust (specified behaviour, modern relevance).** The ME presents identities and relays AKA. In legacy regimes, presentation-before-proof is specified (S-1, Module 01 Lesson 08). A malicious ME can additionally misrepresent selection context to its user — a device-integrity finding (UE platform security), distinct from network-side false cells.
4. **Physical possession/theft and local access controls.** PIN retry/PUK lockout economics bound casual misuse; physical attacks on certified modules are out of scope for this course beyond noting certification ecosystems (Common Criteria / GSMA SAS-style assurance) as the defensive layer.
5. **Remote provisioning (eUICC) session trust.** Profile-download authentication and authorisation become TB-equivalent concerns in eSIM estates (implementation-dependent; Module 14).

Explicit non-surfaces: the module does not "leak" keys via AKA by design; GSM-era identity exposure was specified presentation behaviour, not module compromise. Keeping these categories separate is a prerequisite for credible case studies (Module 15).

## 10. Threat Model

- **Assets:** long-term key custody; permanent-identity integrity; provisioned policy correctness (selection data, SUCI key); availability of proof service (AKA computation).
- **Adversary B (false cell):** interacts with the *ME*, not the module directly. Module relevance: specified presentation behaviour determines what B can learn (legacy IMSI conditions) or cannot (SUCI form). B obtains no key material and cannot complete mutual AKA.
- **Adversary A (passive):** same presentation logic without transmission advantage; SUCI + temporary-discipline are the module-involved mitigations.
- **Adversary F (device/ME compromise):** controls presentation/relay and user-visible network state. Bounded by in-module AKA: F cannot forge subscription proof, but can deny service, misreport camping, or drive fallback selection within ME policy latitude.
- **Adversary G (provisioning/supply-chain):** attacks personalisation or eSIM provisioning to plant wrong keys/policies at scale. Controls: audited personalisation, profile-signing/authorisation assurance, acceptance testing (Modules 12/14).
- **Assumptions under test:** module implementation matches its specification/certification claims; personalisation data correct (notably SUCI key); ME/baseband implements selection and AKA relay conformantly; application selected matches intended regime.

## 11. Documented Vulnerabilities and Research

- **Specified presentation behaviour (not a module flaw):** GSM one-way authentication and cleartext IMSI conditions; LTE initial-attach conditions. Grade: standardised; laboratory-demonstrated composition (Module 15).
- **Historical smart-card implementation research:** peer/public reports of implementation defects in specific module generations/batches (weak randomness, algorithm implementation flaws) have appeared over the years. Grade: implementation-dependent, batch-specific; each instance requires vendor/batch evidence. This course asserts no specific product finding.
- **Provisioning-error class (including SUCI key correctness):** recognised in 5G identity-privacy research and GSMA/operator guidance as the principal residual risk to SUCI assurance. Grade: implementation-dependent (Module 14).
- **ME/baseband conformance variance:** modem implementations differ in selection, fallback, and security-policy enforcement; published device research repeatedly shows estate-level outcomes are device-class-dependent. Grade: implementation-dependent (Modules 09/10).
- **No consensus finding** that correctly personalised, conformant USIMs disclose long-term keys through specified AKA interfaces. Claims of "SIM hacking" without batch/specification evidence are graded hypothetical in this course.

## 12. Offensive Security Research Perspective

Analytical boundary for this topic is strict. This course teaches:

1. Specification-level analysis: TS 31.101/31.102 security functions, TS 33.xxx AKA custody assumptions, TS 23.122 policy-data consumption.
2. Provisioning audit design: what personalisation-quality evidence (key correctness incl. SUCI home key, policy lists, access-condition state) an assessor requests from operators/vendors under authorisation (Module 12).
3. Conformance-evidence reading: certification/conformance artefacts that bound implementation claims.

This course does **not** teach card interrogation, personalisation data extraction, cloning, or any interaction requiring physical access to subscriber modules. Authorised laboratory work with test modules belongs under institutional/legal frameworks described in SAFETY-AND-ETHICS (consolidation pending) and Module 12 — never as a lesson exercise here.

## 13. Defensive Security Analysis

- **Personalisation quality:** controlled generation/injection of identities, credentials, policy data, and (5G) SUCI home-network public key; dual-control and audit; acceptance sampling that verifies SUCI computation behaviour against the *intended* home key.
- **Module assurance:** procure certified modules (recognised smart-card assurance schemes) with lifecycle patching/replacement paths; batch-level vulnerability monitoring (vendor advisories, CVE-class tracking per References policy).
- **ME/baseband hardening:** conformant AKA relay and token verification; selection/fallback policy aligned with operator admission decisions; timely baseband security updates treated as safety-critical maintenance.
- **User-layer hygiene (correctly scoped):** PIN protection against casual module misuse; device locking. Explicitly *not* credited against network-side identity exposure.
- **eSIM governance:** provisioning authorisation assurance, profile binding to intended subscription/device, lifecycle revocation paths (Module 14).

## 14. Detection and Mitigation

- **Network-side signals of module/provisioning anomalies (operator telemetry):** AKA failure clusters by batch/IMSI-range (fictionalised in reports), SUCI-resolution failures attributable to key mismatch, application-selection anomalies. Module 11 treats evidence handling; privacy-preserving aggregation is mandatory in reporting.
- **Fleet-level signals:** ME conformance drift after baseband updates (selection/fallback behaviour changes) detected via mobility-record analytics (Lesson 07, Module 01).
- **Mitigation priority:** (1) personalisation correctness (incl. SUCI key) → (2) certified-module estate management → (3) ME/baseband conformance/update discipline → (4) user-layer access controls in their correct, limited role.
- **Detection limit:** passive presentation harvesting against legacy regimes leaves no module-side trace. Module health monitoring never substitutes for presentation-layer closure (SUCI/admission), per Module 01.

## 15. Research Exercise

Using only published specifications and Section 22 references (no modules, no equipment):

1. From TS 31.102's scope (title/abstract level and specification structure), list USIM security functions and mark each as custody, proof, policy, or access-control. Note where 5G SUCI inputs sit.
2. Build a table: Generation | Module application | AKA directionality | Identity presentation form | Module verifies network? Cite TS 33.xxx family per row.
3. Draft a personalisation audit checklist (fictional operator): identity correctness, credential binding to home record, policy-list correctness, SUCI home-key verification method, access-condition initial state. For each item state the evidence artefact requested.
4. Classify three claims by lane/grade: (a) "GSM IMSI exposure was a SIM hack"; (b) "SUCI failed because the home public key was mis-provisioned"; (c) "A compromised phone can forge AKA responses without the module."

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only); fictional device **D-2001**.

### Scenario A — Custody working as designed (fictional)

D-2001 registers on Operator Fictional-01's LTE network. The USIM computes the EPS-AKA response in-module; the ME relays it; the long-term key never leaves the module. Registration succeeds; a GUTI is allocated by the MME. **Lesson:** proof without disclosure is the module's core security service in mutual-AKA generations.

### Scenario B — Presentation before proof (legacy conditions, conceptual)

Under GSM conditions, D-2001 camps and, upon network request when no valid TMSI is usable, its ME presents the IMSI before any network proof exists. The module behaved as specified; the exposure is a *procedure-ordering* property (Module 01), not a custody breach. **Lesson:** blame assignment determines the fix: specification/admission policy, not card replacement.

### Scenario C — Provisioning defeats concealment (fictional, implementation-dependent)

A fictional USIM batch is personalised with an incorrect SUCI home-network public key. SUCI computation executes flawlessly against the wrong key; home resolution fails or falls back operationally. **Lesson:** correct computation ≠ correct provisioning. Audits verify key *identity*, not merely algorithm execution (Module 14).

### Scenario D — Application selection matters (fictional)

A multi-application fictional UICC registers a legacy machine-type subscription via its GSM application in one episode and a modern handset subscription via USIM in another. The analyst records application-per-registration in the path set. **Lesson:** "the SIM" is never a sufficient regime description (Module 01, Lesson 08).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| AKA | Authentication and Key Agreement (module↔home proof protocol; Module 04) |
| AuC | Authentication Centre (home credential; ancestor role to HSS/AUSF-UDM functions) |
| eUICC / eSIM | Embedded UICC / remotely provisioned embedded profile (lifecycle model change) |
| IMSI / SUPI | Permanent subscription identities stored in / presented via the module (Lesson 02) |
| K / Ki | Long-term subscriber key (USIM AKA generations / GSM heritage naming) |
| ME / UE | Mobile Equipment / User Equipment (modem host; untrusted for keys) |
| Personalisation | Controlled writing of identity/credential/policy data into a module |
| SIM application | GSM-era application (TS 51.011 family, legacy) |
| SUCI inputs | Home-network public key and scheme data enabling concealed presentation (Lesson 04) |
| UICC | Universal Integrated Circuit Card (physical platform; TS 31.101) |
| USIM application | UMTS→5G application (TS 31.102): mutual AKA, integrity keys, SUCI inputs |

## 18. Technical Interview Questions

1. Distinguish UICC, SIM application, USIM application, subscription, and ME. Why must an assessment name the selected application per registration?
2. What four security purposes does the module serve? Which one does SUCI provisioning belong to?
3. Why can a compromised ME not forge AKA responses, yet still harm the subscriber? Name two ME-level harms within specification latitude.
4. GSM IMSI presentation before proof: module flaw, ME flaw, or specified behaviour? Defend with Module 01 ordering analysis.
5. What does in-module AUTN-class verification change compared with GSM, from the module's perspective?
6. A SUCI deployment "fails" in the field. List provisioning, computation, and resolution hypotheses and the audit evidence that separates them.
7. Why are PIN/PUK mechanisms irrelevant to TB-1 identity-exposure grading?

## 19. Knowledge Assessment

**Short answers:**

1. Which TS specifies USIM application characteristics, and which specifies the UICC–terminal interface?
2. Where is AKA computed, and what never leaves the module?
3. In 5G, what provisioned item enables SUCI computation?
4. Name the legacy specification family for the GSM SIM application and its status.

**Applied:**

5. Classify (lane, boundary, grade): (a) legacy cleartext IMSI presentation; (b) mis-provisioned SUCI home key; (c) batch-specific card implementation defect report without vendor evidence.
6. Write the personalisation-audit paragraph for fictional Operator Fictional-01 covering items in Exercise 3, stating artefacts requested for each.

**Answer-key outline:** (1) TS 31.102; TS 31.101. (2) Inside the module; long-term key K/Ki. (3) Home-network public key (+ scheme data). (4) TS 51.011 family; Release 4 final, withdrawn from Release 5 (legacy). (5) (a) TB-1 specified behaviour (presentation layer); (b) implementation-dependent provisioning (TB-1 consequence, TB-4-owned QA); (c) ungraded/hypothetical as stated — requires batch evidence. (6) Artefact-based checklist: personalisation records, key-binding verification, policy-list diff vs intent, SUCI test-resolution evidence, initial access-condition state.

## 20. Summary

The subscriber module is a custody computer: it stores the permanent identity and long-term key, computes AKA proofs without exporting secrets, carries operator selection policy, and — in 5G — holds the home public key that makes SUCI concealment possible. GSM SIM and USIM applications differ decisively in network-authentication support, yet both operate under the same presentation-before-proof ordering in legacy initial-access conditions, which is why historical IMSI exposure was specification behaviour rather than card compromise. Modern residual risks concentrate in personalisation correctness (including SUCI key identity), batch-specific implementation quality, ME/baseband conformance, and eSIM provisioning governance — each implementation-dependent and audit-owned. With the custody layer understood, Lesson 02 turns to the identities themselves: IMSI and IMEI structure, assignment, and transmission.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 31.102, *Characteristics of the Universal Subscriber Identity Module (USIM) application* (Release 1999 onward) — https://www.3gpp.org/ftp/Specs/html-info/31102.htm
2. 3GPP TS 31.101, *UICC-terminal interface; Physical and logical characteristics* (Release 1999 onward) — https://www.3gpp.org/ftp/Specs/html-info/31101.htm
3. 3GPP TS 51.011, *Specification of the Subscriber Identity Module – Mobile Equipment (SIM–ME) interface* (Release 4 final; withdrawn from Release 5 — legacy specification) — https://www.3gpp.org/ftp/Specs/html-info/51011.htm
4. 3GPP TS 23.003, *Numbering, addressing and identification* — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
5. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (SUPI/SUCI handling) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
6. 3GPP TS 23.122, *NAS functions related to Mobile Station (MS) in idle mode* — https://www.3gpp.org/ftp/Specs/html-info/23122.htm

**Research context**

7. Subscriber-module implementation research, SUCI provisioning research, and device/baseband conformance research are reviewed with full, verified citations in Modules 09, 14, and 15. No specific product or batch finding is asserted in this lesson.

---
