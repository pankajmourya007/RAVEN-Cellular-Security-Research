# Lesson 03: IMSI Catcher Architecture (Conceptual)

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Decompose the false-cell system into functional roles (radio presentation, pre-authentication procedure handling, local processing/recording) and state what each role can and cannot achieve.
2. Place every role against trust boundaries TB-1…TB-5 and explain why the architecture's defining property is a *missing* anchoring path, not any present component.
3. Describe generational regime variants (GSM, UMTS, LTE, 5G SA, 5G NSA) showing where the conceptual architecture terminates at the AKA boundary or at the SUCI presentation.
4. Distinguish standalone false cells from relay/architecture variants at concept level (without core credentials, still TB-1 phenomena) and grade their differing capability ceilings.
5. Map each architectural element to defensive countermeasures and detection opportunities.
6. Recognise architectural overclaims (for example "decrypts calls", "impersonates the core") by reference to missing components.

## 2. Introduction

Lesson 01 defined the subject by its deficit — a base-station presentation without core anchoring. This lesson gives that deficit an architecture: the minimal functional roles a false cell must conceptually embody to interact with UEs at all, the boundary each role touches, and the hard ceiling imposed by the roles it cannot embody (no home material, no anchored core path, no SUPI resolution capability).

The treatment is deliberately abstract. Real devices differ in engineering; security analysis depends only on roles and interfaces, which are generation-invariant. Where implementations differ above this abstraction (commercial products, research testbeds, state systems), this course grades recorded capabilities per achievement (i)–(iv) without describing construction.

## 3. Technical Background

### 3.1 Roles, not boxes

Public discussion fixates on hardware ("suitcase", "vehicle", "SDR"). Security analysis needs roles:

- **R1 — Radio presentation role.** Generates the physical-layer presence and broadcast-layer claims of a cell: synchronisation structure, system-information content claiming an identity (PLMN, area, cell parameters, steering data). Touches TB-1 only. Success criterion: safety of *claims* sufficient for UE selection logic to consider camping (achievement i). Nothing in R1 is authenticated by the UE before camping (Module 01 Lesson 06).
- **R2 — Initial-access procedure role.** Handles the opening signalling exchanges on the dedicated/control channels of the regime: enough of the pre-AKA procedure to reach the identity-presentation step. Touches TB-1 signalling plane. Success criterion: (ii) where regime conditions present permanent identity pre-AKA.
- **R3 — Local processing/recording role.** Parses responses, records identifiers/metadata, manages the device itself. Touches no network boundary except through R1/R2. Security relevance is ordinary data custody (retention, protection), not network capability.

Explicitly absent roles (the deficit):

- **No anchored core role:** no S1/NG association to a serving core, hence no core-issued security contexts, no vector delivery, no mobility management.
- **No home role:** no HLR/HSS/UDM access, no SUCI private-key resolution, no AKA-vector generation.
- **No legitimate RAN-infrastructure role:** no backhaul, O&M, synchronisation trust, or planning authority — presence is self-asserted.

### 3.2 Why the AKA boundary is architectural, not procedural

In mutual-AKA regimes the UE verifies network-side tokens derived from home-generated material (Module 01 Lesson 08; Module 04 detail). An unanchored false cell cannot produce valid tokens and cannot fetch them (no home path). The interaction therefore terminates at the AKA boundary *by construction*: R2 can walk the UE up to the identity-presentation step (regime permitting) and no further. This is why LTE research could demonstrate (ii) while (iv) remained not merely unachieved but *unachievable* for the architecture — a stronger statement than "the researchers didn't try".

In GSM the boundary is absent by specification: the UE never verifies network tokens (none exist). R2's walk continues into one-way authentication exchange and historically into ciphering-state compositions (achievement iii), bounded by specification options rather than by missing roles.

### 3.3 Standalone vs. relay variants (conceptual ceilings)

Research and incident literature distinguish, at concept level:

- **Standalone false cell:** R1+R2+R3 only. Ceiling: (i) + conditional (ii) [+ legacy (iii) compositions in GSM].
- **Relay variant (conceptual):** R1/R2 fronting a relay path toward a *genuine* network interaction, still without the operator's own credentials/anchoring authority. Ceiling analysis changes at the margins (session persistence, traffic exposure) but the UE-facing presentation conditions governing (ii) are regime properties, unchanged by relaying. This course notes the variant class for threat-model completeness (Module 05) and provides no relay mechanics.

Both variants remain TB-1 phenomena. Neither acquires home material, SUPI resolution, or (iv) in mutual regimes. Claims beyond these ceilings indicate either a different adversary (C/D/E compromise) or unsubstantiated reporting — graded accordingly in Module 08.

## 4. Architecture and Internal Working

### 4.1 Role-to-boundary placement

| Role | Boundaries touched | Interfaces exercised | Ceiling contribution |
| --- | --- | --- | --- |
| R1 radio presentation | TB-1 | Broadcast/synchronisation channels (Um/Uu) | Enables (i) universally (premise) |
| R2 initial-access handling | TB-1 (signalling) | Pre-AKA NAS/RRC-class exchanges (unprotected phase) | Enables conditional (ii); GSM-only (iii) compositions |
| R3 local processing/recording | None (local) | Device-internal | Custody obligations only |
| *(absent)* anchored core role | TB-3 (missing) | S1/NG, peer RAN | Without it: no contexts, no vectors → (iv) blocked |
| *(absent)* home role | TB-4/TB-5 (missing) | MAP/Diameter/SBI home paths; SUCI resolution | Without it: no SUPI recovery, no home confirmation |

### 4.2 Generational walk-through (conceptual)

- **GSM:** R1 broadcast (BCCH-claimed LA/PLMN) → R2 handles location-update opening → IMSI presented under specified conditions (ii) → one-way auth exchange → ciphering per negotiated/specified options (iii compositions historically documented). Absent roles are not missed by the UE because the specification never asks for their proofs.
- **UMTS:** R1 (Uu broadcast) → R2 reaches identity-request circumstances → conditional (ii) → mutual AKA demanded: absent home role blocks (iv); interaction terminates. Integrity protection raises R2's cost beyond the opening steps.
- **LTE:** R1 (MIB/SIB-claimed PLMN/TAC/steering) → R2 initial-attach handling → (ii) under no-valid-context conditions (laboratory-demonstrated) → EPS-AKA boundary → termination absent anchoring. S1-class interfaces absent throughout (negative list holds).
- **5G SA:** R1 (SSB/SIB1 claims) → R2 registration handling → SUCI presented (no (ii)); home resolution unreachable (absent home role + no private key); AKA boundary blocks (iv). Residuals architectural only via path composition (fallback regimes where R2 faces LTE/GSM procedures instead).
- **5G NSA:** R1/R2 face EPS procedures (eNodeB-master fiction); LTE row applies wholly.

### 4.3 Data flows and custody (defensive reading)

Elicited identifiers/metadata accumulate in R3. From a defensive standpoint this creates a *seizure-and-custody* surface (device forensics under legal process, Module 11) rather than a network surface. Retention inside R3 mirrors operator-side retention questions (Module 02 Lesson 06): the harm window is set by how long elicited data persists and who can join it with other datasets. Course analysis treats R3 holdings as sensitive personal data under applicable law; no handling procedures are taught.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph FALSE["False-cell system (conceptual roles)"]
        direction TB
        R1["R1 Radio presentation<br/>broadcast claims (TB-1)"]
        R2["R2 Initial-access handling<br/>pre-AKA exchanges (TB-1)"]
        R3["R3 Local processing / recording<br/>(no network boundary)"]
        R1 --> R2 --> R3
    end
    UE["UE"]
    UE -->|"camps (i) on claims"| R1
    UE -->|"presents identity pre-AKA (ii)<br/>regime-dependent"| R2
    R2 -->|"records"| R3
    subgraph ABSENT["Absent roles (defining deficit)"]
        direction TB
        AC["Anchored core role<br/>S1/NG, contexts, vectors — MISSING"]
        AH["Home role<br/>HLR/HSS/UDM, SUCI resolution — MISSING"]
    end
    FALSE -.->|"cannot reach"| ABSENT
    NOTE["Ceiling: (i) + conditional (ii)<br/>(iv) blocked in mutual-AKA regimes"]
    ABSENT ~~~ NOTE
```

*Figure 1 — Role architecture with defining absences. The diagram's content is mostly what is not there.*

```mermaid
flowchart TB
    subgraph REG["Regime walk (where the architecture stops)"]
        direction LR
        G["GSM<br/>no AKA boundary<br/>(ii)+(iii) legacy comps."]
        U["UMTS/LTE<br/>AKA boundary<br/>(ii) conditional, then stop"]
        S["5G SA<br/>SUCI presentation<br/>no (ii); AKA stop"]
        N["5G NSA<br/>as LTE"]
        G ~~~ U ~~~ S ~~~ N
    end
    DEF["Defence maps to stops:<br/>SUCI/path closure kills (ii) premise;<br/>mutual AKA already kills (iv)"]
    REG ~~~ DEF
```

*Figure 2 — Generational stopping points. Architecture is constant; regimes move the wall.*

## 6. Cellular Technologies Involved

- **Radio/broadcast layer:** synchronisation and system-information structures per RAT (BCCH/BCH, MIB/SIB1, SSB/SIB1 lineages; Module 01 Lesson 06). R1 must be *regime-shaped* (a GSM-shaped presentation does not elicit LTE procedures and vice versa) — the architectural reason false cells are generation-specific.
- **Signalling layer:** pre-AKA NAS/RRC-class exchanges (unprotected phase only). R2 terminates where security activation would require core-issued material.
- **Identity layer:** presented forms per regime (IMSI conditions, SUCI, temporaries; Module 02). R2's yield is bounded by Module 02's ladder.
- **No core technologies:** S1AP/NGAP, Diameter/SBI, MAP — all absent (negative list). Their absence is verifiable in incident analysis by the *lack* of corresponding core records (Module 11 correlation discipline).

## 7. Protocols and Interfaces

Interfaces exercised: Um/Uu broadcast and initial-access channels only (Module 01 Lesson 05 / Module 06 depth). Interfaces absent (analytically decisive): S1-MME/N2 anchoring, X2/Xn peer, S6a/Nudm home paths, MAP interconnection. Protocol claims in false-cell reporting are graded by which side of this exercised/absent line their artefacts sit: TB-1 artefacts support (i)/(ii) claims; (iv) claims require anchored-path artefacts (core records, vector provenance) that standalone/relay architectures cannot produce.

## 8. Authentication and Security Mechanisms

- **Mutual AKA as wall:** token verification inside the USIM against home-generated material (UMTS onward) converts R2's reachable depth into a hard architectural stop. GSM's absent wall is the historical exception that defined the device era.
- **SUCI as presentation shield:** SA R2 encounters concealed form regardless of R2 depth; no absent-role possession (short of home private key, TB-4 custody) unwraps it.
- **Ciphering/integrity as post-boundary properties:** where (iii) compositions existed (GSM), they depended on specification options (ciphering negotiable/absent, no integrity), not on false-cell sophistication — grading per regime/configuration in Module 08.
- **Temporary identities as yield reducers:** valid-context UEs present temporaries in routine flows; R2's (ii) yield concentrates at bootstrap conditions (Lesson 04).

## 9. Attack Surface Analysis

Architectural surfaces (false-cell system as attack platform):

1. **AS-1 Presentation-claim surface (R1).** Broadcast/steering claims as attacker-controlled inputs to UE selection. Surface is specification premise (discovery-before-authentication); managed by configuration hygiene and plan corroboration, not eliminable at TB-1.
2. **AS-2 Pre-AKA procedure surface (R2).** Identity-request/presentation conditions per regime (ID-1). The surface SUCI/admission/request-restraint close.
3. **AS-3 Recording custody surface (R3).** Elicited-data concentration; seizure/legal-process and breach lanes. Controls are legal/organisational (Module 11), not radio.
4. **AS-4 Regime-confusion surface (analytical).** Reports crediting R1/R2 with anchored-role powers (decryption of protected traffic, core impersonation, SUPI recovery). Controlled by negative-list discipline (this lesson) in review.

No AS item above grants (iv) in mutual regimes. Any artefact claiming otherwise is re-lanelled to Adversary C/D/E investigation.

## 10. Threat Model

- **Asset:** permanent-identity confidentiality at TB-1; secondarily episode linkability and (legacy) session confidentiality.
- **Adversary B capabilities (architectural ceiling):** R1 claims + R2 pre-AKA handling + R3 recording. No anchored path, no home material, no resolution keys. Planning assumption: UE multimode/path-set reachability per target population is the swing variable (Module 01 Lesson 07).
- **Environment assumptions:** campable radio environment; target regime(s) admitted by path set; serving-core configurations (request restraint, paging, admission) as deployed — each independently auditable by defenders.
- **Out-of-model artefacts:** claims requiring absent roles (core impersonation, protected-traffic decryption in mutual regimes, SUPI recovery from SUCI without key compromise) are *model violations* indicating mis-lanelling or fabrication, handled as such in Module 08 grading.
- **Defender model:** specification closure (SUCI/mutual AKA) + configuration assurance (admission, restraint, provisioning) + corroborated detection (Module 10) + forensic custody discipline for seized R3 holdings (Module 11).

## 11. Documented Vulnerabilities and Research

- **GSM compositions:** laboratory/field demonstrations of (i)/(ii) and legacy (iii) align with R1+R2 reach under one-way authentication. Grade: standardised + experimentally demonstrated.
- **LTE laboratory record:** (ii) under initial-attach conditions with (iv) architecturally blocked — matches §4.2 walk exactly. Grade: experimentally demonstrated (lab).
- **5G SA analyses:** SUCI blocks (ii) as specified; residuals are provisioning/path/linkage (ID-3, S-2, ID-2). No consensus unanchored-(ii) demonstration against correct SA.
- **Relay-variant literature:** conceptually documented classes in research/incident reporting; capability deltas remain within (i)/(ii)-supporting ceilings for presentation purposes. Graded per-source in Module 08; no mechanics taught.
- **Negative architecture evidence:** absence of core records (no S1/NG associations, no vector issuance) in investigated false-cell events corroborates the absent-roles model and is a standard forensic correlation (Module 11).

## 12. Offensive Security Research Perspective

Analytical use of the architecture taught here:

1. **Role attribution:** for any reported artefact, name the role (R1/R2/R3) that could produce it. Artefacts requiring absent roles falsify the false-cell attribution.
2. **Ceiling checks:** test every capability claim against the variant ceiling (standalone vs. relay) and regime wall (AKA/SUCI). Over-ceiling claims are re-lanelled, not debated.
3. **Condition extraction:** from reports, extract the regime conditions (bootstrap state, path, configuration) that made (ii) reachable — the defender's audit list.
4. **Laboratory-scope honesty:** SDR-testbed demonstrations evidence protocol behaviour (R1/R2 reach); field extrapolation requires path-set and configuration evidence (Modules 12/15).

No construction, configuration, or operation guidance is provided at any point in this course.

## 13. Defensive Security Analysis

- **Deny (ii) by presentation closure (primary):** SA+SUCI verification (provisioning artefacts), admission/path closure for legacy columns, serving request restraint — each removes R2's yield irrespective of R1 success.
- **Shrink R1's conversion value:** broadcast/steering configuration hygiene; planning-data integrity enabling corroborated anomaly detection (Module 10); minimal downgrade steering.
- **Hold the AKA wall:** configuration audits ensuring mutual-AKA enforcement and downgrade protection are not weakened by interworking options (Module 04/05 analysis).
- **Govern R3-equivalent operator holdings:** the defender-side analogue — ensure operator logs/mappings are minimised so elicited-data equivalents cannot be recreated from custody stores (ID-5).
- **Forensic readiness:** pre-agreed correlation playbooks (radio observation ↔ core-record absence/presence) so incident attribution tests the absent-roles prediction (Module 11).

## 14. Detection and Mitigation

- **Detection hooks by role:** R1 → broadcast-plan inconsistency, duplicate-identity geography, steering anomalies (corroboration required); R2 → identity-request/registration anomaly analytics at serving cores, downgrade-cluster telemetry; R3 → no network telemetry (seizure/legal lane only).
- **Mitigation order:** presentation closure → path discipline → AKA-wall configuration assurance → corroborated detection. Architecture teaches why this order is forced: R1 detection/hygiene cannot compensate for open (ii) conditions, while closed (ii) renders R1 successes privacy-inert for permanent identity.
- **Confidence rule:** detection statements name role, regime, indicators+confounders, and confidence (Module 10). Single-role artefacts rarely exceed low/moderate confidence alone.

## 15. Research Exercise

Using Lessons 01–02 and Module 01–02 materials:

1. For each regime row (GSM/UMTS/LTE/SA/NSA): list R1 claim set categories, R2 reachable depth, stopping wall, absent roles missed/not missed — one table, specification citations per row family.
2. Attribute five synthetic artefacts to roles or absent roles (explain each): broadcast anomaly log; IMSI in a seized recorder; claim of decrypted LTE signalling from a standalone device; absence of S1 associations during an event window; SUPI recovered from SA presentations without key custody.
3. Draft ceiling-check review questions for a vendor capability claim (architectural level only): anchoring? home material? regime/path scope? achievement list? evidence class?
4. Explain why relay variants do not change (ii) conditions, referencing regime-determined presentation rather than device topology.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Ceiling check kills an overclaim (fictional review)

A report asserts a seized standalone device "impersonated the LTE core and decrypted signalling". Ceiling check: no anchored role, no vectors → (iv) impossible; protected-traffic decryption claim lacks mechanism. Re-filed as: possible (i)/(ii) subject under investigation (R1/R2 artefacts), decryption/impersonation claims unsubstantiated. **Lesson:** absent roles audit claims better than rhetoric does.

### Scenario B — Same roles, different walls (conceptual)

The identical role model faces three regimes in fiction: GSM (walk continues past one-way auth), LTE (walk stops at EPS-AKA after conditional (ii)), SA (walk stops at SUCI presentation). **Lesson:** architecture constant, regime variable — grade the regime.

### Scenario C — Forensic absence as evidence (fictional)

During an anomalous-cell window (fictional), core logs show no S1 association, no vector issuance, no paging for the claimed cell identity. The absence pattern *corroborates* unanchored-role attribution (and bounds impact: no genuine sessions). **Lesson:** negative interface evidence is evidence (Module 11).

### Scenario D — Relay confusion (fictional)

Commentary assumes a relay variant "must" expose SUPI because traffic transits. Correction: presentation conditions are regime/Ue-determined; relay topology does not create home key material or SUCI resolution. Filed as AS-4 analytical surface. **Lesson:** topology ≠ capability ceiling.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Anchored role | Core attachment providing contexts/vectors (absent in false cells) |
| Ceiling check | Testing a claim against variant+regime architectural limits (§12) |
| Negative list | Interfaces/roles whose absence defines the false cell (§4.1) |
| R1 / R2 / R3 | Radio presentation / initial-access handling / local recording roles |
| Relay variant | Concept class fronting relay path without credentials (ceiling §3.3) |
| Standalone variant | R1+R2+R3 only (course baseline) |
| Stopping wall | AKA boundary or SUCI presentation halting R2 reach by regime |

## 18. Technical Interview Questions

1. Decompose the false-cell system into R1/R2/R3 + absent roles. Which single absence blocks (iv) in LTE?
2. Why is the AKA boundary architectural rather than a matter of attacker effort?
3. Walk R1→wall for GSM, LTE, and 5G SA. Where does each stop, and what specification fact puts the wall there?
4. Standalone vs. relay: what changes, what provably does not (per regime presentation conditions)?
5. A claim credits a standalone device with decrypting integrity-protected LTE NAS. Refute via roles/ceiling in three sentences.
6. How does *absence* of core records function as forensic evidence, and what are its limits?
7. Map AS-1…AS-4 to defensive owners. Which surface is purely analytical?

## 19. Knowledge Assessment

**Short answers:**

1. Name the three present roles and two absent roles.
2. Which boundary do R1/R2 touch, and only that boundary?
3. In 5G SA, where does R2's walk stop?
4. What does R3 custody govern that radio engineering does not?

**Applied:**

5. Attribute Exercise 2's five artefacts to roles/absent roles with one-line justifications.
6. Draft ceiling-check questions for fictional VendorClaim-01 asserting "full core impersonation on SA" (architectural level; no procedures).

**Answer-key outline:** (1) R1 radio presentation, R2 initial-access handling, R3 local recording; absent: anchored core role, home role. (2) TB-1. (3) At SUCI presentation (no permanent disclosure; AKA boundary behind it). (4) Harm window of elicited data (retention/joinability; seizure lane). (5) Broadcast log→R1; recorder IMSI→R2 yield in R3; LTE decryption→absent-role claim (unsubstantiated); no S1 records→absent anchored role corroboration; SUPI-from-SUCI w/o key→absent home role (unsubstantiated). (6) Anchoring evidence? Home-material provenance? Regime/path scope? Achievement decomposition? Evidence class/lab-vs-field scope?

## 20. Summary

Conceptually, an IMSI catcher is three roles wrapped around two absences: radio presentation claims and pre-AKA handling achieve camping universally and permanent-identity elicitation only where regime conditions permit, while missing anchored-core and home roles cap the system below AKA completion in every mutual generation — and below permanent disclosure in 5G SA by SUCI design. Relay variants change topology, not ceilings. Defences map onto the architecture directly: close presentation conditions, hold the AKA wall, minimise custody equivalents, and corroborate detection by role. Lesson 04 now walks the rogue-base-station interaction itself at architectural level — camping, presentation, boundary, and downgrade composition as specification analysis.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.304, *UE procedures in idle mode* (LTE camping/selection premise) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
2. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
3. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
4. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
5. 3GPP TS 33.401, *SAE Security architecture* — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
6. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — https://www.3gpp.org/ftp/Specs/html-info/33501.htm

**Research context**

7. Laboratory false-cell studies (GSM/LTE), relay-variant reporting, and 5G downgrade analyses are reviewed with full, verified citations in Modules 05, 08, and 15. No construction or capability beyond the graded record is asserted here.

---
