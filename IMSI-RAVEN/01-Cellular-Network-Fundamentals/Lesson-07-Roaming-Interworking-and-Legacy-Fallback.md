# Lesson 07: Roaming, Interworking, and Legacy Fallback as Architectural Facts

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Explain home/visited roaming architecture and the trust placed in a visited network, across GSM/UMTS, LTE/EPS, and 5G SA (including SEPP-mediated inter-PLMN signalling at research level).
2. Describe PLMN selection and idle-mode NAS functions that choice among networks and radio access technologies (RATs), citing TS 23.122 as the architectural anchor.
3. Distinguish interworking (planned multi-generation operation) from fallback (UE/network movement to a weaker generation) and from roaming (movement across operators), and state why all three affect subscriber-identity exposure.
4. Explain EPS–5GC interworking (including N26 at architectural level), NSA anchoring, and circuit-switched fallback (CSFB, TS 23.272) / IMS voice continuity as mechanisms that import legacy assumptions.
5. For each mechanism, state purpose, interfaces, trust relationships, authentication implications, attack surfaces, documented concerns, IMSI-catcher relationship, and defensive controls.
6. Evaluate claims of the form "5G protects identity" by identifying the actual anchoring, interworking, and fallback configuration required for the claim to hold.

## 2. Introduction

No deployed cellular network is a pure generation. Subscribers roam between operators; devices move between RATs; voice continuity, coverage, and legacy device estates pull working systems back toward earlier architectures. These behaviours are not exceptions to the architecture — they *are* the architecture, specified, engineered, and commercially essential.

For identity research the consequence is decisive: the protection regime that applies to a subscriber at a given moment is determined by the *path actually taken* — home or visited network, SA or NSA anchoring, current RAT and permitted RAT transitions — not by the newest capability anywhere in the system. This lesson treats roaming, interworking, and fallback as architectural facts to be mapped in every assessment, before any vulnerability claim is graded.

## 3. Technical Background

### 3.1 PLMN selection: choosing the network before authenticating to it

Before registration, the UE performs PLMN selection under NAS idle-mode functions (3GPP TS 23.122, *Non-Access-Stratum (NAS) functions related to Mobile Station (MS) in idle mode*). Concepts the analyst must hold separately:

- **Registered PLMN:** the PLMN with which the UE is currently registered (home PLMN at home, visited PLMN while roaming).
- **Equivalent PLMNs (ePLMN):** operator-declared PLMNs treated as equivalent for selection — a configuration/policy input, typically provisioned on the SIM/USIM and in network broadcast contexts.
- **PLMN selection modes and priorities:** automatic versus manual selection, ordered preference lists (home, user-controlled, operator-controlled), and RAT/frequency priorities interact. The full priority machinery belongs to NAS idle-mode specifications; the security-relevant point is that selection is *policy-shaped* and *broadcast-claim-driven* (Lesson 06) before AKA.

A false cell cannot create roaming trust, but selection machinery is the general mechanism by which broadcast claims influence which network context the UE attempts. Roaming analysis therefore begins with: which PLMNs will this UE/subscription accept, in which order, on which RATs?

### 3.2 Home, visited, and the authentication split

Roaming preserves the Lesson 04 split under stress:

- The **visited** network provides radio access and serving-core functions (VLR/SGSN, MME, or AMF), allocates local temporary identities, and relays procedures.
- The **home** network retains the subscriber record and long-term credentials (HLR/HSS, AUSF/UDM), generates authentication material, and — in 5G — retains SUCI de-concealment and authentication confirmation control.

Trust crossing TB-5 therefore carries, by design: subscriber identity (or its concealed form), authentication vectors/confirmation, location/registration data, and charging/policy context. *What* crosses differs by generation:

- **2G/3G roaming (MAP):** IMSI and authentication data cross inter-operator signalling whose historic closed-club assumptions are the documented TB-5 cautionary record (Lesson 05).
- **LTE roaming (Diameter S6a/S8 class):** vectors and subscriber data cross Diameter interconnection under domain-security profiles (deployment-dependent).
- **5G SA roaming (SBI + SEPP):** inter-PLMN service-based signalling is mediated by Security Edge Protection Proxies (SEPPs) with TLS and policy filtering (later-release architecture; Module 14). SUPI itself still de-conceals only at home UDM.

### 3.3 Interworking versus fallback versus roaming

- **Roaming:** horizontal movement across *operators* (PLMN change), RAT may stay constant (for example LTE home → LTE visited).
- **Interworking:** engineered coexistence and mobility between *systems/generations* (for example EPS↔5GC idle mobility via N26; LTE↔3G mobility; IMS voice over packet cores), with identity/context translation at defined functions.
- **Fallback:** movement, by reselection/redirection/voice-continuity mechanism, to a *weaker-assumption* generation (most consequentially toward GSM). Fallback is an outcome of interworking configuration plus selection steering (Lesson 06); its identity consequence is that the weakest admitted generation's procedures govern exposure during the fallback episode.

Confusing the three produces category errors such as "the network is 5G SA, therefore GSM exposure is impossible" in networks whose configuration deliberately permits RAT fallback.

## 4. Architecture and Internal Working

### 4.1 Roaming procedures at research level (all generations)

Conceptually invariant steps:

1. UE selects a visited PLMN (TS 23.122 machinery), camps on a visited cell (Lesson 06).
2. UE registers/attaches via visited RAN to the visited serving core, presenting a temporary identity if accepted, otherwise its permanent identity in the generation's form (cleartext conditions in 2G/3G/4G; SUCI in 5G SA; Module 02).
3. Visited serving core obtains authentication material and subscription data from the home network across TB-5 (MAP / Diameter / SBI-SEPP), then runs AKA with the UE.
4. Visited core allocates a local temporary identity; home retains the permanent mapping. Charging, lawful-interception obligations, and policy are apportioned by roaming agreements and generation mechanisms (forensics boundaries in Module 11; no operational detail).

**Trust reading.** The visited network is trusted to serve, observe session metadata inherent to serving, and relay honestly; it is *not* given long-term subscriber credentials. 5G strengthens the home-control half of this split (AUSF confirmation, home-only SUCI resolution). A malicious or compromised visited network is an insider-class adversary (Lesson 01, class c) — a real threat model, but categorically different from a false cell with no operator standing.

### 4.2 EPS–5GC interworking and N26

Deployments that support idle-mode mobility between EPC and 5GC use interworking anchored at the MME and AMF (N26 reference point, Lesson 04). Identity contexts translate between EPS identities (IMSI/GUTI) and 5GS identities (SUPI/5G-GUTI) at this seam. Security reading:

- The seam is a *policy* seam: which direction of mobility is allowed, whether single-registration or dual-registration models are used, and which temporary-identity mappings persist are configuration decisions with identity-privacy consequences.
- A UE that moves from 5G SA registration into EPS idle mobility re-enters LTE identity conditions for subsequent EPS procedures. SUCI protection is per-registration-context, not a permanent property of the device.
- Translating functions concentrate linkability: whoever operates the translation holds both sides' temporary mappings. Audit scope therefore includes interworking-function logging and access control (TB-4 governance).

5G procedures architecture (registration, mobility, interworking cases) is specified in 3GPP TS 23.502, *Procedures for the 5G System (5GS)*.

### 4.3 NSA anchoring as interworking (EN-DC)

In Non-Standalone deployment (Lesson 02), the eNodeB master node anchors control to the EPC; the NR secondary node adds radio capacity. Identity procedures are EPS procedures. From this lesson's standpoint NSA is classified as *interworking with permanent EPS anchoring*: there is no 5GC registration context, no SUCI presentation, and no N26-style transition to evaluate — the LTE column of Lesson 05's interface map governs in full. Any assessment that analyses NR interfaces for identity handling in an NSA deployment has drawn the wrong architecture.

### 4.4 Voice continuity: CSFB heritage and IMS replacement

**CS Fallback (CSFB in EPS, TS 23.272, *Circuit Switched (CS) fallback in Evolved Packet System (EPS); Stage 2*).** Early LTE was packet-only; CSFB moved voice calls (and SMS via circuit domain) to 2G/3G circuit-switched domains using SGs-class interworking between MME and MSC. Security reading: CSFB episodes are *deliberate generation downgrades for service continuity*, re-importing GSM/UMTS identity and ciphering conditions for the call's duration and signalling.

**IMS voice (VoLTE/VoNR).** Modern deployments carry voice as IMS media over the packet core, eliminating the CSFB downgrade where coverage/capability allow. The architectural direction is therefore away from fallback — but estate realities (coverage layers, legacy devices, roaming partners without IMS voice agreement) keep fallback paths present in many networks. The assessor's question is never "was CSFB specified?" but "which continuity mechanisms are configured, for which populations, in this deployment?"

### 4.5 Legacy fallback as a configuration fact

Fallback arises from the composition of: UE multi-mode capability → PLMN/RAT selection policy (TS 23.122) → broadcast steering (Lesson 06) → network admission policy (which RATs/core domains accept the UE) → service-continuity mechanisms (CSFB class). Each element is independently auditable. Residual exposure is therefore usually a *documented configuration posture* (for example, GSM admission retained for legacy machine-type devices) rather than a hidden defect — and must be reported as risk acceptance with population scoping, not as a surprise vulnerability.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph HOME["Home PLMN (fictional Operator Fictional-01)"]
        direction LR
        HDB["HLR / HSS / AUSF+UDM<br/>permanent record, credentials<br/>SUCI resolution (5G)"]
    end
    subgraph VIS["Visited PLMN (fictional Operator Fictional-02)"]
        direction LR
        VRAN["Visited RAN<br/>camping per Lesson 06"]
        VSERV["Visited serving core<br/>VLR/SGSN, MME, or AMF<br/>local temporary identity"]
        VRAN --> VSERV
    end
    UE["UE<br/>SIM/USIM"]
    UE -->|"camp + register<br/>Imsi / SUCI per generation"| VRAN
    VSERV <-->|"TB-5: MAP / Diameter /<br/>SBI via SEPP"| HDB
    UE -.->|"after AKA: visited-scope<br/>TMSI / GUTI / 5G-GUTI"| VSERV
```

*Figure 1 — Roaming identity split. The visited network learns serving-scope identity; the home network retains permanent identity and credentials. TB-5 carries vectors/data under generation-specific protection.*

```mermaid
flowchart TB
    subgraph PATHS["Identity-regime paths actually taken (conceptual)"]
        direction LR
        SA["5G SA camped<br/>SUCI + 5G AKA"]
        NSA["NSA anchored<br/>EPS-AKA + GUTI"]
        LTE2["LTE camped<br/>EPS conditions"]
        GSM2["GSM fallback<br/>one-way auth conditions"]
        SA -->|"interworking /<br/>reselection (configured)"| NSA
        NSA -->|"inter-RAT steering"| LTE2
        LTE2 -->|"fallback (configured)"| GSM2
        SA -.->|"N26 EPS-5GC<br/>idle interworking"| LTE2
    end
    NOTE["Regime = path actually taken now,<br/>not newest device capability"]
    PATHS ~~~ NOTE
```

*Figure 2 — The RAT/interworking path decides the identity regime. Every arrow is a configuration/policy decision (selection, steering, admission, continuity mechanism).*

## 6. Cellular Technologies Involved

- **PLMN selection machinery:** TS 23.122 idle-mode NAS functions — selection modes, preference lists, ePLMN handling — across 2G/3G/LTE/5G UE behaviours.
- **Inter-system mobility:** EPS↔5GC (N26, single/dual registration models), LTE↔UTRAN/GERAN mobility, 5G↔EPS transitions (TS 23.501 architecture; TS 23.502 procedures).
- **Dual connectivity:** EN-DC (NSA) anchoring; NR-DC and multi-radio variants at architectural level (identity regime follows the control anchor/core).
- **Voice continuity:** CSFB (TS 23.272; SGs interworking) versus IMS voice (VoLTE over EPS, VoNR over 5GC) — service mechanism choice with direct downgrade implications.
- **Roaming signalling generations:** MAP (SS7/SIGTRAN) → Diameter (S8/S6a-class) → SBI with SEPP mediation for inter-PLMN 5G (Module 14). Each step re-engineers TB-5 assurance; estates mix all three.

## 7. Protocols and Interfaces

| Mechanism | Key interfaces | Identity consequence |
| --- | --- | --- |
| Roaming registration (2G/3G) | Um/Iu + MAP (TB-5) | IMSI presented to visited under specified conditions; vectors via MAP |
| Roaming attach (LTE) | Uu + S1-MME; S6a/S8 Diameter (TB-4/TB-5) | EPS conditions; GUTI local to visited MME scope |
| Roaming registration (5G SA) | Uu (SUCI) + N2; SBI via SEPP (TB-5) | SUCI crosses visited; SUPI resolves only at home UDM |
| EPS↔5GC idle interworking | N26 (MME–AMF) | Temporary-identity context translation; regime switches with registration |
| NSA (EN-DC) | eNodeB master (S1/EPC); gNodeB secondary | EPS identity regime in full |
| CSFB voice | SGs (MME–MSC); CS domain procedures | Deliberate downgrade episode to 2G/3G CS conditions |
| IMS voice | SIP/IMS over packet core | No RAT downgrade for voice where deployed/agreed |

Protocol-level weakness analysis for MAP/Diameter/SBI is Module 06; roaming-specific security (SEPP, inter-PLMN authorisation) is Module 14.

## 8. Authentication and Security Mechanisms

- **Home-controlled AKA in roaming:** GSM/UMTS/LTE deliver home-generated vectors to the visited serving node; 5G AUSF additionally confirms responses home-side (HXRES* pattern), so a visited network cannot unilaterally assert successful authentication. The UE-facing exchange remains mutual in 3G+ generations in each regime actually entered.
- **Identity presented per regime:** the roaming UE presents whatever the *current* registration regime specifies — TMSI/GUTI reuse where valid, permanent-identity conditions otherwise (cleartext in defined 2G/3G/4G circumstances; SUCI in 5G SA). Roaming does not weaken or strengthen the presentation by itself; the RAT/core regime does.
- **Temporary-identity scoping:** TMSI/GUTI/5G-GUTI are visited-serving-scoped. Inter-system translation (N26 class) and re-registration create new mappings; linkability analysis must follow mappings through the transition function, whose operator holds both sides (Module 09).
- **Downgrade episodes:** CSFB and inter-RAT fallback re-run authentication under the target regime. A subscriber protected by SUCI in SA receives GSM one-way-authentication treatment during a GSM fallback episode. Protection is episodic, not cumulative.

## 9. Attack Surface Analysis

1. **TB-5 signalling/data surface (Adversary D lane).** Inter-operator MAP/Diameter/SBI reachability: identity/location query and manipulation classes documented in signalling-security research. Impact at population scale; controls are interconnection governance, filtering, SEPP/domain security (Lesson 05). *Not* a false-cell surface.
2. **Visited-network insider surface (class c).** A legitimate visited operator inherently observes serving-scope identity, location-area-level presence, and metadata. Mitigations are architectural minimisation (SUCI: visited never learns SUPI; temporary identities limit linkage) plus contractual/regulatory governance — not radio defences.
3. **Selection/steering surface (Adversary B composition).** PLMN/RAT preference machinery + broadcast steering determine which regime a UE enters, including weaker fallback regimes *if configured*. The surface is configuration: preference lists, broadcast priorities, admission policy, CSFB enablement.
4. **Interworking-translation surface.** N26-class mapping functions concentrate cross-regime linkability (TB-4 governance: access control, logging). Mis-scoped retention re-links temporary identities across regimes.
5. **Anchoring-misclassification surface (analyst-side).** Reporting NSA/EPS-anchored service as SUCI-protected 5G SA manufactures false assurance. Controls: interface-map verification before claims (Lesson 05).

## 10. Threat Model

- **Assets:** permanent identity (home-only in 5G SA), cross-regime linkability (temporary mappings translations), authentication integrity across TB-5, signalling confidentiality in transit.
- **Adversary A (passive):** scope is per-regime: passive collection succeeds only where the entered regime transmits linkable/cleartext identity (GSM/EPS conditions under specified circumstances). Fallback configuration thus enlarges A's opportunity set even in an otherwise SA estate.
- **Adversary B (false cell):** operates inside whichever regime the UE camps in. Roaming/interworking configuration decides the menu of regimes a false cell may be *mistaken within*, and hence which pre-AKA conditions apply. B gains no TB-5 reachability from camping success.
- **Adversary D (signalling intruder):** targets TB-5/interconnection and, in virtualised cores, TB-4 service interfaces. Independent of radio camping; population-scale impact.
- **Adversary class c (visited insider):** legitimate serving access misused. 5G minimises (no SUPI at visited) but cannot eliminate serving metadata; governance, minimisation, and audit are the controls.
- **Assumptions under test:** PLMN preference/ePLMN provisioning current; interworking direction/models as documented; CSFB/IMS posture per population; roaming partners enforce TB-5 protections; translation-function logging governed.

## 11. Documented Vulnerabilities and Research

- **SS7/MAP interconnection exposure:** documented incident/research class (location/identity query abuse through weakly governed interconnection). Grade: documented + experimentally demonstrated in research settings; current prevalence deployment-specific. Not an IMSI-catcher finding (Modules 06/08).
- **LTE/GSM fallback persistence:** specified mechanisms (inter-RAT mobility, CSFB heritage) whose *presence* is configuration-dependent. Published downgrade threat-model research composes selection steering with legacy identity conditions. Grade: standardised mechanisms; exposure implementation-dependent.
- **EPS initial-attach identity conditions in roaming/NSA contexts:** same standardised conditions as home LTE; laboratory false-cell elicitation demonstrated (Module 15). Roaming changes the serving operator, not the condition.
- **5G roaming/SUCI:** specified home-only resolution and SEPP-mediated inter-PLMN SBI (later releases). Residual research: provisioning correctness, interworking translation privacy, SBI authorisation — implementation-dependent. No consensus finding of cleartext SUPI availability to visited networks in correctly provisioned SA roaming.
- **Analyst-misclassification incidents (NSA reported as SA):** recurrent in secondary literature; prevented by interface-map discipline (Lesson 05). Grade: documented analytical error class.

## 12. Offensive Security Research Perspective

Analytical method only; no procedures:

1. Establish the regime path set from specifications and configuration documents: PLMN preferences, broadcast steering, admission policy, anchoring (EPC vs 5GC), interworking models/directions, voice-continuity mechanism per population.
2. For each path, apply the corresponding generation column (identity form, AKA directionality, TB-5 protection) and grade exposure *per path*, with population scoping (for example legacy machine-type estate versus flagship handsets).
3. Keep lanes separate: TB-5 signalling findings (D), visited-insider minimisation findings (c), and TB-1 false-cell conditions (B) are reported as distinct findings with distinct owners.
4. State prerequisites abstractly (control of a campable radio environment; a configured fallback path; interconnection reachability) at the precision defenders require for configuration audit (Module 12).

## 13. Defensive Security Analysis

- **Minimisation by architecture:** verify SUCI provisioning and home-only resolution in SA roaming; enforce temporary-identity discipline in visited serving nodes; minimise TB-5 data carriage to what procedures require.
- **Interconnection governance:** MAP filtering/monitoring, Diameter domain security, SEPP deployment with correct inter-PLMN policy; continuous peer-profile auditing (Modules 06/14 for protocol depth).
- **Admission and steering policy:** scope legacy RAT admission to populations that still require it; remove unnecessary CSFB enablement in favour of IMS voice where agreements/coverage allow; align broadcast steering with the admission decision (Lessons 06–07 composition).
- **Interworking hygiene:** govern N26-class translation functions (access control, log retention, mapping lifetime); document single/dual-registration posture; retest identity handling after interworking changes.
- **Classification discipline:** every assessment states anchoring (SA/NSA), registration regime, and admitted fallback set on page one. Claims lacking these three facts are returned as ungraded.

## 14. Detection and Mitigation

- **TB-5 monitoring:** interconnection operation/peer anomaly analytics (query rates, unusual operations per peer), SEPP/SBI policy-violation telemetry, roaming-partner audit rights exercised on schedule.
- **Regime-path telemetry (serving/home core):** RAT-transition and fallback-episode rates by population; CSFB invocation volumes; interworking translation volumes; sudden steering-policy effects after configuration change.
- **TB-1 correlation:** radio-side anomalies (Lesson 06) evaluated *jointly* with core regime records: e.g., downgrade clustering + broadcast-plan inconsistency raises confidence; either alone stays an observation.
- **Mitigation priority:** (1) close identity surfaces per regime (SUCI correctness, request restraint); (2) shrink the fallback path set by policy; (3) govern TB-5 interconnection; (4) audit translation functions; (5) monitor per boundary with calibrated confidence (Module 10).

## 15. Research Exercise

Using only published specifications and Section 22 references:

1. From TS 23.122, list the inputs to PLMN selection (preference categories, ePLMN, RAT considerations) and mark each as USIM/operator policy, broadcast-supplied, or specification rule.
2. Draw (table form) the regime paths for a multi-mode fictional device across SA, NSA, LTE, and GSM, stating identity form and AKA directionality per path and the configuration element that admits each path.
3. Classify three findings by adversary/boundary/owner: (a) MAP location-query abuse via peer signalling; (b) laboratory false-eNodeB IMSI elicitation; (c) GSM fallback retained for a legacy device fleet.
4. Explain why "SUCI deployed" is an incomplete roaming-privacy conclusion. List the additional facts (provisioning, anchoring, interworking, fallback set, visited temporary-identity policy) required to grade the claim.

## 16. Example Scenarios

Fictional home **Operator Fictional-01**, fictional visited **Operator Fictional-02**, fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only), fictional device **D-2001**.

### Scenario A — SUCI roaming, correctly classified (fictional)

S-1001 roams on Operator Fictional-02's 5G SA network. D-2001 presents SUCI; the visited AMF relays authentication interaction through the roaming SBI path (SEPP-mediated in this fictional later-release deployment) to Operator Fictional-01's AUSF/UDM, which alone de-conceals the SUPI and confirms AKA. The visited AMF allocates a local 5G-GUTI. **Assessment line:** TB-1 identity concealed; TB-5 home-controlled; visited linkability limited to serving-scope temporary identity and inherent serving metadata. Evidence grade: standardised capability, provisioning verified by audit (fictional).

### Scenario B — The incoherent claim (fictional review)

A draft states: "The estate is IMSI-catcher-proof: devices are 5G-capable and SUCI is specified." Review finds: NSA anchoring in the hotel-district cells, GSM fallback admitted for a legacy fleet, and CSFB still enabled for voice. Corrected conclusion: three distinct regime paths, three distinct exposure grades, owners: radio-access strategy (NSA→SA migration), admission policy (GSM scope), voice architecture (IMS migration). **Lesson:** capability brochures do not grade exposure; path sets do.

### Scenario C — Interworking linkability audit (fictional)

Operator Fictional-01 uses EPS↔5GC idle interworking (fictional N26 deployment). The audit asks how long translation mappings persist and who can query them. Finding: retention exceeds operational need, allowing cross-regime session linkage in logs. Remediation is TB-4 governance (minimisation, access control, retention), not a radio change. **Lesson:** interworking concentrates metadata; govern the seam.

### Scenario D — Lane discipline in an incident review (fictional)

Two reports arrive together: unusual MAP queries from a peer (TB-5, Adversary D) and a short-lived anomalous cell (TB-1 observation). The review files them separately, with separate evidence standards and owners, while noting the single investigative question that legitimately joins them: whether any *core* record links the cell observation to a genuine registration. **Lesson:** correlation is a disciplined final step, not an opening assumption.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Anchoring | Core to which control/registration attaches (EPC in NSA; 5GC in SA) |
| CSFB | Circuit Switched Fallback (voice continuity via 2G/3G CS domains; TS 23.272) |
| EN-DC | E-UTRA–NR Dual Connectivity (NSA architecture) |
| ePLMN | Equivalent PLMN treated as home-equivalent for selection |
| Fallback | Movement to a weaker-assumption RAT/generation under configured policy |
| Home / HPLMN | Subscriber's home network / Home PLMN |
| IMS voice | Voice as IMS application over packet core (VoLTE/VoNR), replacing CSFB |
| Interworking | Engineered multi-system coexistence/mobility with context translation |
| N26 | MME–AMF interworking reference point (EPS↔5GC idle mobility) |
| PLMN selection | NAS idle-mode choice of network/RAT context (TS 23.122) |
| RAT | Radio Access Technology |
| Registration model | Single-registration vs. dual-registration EPS/5GC interworking posture |
| Roaming | Service by a visited PLMN on behalf of the home PLMN |
| SEPP | Security Edge Protection Proxy for inter-PLMN 5G SBI (TB-5 mediation) |
| SGs | MME–MSC interworking interface supporting CSFB-era mobility |
| TB-5 | Inter-operator trust boundary |
| Visited PLMN (VPLMN) | Serving network while roaming |

## 18. Technical Interview Questions

1. Distinguish roaming, interworking, and fallback. Give one specified mechanism for each and its identity consequence.
2. Why does the identity regime follow the anchoring/registration path rather than device capability? Illustrate with SA, NSA, and GSM fallback episodes.
3. What does TS 23.122 govern, and which of its inputs are policy/configurable versus specification-fixed?
4. In 5G roaming, what does the visited network learn, what does it never learn, and which functions enforce that split?
5. How did CSFB import legacy assumptions into LTE, and what replaced it architecturally?
6. Why is an N26-class translation function a linkability concentration point? Name three governance controls.
7. A report claims "5G roaming is private because SUCI is specified." List the path-set facts required before grading that claim.

## 19. Knowledge Assessment

**Short answers:**

1. Which TS governs NAS idle-mode PLMN-selection functions?
2. In NSA, to which core is control anchored, and which identity regime applies?
3. Where is SUPI de-concealed during SA roaming?
4. Name the TS for CS fallback in EPS Stage 2.

**Applied:**

5. Classify and assign owners: (a) peer MAP location queries; (b) false-cell IMSI elicitation under LTE conditions; (c) visited operator retaining excessive temporary-mapping logs. State boundary and adversary for each.
6. Operator Fictional-01 moves a district from NSA to SA but retains GSM fallback for a legacy fleet. Write the two-sentence assessment conclusion with correct population scoping and evidence grades.

**Answer-key outline:** (1) TS 23.122. (2) EPC; EPS regime (EPS-AKA/GUTI conditions). (3) Home UDM only. (4) TS 23.272. (5) (a) TB-5/D, interconnection governance; (b) TB-1/B, identity-request/SUCI+admission policy; (c) TB-4/class-c governance, data minimisation/audit. (6) SA population: permanent identity concealed as specified, subject to provisioning audit; legacy-fleet population: GSM conditions apply during admitted fallback — risk accepted/scoped, graded separately.

## 20. Summary

Roaming, interworking, and fallback are specified, configured, commercially necessary behaviours that decide which identity regime governs a subscriber at any moment. PLMN selection (TS 23.122) and broadcast steering choose the entry path; anchoring (EPC vs. 5GC, NSA vs. SA) and interworking seams (N26 class) determine identity form, AKA control, and temporary-identity scoping; voice-continuity mechanisms (CSFB heritage versus IMS) can deliberately invoke legacy regimes. Home control strengthens across generations — culminating in home-only SUCI resolution and AUSF confirmation in 5G SA — while TB-5 signalling governance, visited-network minimisation, translation-function custody, and admission policy remain operator responsibilities. The professional rule of this module is now complete: *name the path set before grading any identity claim.* Lesson 08 synthesises the full 2G-to-5G arc on that basis.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.122, *Non-Access-Stratum (NAS) functions related to Mobile Station (MS) in idle mode* (Release 1999 onward; extended to LTE) — https://www.3gpp.org/ftp/Specs/html-info/23122.htm
2. 3GPP TS 23.272, *Circuit Switched (CS) fallback in Evolved Packet System (EPS); Stage 2* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/23272.htm
3. 3GPP TS 23.502, *Procedures for the 5G System (5GS)* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/23502.htm
4. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
5. 3GPP TS 23.003, *Numbering, addressing and identification* — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
6. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
7. 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS); Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

8. SS7/MAP and Diameter interconnection research, LTE false-base-station research, downgrade-path research, and 5G SEPP/SUCI deployment research are reviewed with full, verified citations in Modules 06, 08, 14, and 15. No prevalence claim about any commercial network is made in this lesson.

---
