# Lesson 01: What Is an IMSI Catcher?

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define an IMSI catcher precisely, distinguishing it from neighbouring concepts (passive interception, legitimate test equipment, compromised legitimate infrastructure, signalling-network intrusion).
2. Explain the conceptual architecture: a false base station (rogue cell) interacting with UEs at the radio edge (TB-1), without valid core-network anchoring.
3. Decompose claimed IMSI-catcher capabilities into the four achievements (camping / identity elicitation / sustained connection / AKA completion) and grade each by generation regime.
4. State what an IMSI catcher can and cannot obtain in each generation, as specified and as demonstrated in published research.
5. Identify the structural conditions that make the classic technique possible (pre-authentication broadcast trust + permanent-identity presentation conditions) and the architectural reforms that remove them.
6. Use course terminology consistently (false cell, rogue base station, IMSI catcher) and recognise marketing/media conflations.

## 2. Introduction

Few terms in telecommunications security are simultaneously so widely used and so imprecisely defined as "IMSI catcher". Media reports apply it to passive listening posts, to lawful-interception systems, to compromised base stations, and to genuine rogue-base-station devices indiscriminately. Professional research requires better: a definition tied to *where* the device acts (TB-1, the air interface), *what it lacks* (valid core anchoring and authentication material), and *what it can* — and cannot — achieve per cellular generation.

This lesson establishes that definition. Historical development follows in Lesson 02; conceptual architecture in Lesson 03; rogue-base-station mechanics at architectural level in Lesson 04; legitimate-vs-rogue comparison in Lesson 05.

## 3. Technical Background

### 3.1 Working definition (course standard)

An **IMSI catcher** is a device that presents itself to User Equipment (UE) as a cellular base station — broadcasting cell/system information and handling initial radio-access signalling — *without valid anchoring in the legitimate core network and without possession of authentication material that would let it complete genuine mutual AKA as the claimed network*. Its security significance derives from UE behaviour at cell selection and initial access: UEs camp on suitable cells based on broadcast claims and measurements before any authentication exists (Module 01, Lesson 06), and in legacy regimes then present permanent identity under specified conditions before network proof (Module 01, Lesson 01; Module 02).

Three clarifications are load-bearing:

1. **The name is historical.** Coined for the GSM IMSI (2G permanent identity), the term persists across generations where the targeted identity differs (IMSI in LTE conditions; SUPI-class objectives attempted against 5G, blocked by SUCI as specified). Professional writing states the *targeted identity and regime*, not just the nickname.
2. **Identity elicitation is the core achievement, not impersonation completion.** In mutual-AKA generations a standalone false cell cannot complete genuine AKA without home material. The privacy harm demonstrated in research is *disclosure during pre-AKA procedures*, achieved without ever impersonating the network successfully.
3. **The device is an edge phenomenon.** Whatever sits behind the false cell in a given implementation (recorder, processor, radio front-end), its security-relevant action occurs at TB-1. Core-side compromise (Adversaries D/E, Module 01) is a different subject with different controls.

### 3.2 Capability decomposition (achievements i–iv)

Inherited from Module 01 Lesson 03 and used normatively hereafter:

- **(i) Camping attraction:** UE selects the false cell as its serving cell under selection rules.
- **(ii) Identity elicitation:** UE presents a permanent (or linkable) identity value in response to pre-AKA procedures.
- **(iii) Sustained connection:** a radio connection/session persists beyond initial procedures (with whatever ciphering state the regime permits).
- **(iv) AKA completion / network impersonation:** the false element completes mutual authentication *as* the claimed network.

Generation-graded summary (specified behaviour; research record in §11):

| Regime | (i) Camping | (ii) Permanent-identity elicitation | (iii) Sustained connection | (iv) AKA completion as network |
| --- | --- | --- | --- | --- |
| GSM (one-way auth) | By design premise (broadcast+measurement) | Specified conditions; demonstrated | Historically possible with weak/absent ciphering options | N/A — UE never authenticates network |
| UMTS | Same premise | Conditioned on identity-request circumstances | Bounded by mutual AKA + integrity | Blocked without home material |
| LTE | Same premise | Demonstrated under initial-attach conditions (lab) | AKA-gated | Blocked without home material |
| 5G SA | Same premise | Blocked by SUCI design (provisioning-correct) | AKA-gated | Blocked without home material |
| 5G NSA | Same premise | As LTE (EPS-anchored) | AKA-gated | Blocked without home material |

*Table 1 — Achievement decomposition by regime. Any claim of the form "IMSI catchers work/don't work against generation X" is incomplete until decomposed per achievement and per deployment path set.*

### 3.3 Why the radio edge is the venue

Cell selection must precede authentication (discovery problem, Module 01). Broadcast system information — PLMN identity, mobility-area identity, steering parameters — is therefore *consumed before it can be verified*. In GSM the UE additionally never gains a specified means to verify the network at all. These two specification facts, composed with permanent-identity presentation conditions, are the complete structural explanation of the classic technique. No implementation bug is required; that is precisely why the reforms that mattered were architectural (mutual AKA, then SUCI, then admission policy), not patch-level.

## 4. Architecture and Internal Working

### 4.1 Conceptual components (kept abstract by design)

At the level this course permits — functional roles, no engineering detail:

- **Radio presentation role:** emulates base-station broadcast and initial-access signalling sufficient for UEs to camp and begin procedures. This is the *only* role that interacts with victims; everything else is local device function.
- **Procedure-handling role:** conducts the pre-AKA exchange elements that elicit identity-bearing responses under regime conditions. In mutual-AKA generations this role *terminates* where genuine AKA material would be required — the decomposition boundary of Table 1.
- **Recording/analysis role (post-collection):** stores elicited identifiers/metadata for later use. Security analysis treats this as ordinary data handling with ordinary custody obligations; it confers no additional network capability.

Deliberately absent from this model: core-network interfaces, valid credentials, network-side tunnelling to a real operator core. A device possessing those would no longer be an unanchored false cell but a compromised/insider element — Adversary C/D territory (Module 01), analysed separately.

### 4.2 Interaction sequence (conceptual, generation-parameterised)

1. UE discovers and camps on the false cell (i) under selection rules applied to broadcast claims + measurements.
2. Initial-access procedures proceed. Where regime conditions permit permanent-identity requests/conveyance before AKA, the UE presents its IMSI (GSM/LTE conditions) — achievement (ii).
3. Authentication step: in GSM, one-way exchange with historically weak/absent ensuing ciphering options (iii); in mutual generations, the false element cannot complete genuine AKA (iv blocked), and the interaction fails or terminates at that boundary.
4. In 5G SA, step 2 presents SUCI instead; observer-side recovery of SUPI does not occur absent provisioning/implementation defects (graded separately).

No message contents, parameter values, timings, or radio characteristics are specified in this course. Module 05 develops the threat-model formalisation; Module 08 grades documented techniques.

### 4.3 Relationship to legitimate infrastructure

A legitimate base station differs from the false cell not in radio physics but in *anchoring*: authenticated transport to a serving core, participation in handover/mobility with peers, core-issued security contexts, operations/governance oversight. Lesson 05 tabulates the full comparison. The definitional point here: remove anchoring and the radio presentation becomes unauthenticated claim-making — which is sufficient for (i), conditionally sufficient for (ii) in legacy regimes, and never sufficient for (iv) in mutual-AKA regimes.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph EDGE["TB-1 — radio edge (venue of the threat)"]
        direction LR
        UE["UE<br/>camps by broadcast claims<br/>+ measurements"]
        LEGIT["Legitimate base station<br/>anchored to core"]
        FALSE["False cell (IMSI-catcher role)<br/>broadcast claims only<br/>no core anchoring"]
        UE -->|"camps (i)"| LEGIT
        UE -.->|"may camp (i)"| FALSE
    end
    subgraph CORE["Operator core (TB-3/TB-4)"]
        SERV["Serving core<br/>AKA authority via home"]
        HOME["Home HLR/HSS/UDM<br/>keys, vectors, SUCI resolution"]
        SERV --- HOME
    end
    LEGIT -->|"S1 / NG anchored<br/>security contexts"| SERV
    FALSE -.->|"no anchored path<br/>(iv) blocked"| SERV
    UE -->|"pre-AKA presentation<br/>(ii) regime-dependent"| FALSE
    UE -->|"AKA with home material"| SERV
```

*Figure 1 — The false cell occupies the TB-1 presentation role without TB-3 anchoring. Achievements (i)–(iv) map to edges: camping (broadcast), elicitation (pre-AKA presentation), connection (regime-dependent), AKA completion (anchored path — absent).*

```mermaid
flowchart TD
    CAMP["(i) UE camps on false cell"] --> PRES{"(ii) Regime permits permanent<br/>presentation pre-AKA?"}
    PRES -->|"GSM/LTE conditions"| ELICIT["IMSI disclosed to false cell"]
    PRES -->|"5G SA + correct SUCI"| SUCI2["SUCI only; SUPI not disclosed"]
    ELICIT --> CONN{"(iii) Sustained connection?"}
    SUCI2 --> CONN
    CONN -->|"GSM weak/no cipher options"| SUST["Session may persist (legacy)"]
    CONN -->|"mutual-AKA regimes"| AUTH{"(iv) Genuine AKA completable<br/>without home material?"}
    AUTH -->|"No (all mutual regimes)"| FAIL["Interaction terminates at AKA boundary"]
    AUTH -->|"GSM: one-way, n/a"| SUST
```

*Figure 2 — Capability funnel. The privacy-critical branch is (ii); the popularly imagined branch (iv) is blocked throughout the mutual-AKA era.*

## 6. Cellular Technologies Involved

- **2G GSM:** the original venue — one-way authentication, cleartext IMSI conditions, optional/weak ciphering. Every achievement except meaningful (iv) (inapplicable) is specified-possible; (i)/(ii) extensively demonstrated.
- **3G UMTS:** mutual AKA + integrity close unauthenticated-network completion; identity-request conditions and GSM fallback composition remain deployment-graded.
- **4G LTE:** mutual EPS-AKA coexists with specified initial-attach IMSI conditions — the research-surprise case (ii) without (iv), laboratory-demonstrated.
- **5G SA:** SUCI breaks (ii) as specified (provisioning-correct); residuals are fallback/NSA paths, implementation defects, and temporary-identity linkage.
- **5G NSA:** EPS column applies; (ii) conditions as LTE for anchored registrations.
- **Multi-mode reality:** path sets (Module 01 Lesson 07) decide which row applies per episode. Estate claims require path enumeration.

## 7. Protocols and Interfaces

Only TB-1 interfaces are exercised by the false cell: Um/Uu broadcast and initial-access signalling (Module 01 Lessons 05–06; Module 06 for protocol depth). NAS/RRC content is handled at the level of *which identity is presented pre-AKA* (Module 02); no messages are reproduced here. Interfaces the false cell does **not** possess — S1/NG anchoring, Diameter/SBI home paths, MAP — are precisely the deficit that blocks (iv) and limits the device to pre-AKA yields. This negative interface list is itself an analytical result: it explains why core-side hardening, while essential against Adversaries C/D, cannot by itself close the TB-1 presentation surface, and why TB-1 presentation closure (SUCI/admission/request-restraint) is the primary countermeasure class.

## 8. Authentication and Security Mechanisms

- **GSM:** network-to-UE authentication absent; UE-to-network proof one-way. The false cell needs no credentials to receive presentations and historically faced optional ciphering thereafter.
- **UMTS/LTE/5G AKA:** mutual verification binds the exchange to home-generated material. A false cell without an anchored serving core cannot mint valid network tokens; (iv) is blocked by cryptography plus anchoring absence, not by detection.
- **SUCI (5G SA):** presentation protection independent of AKA outcome — even the *attempted* elicitation yields only concealed form. Provisioning correctness is the audit crux (Module 02 Lesson 04).
- **Temporary identities:** valid-context operation avoids permanent presentation in routine flows (all generations); lifecycle failures (Module 02 Lesson 03) modulate residual linkage risk but do not restore (ii) against disciplined SA/LTE-context operation.

## 9. Attack Surface Analysis

The IMSI-catcher surface, stated once normatively (register IDs from Module 02 Lesson 05):

- **ID-1 (primary):** cleartext permanent-presentation conditions reached after camping — GSM specified; UMTS/LTE conditional; SA closed by SUCI design. This is *the* IMSI-catcher surface; everything else is composition or consequence.
- **ID-2:** temporary-lifecycle weaknesses amplifying linkage around camping episodes.
- **ID-3:** SUCI realisation defects (provisioning/scheme/computation) reopening presentation exposure in SA estates.
- **ID-4:** equipment-plane association harvested during false-cell sessions in legacy flows.
- **Path-set multiplier (Module 01 S-2):** fallback/interworking configuration re-supplies ID-1 conditions inside nominally modern estates.

Explicitly *not* IMSI-catcher surfaces: TB-4/TB-5 signalling/data compromise (ID-5, Adversary D/E lanes), legitimate-node compromise (R2, Adversary C), and passive-only harvesting where no camping is induced (Adversary A — related privacy surface, different mechanism, SUCI-mitigated identically at presentation layer). Module 08 maintains lane discipline across all technique families.

## 10. Threat Model

- **Asset:** permanent subscription identity (and episode linkability) confidentiality against unauthorised radio-edge parties.
- **Adversary B (false-cell operator):** prerequisite abstraction — control of a radio environment in which target UEs may camp, plus regime conditions permitting (ii). No core credentials, no home material, no network position assumed. Objectives graded by achievement attained (Figure 2), never by device nickname.
- **Adversary A (passive):** same presentation-layer yields where cleartext conditions exist, without (i). SUCI + temporary discipline are the counters; detection is inapplicable.
- **Excluded adversaries (separate lanes):** C (legitimate-node compromise), D (signalling/data intrusion), E (subscriber-data insider), class-c (visited insider). Their inclusion in "IMSI catcher" reporting is a Category-ID-6 error (Module 02 Lesson 05).
- **Defender assumptions under test:** path set enumerated (SA/NSA/fallback per population); SUCI provisioning verified; serving identity-request restraint configured; temporary lifecycle disciplined; admission policy current.

## 11. Documented Vulnerabilities and Research

- **GSM:** specified properties (one-way auth, cleartext conditions, weak/optional ciphering) with two decades of laboratory and field demonstrations of (i)/(ii) and legacy (iii). Grade: standardised + experimentally demonstrated. Full record: Module 15 Lesson 02.
- **LTE:** peer-reviewed/public laboratory research (mid-2010s onward) demonstrated (ii) via false base stations under initial-attach conditions, with (iv) blocked — the finding that redefined the field's understanding of mutual-AKA limits. Follow-on work on conditions, prevalence factors, and mitigations. Grade: experimentally demonstrated (lab); field prevalence deployment-dependent. Module 15 Lesson 03.
- **UMTS:** mutual AKA as specified blocks (iv); identity-request conditions + GSM fallback composition studied as conditional surfaces. Grade: standardised mechanisms; exposure deployment-graded.
- **5G SA:** SUCI specified to block (ii); research addresses provisioning, null-scheme policy, downgrade composition, and linkability. No consensus demonstration of (ii) against correctly provisioned SA. Grade: standardised capability; residuals implementation-dependent. Module 15 Lesson 04.
- **Detection literature:** observation-method research with explicit false-positive analysis (Module 10); no single indicator accepted as proof.

## 12. Offensive Security Research Perspective

This course teaches no offensive procedure. The professional research stance toward the subject is:

1. **Decompose before discussing:** every capability claim restated as achievements (i)–(iv) × regime × path set, evidence-graded (Table 1 format).
2. **Specify conditions, not recipes:** prerequisites stated abstractly (campable environment; named presentation condition; anchoring absence) at the precision defenders need for configuration audit and detection design.
3. **Respect the AKA boundary:** laboratory elicitation results are reported with their blocked-(iv) half attached; extrapolation to operational networks requires deployment evidence, not assertion.
4. **Work only in authorised isolation:** any practical validation in the wider profession occurs in shielded/authorised laboratory environments with test subscriptions and legal clearances (Modules 07/12). This course neither provides nor substitutes for such authorisation.

## 13. Defensive Security Analysis

Defences by achievement targeted:

- **Against (ii) — primary:** SUCI correctness (SA), generational admission/path closure, serving-node identity-request restraint, temporary-identity validity maximisation. Rationale: if permanent identity is never presented recoverably, camping success is privacy-inert at the permanent layer.
- **Against (iv) — already architectural:** mutual AKA + home-confirmed confirmation + anchoring absence. Maintain: reject configurations weakening AKA enforcement/downgrade protections; audit interworking seams.
- **Against (i) — bounded:** selection cannot be authenticated pre-AKA by design; manage via broadcast/steering configuration hygiene, planning-data integrity for corroboration, and downgrade-steering minimisation. Accept (i) as premise; deny its conversion to (ii).
- **Against (iii) consequences (legacy):** ciphering/integrity enforcement where regimes permit; GSM-column retirement/scoping remains decisive.
- **Detection layer:** corroborated multi-indicator observation (Module 10) for residual active anomalies (downgrade clusters, broadcast-plan inconsistencies), with confidence stated and confounders listed. Detection complements closure; it never substitutes for it.

## 14. Detection and Mitigation

- **Detection posture:** because (i) is a design premise and (ii) is regime-conditional, detection cannot key on camping alone. Actionable indicators cluster around *regime anomalies*: unexpected downgrade traversals, identity-request-rate spikes at serving cores, broadcast parameters inconsistent with operator plans — each requiring corroboration and confounder exclusion (Module 10 methodology; Module 01 Lesson 06 table).
- **Mitigation priority:** (1) presentation closure (SUCI/admission/request-restraint) → (2) temporary lifecycle discipline → (3) AKA-boundary configuration integrity → (4) corroborated detection/response playbooks.
- **Reporting rule:** detection claims name regime, path, indicators, confounders excluded, and confidence. "IMSI catcher detected" without decomposition is returned ungraded.

## 15. Research Exercise

Using Module 01–02 materials and Section 22 references only:

1. Reproduce Table 1 from specifications (cite architecture/security families per regime row). Flag any cell requiring deployment evidence as implementation-dependent.
2. Take three popular claims — "IMSI catchers are a myth on modern phones", "false base stations can impersonate any 5G network", "5G ended IMSI catchers" — and rewrite each as decomposed (i)–(iv) × path-set statements with grades.
3. For fictional Operator Fictional-01 (SA handsets, NSA district, GSM legacy fleet), file four findings: one per achievement-relevant surface, each with boundary, lane, owner, and retest artefact.
4. Explain in one paragraph why core hardening (TB-3/TB-4) cannot substitute for TB-1 presentation closure against Adversary B — and vice versa for Adversary D.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only); fictional device **D-2001**.

### Scenario A — Decomposition of a laboratory-style claim (conceptual)

Published-style result (fictionalised): under LTE initial-attach conditions, a false cell elicited the IMSI; AKA was not completed. Correct report: "(ii) demonstrated under stated conditions; (iv) blocked by mutual AKA; field prevalence requires deployment evidence (path set, request policy)." **Lesson:** both halves travel together or the finding is propaganda.

### Scenario B — Nickname discipline (fictional review)

A draft calls a seized passive spectrum recorder, a compromised legitimate eNodeB, and a false-cell device all "IMSI catchers". Review re-files them as Adversary A equipment observation, Adversary C infrastructure compromise, and Adversary B false cell respectively — three investigations, three owners. **Lesson:** §3.1 definition as quality gate.

### Scenario C — SA camping without yield (conceptual)

Under a false-cell threat model, D-2001 camps (i) on an SA-presenting false cell and presents SUCI; no permanent identity is disclosed; AKA cannot complete. Detection interest shifts (correctly) to *why* camping occurred (broadcast/plan anomaly) and whether any fallback path was traversed. **Lesson:** in SA, (i) without path context is privacy-inert at the permanent layer.

### Scenario D — Estate sentence repair (fictional)

"Our 5G network is immune to IMSI catchers" is returned ungraded. Compliant replacement enumerates populations/paths (SA handsets: (ii) blocked as specified, provisioning artefacts listed; NSA district: EPS conditions; legacy fleet: GSM conditions by admitted configuration) with per-path owners. **Lesson:** Module 01 discipline applied to the module's title concept.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Achievement (i)–(iv) | Camping / identity elicitation / sustained connection / AKA completion (§3.2) |
| Anchoring | Valid attachment of a base station to the serving/home core (absent by definition in a false cell) |
| Adversary B | False-cell operator without core credentials (course model) |
| False cell / rogue base station | Base station role presented without legitimate anchoring (course synonyms; "rogue" preferred for infrastructure framing) |
| IMSI catcher | Historical nickname for the false-cell identity-elicitation threat (define by regime+identity, §3.1) |
| Path set | Reachable regime paths per population (Module 01 Lesson 07) |
| Presentation layer | Pre-AKA identity conveyance whose closure defeats (ii) |
| TB-1 | UE↔RAN air-interface trust boundary (venue of the threat) |

## 18. Technical Interview Questions

1. Define an IMSI catcher in one sentence containing anchoring and AKA conditions. Why is the nickname alone insufficient?
2. Decompose capability across (i)–(iv) for GSM, LTE, and 5G SA. Which achievement carries the privacy harm in the LTE research record, and which popularly imagined achievement remained blocked?
3. Why does core hardening not close the false-cell surface, and why does SUCI not close core-intrusion surfaces?
4. A device records cleartext IMSIs passively without transmitting. Is it an IMSI catcher under §3.1? Which adversary class and controls apply?
5. What two specification facts compose the classic technique's structural explanation?
6. State the compliant replacement for "5G ended IMSI catchers" for a mixed SA/NSA/legacy estate.
7. Why must detection claims be decomposed before confidence is stated?

## 19. Knowledge Assessment

**Short answers:**

1. What anchoring property defines a false cell's deficit?
2. In mutual-AKA regimes, which achievement is cryptographically blocked without home material?
3. Which reform blocks achievement (ii) in 5G SA, and what deployment artefact verifies it?
4. Name the venue trust boundary for IMSI-catcher action.

**Applied:**

5. Classify by adversary/boundary/grade: (a) passive cleartext harvesting on GSM; (b) laboratory LTE false-cell IMSI elicitation; (c) compromised legitimate eNodeB relaying manipulated signalling.
6. Rewrite: "Police IMSI catcher impersonated the network and read all messages." — into decomposed, regime-specific, gradeable form (no operational detail).

**Answer-key outline:** (1) Absence of valid core anchoring (no S1/NG home path, no AKA material). (2) (iv) AKA completion/network impersonation. (3) SUCI concealment; provisioning-correctness evidence (home-key QA + resolution/scheme telemetry). (4) TB-1. (5) (a) A/TB-1/standardised+demonstrated; (b) B/TB-1/experimentally demonstrated (lab), (iv) blocked; (c) C/TB-2–TB-3/implementation-dependent — not an IMSI catcher. (6) Per-regime decomposition: camping base rate, presentation conditions per generation/path, AKA-boundary block in mutual regimes, ciphering-state caveats for legacy columns; grades and conditions attached.

## 20. Summary

An IMSI catcher is an unanchored false base station whose entire security significance lies in pre-AKA identity presentation at the radio edge. Decomposed honestly, its achievements separate cleanly by generation: camping is a universal design premise; permanent-identity elicitation was specified in GSM, conditional-and-demonstrated in LTE, and is blocked by SUCI design in correctly provisioned 5G SA; sustained legacy sessions were a GSM-era composition; genuine AKA impersonation has been cryptographically unavailable throughout the mutual-AKA era. Defences therefore concentrate on presentation closure and path-set discipline, with detection as corroborated residual control. Lesson 02 traces how this understanding developed historically — each era's findings graded by what they actually demonstrated.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.003, *Numbering, addressing and identification* — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
2. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
3. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
4. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
5. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

6. GSM-era identity-exposure research, LTE false-base-station studies, and 5G SUCI/downgrade research are reviewed with full, verified citations in Module 15 (Lessons 01–04). Historical narrative in Lesson 02 follows the same evidence grading; no incident is asserted without a verifiable record.

---
