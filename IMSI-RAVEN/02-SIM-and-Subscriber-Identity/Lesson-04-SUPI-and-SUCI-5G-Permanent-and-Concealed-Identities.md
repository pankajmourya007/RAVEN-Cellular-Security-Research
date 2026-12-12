# Lesson 04: SUPI and SUCI — 5G Permanent and Concealed Identities

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define Subscription Permanent Identifier (SUPI) and Subscription Concealed Identifier (SUCI), including SUPI type variants at research level (IMSI-form SUPI as the dominant case).
2. Explain SUCI's purpose and placement: concealment of the permanent identity at initial registration, with de-concealment exclusively in the home network (UDM).
3. Describe the provisioning dependency (home-network public key on the USIM) and scheme/null-scheme considerations at policy level, without operational parameters.
4. Distinguish what SUCI solves (cleartext permanent-identity presentation/harvesting in SA) from what it does not solve (temporary-identity linkability, fallback regimes, metadata exposure, visited-insider observation).
5. Grade claims about 5G identity exposure by anchoring (SA vs. NSA), provisioning correctness, interworking/fallback path set, and temporary-identity discipline.
6. State the home-control properties that make 5G identity architecture categorically stronger than LTE's, and the audit artefacts that verify them in deployment.

## 2. Introduction

Module 01 identified the decisive architectural reform (Vector 4): 5G SA stopped presenting the permanent identity in recoverable form. This lesson examines that reform's identity objects — SUPI and SUCI — specified primarily in 3GPP TS 23.003 (identification), TS 24.501 (NAS procedures), TS 23.502 (5GS procedures), and TS 33.501 (security architecture).

SUCI is frequently summarised as "5G encrypts the IMSI". That summary is directionally right and professionally inadequate. SUCI is a *placement* decision (de-concealment only at home), a *provisioning* dependency (correct home public key), and a *path-scoped* protection (SA registrations only). Each qualifier carries audit consequences this lesson makes explicit.

## 3. Technical Background

### 3.1 SUPI: the 5G permanent identifier

The SUPI is the 5G permanent subscription identifier, stored in the USIM and in the home UDM/UDR record. Its dominant form is the IMSI (MCC+MNC+MSIN, Lesson 02); TS 23.003 defines SUPI types more generally (including network-specific forms), but IMSI-form SUPI is the mainstream roaming-capable case and the form relevant to IMSI-catcher lineage.

SUPI properties inherited from IMSI: home-record lookup key, module custody, lifetime persistence across devices/accesses. Properties changed by 5G: presentation form (SUCI), resolution placement (home-only), and authentication confirmation control (AUSF/UDM, Module 04).

### 3.2 SUCI: concealed presentation

The SUCI is the Subscription Concealed Identifier: a privacy-transformed presentation of the SUPI used in initial registration procedures instead of the SUPI itself. Architectural facts (no parameters given):

- **Direction of transformation:** UE-side computation using home-network public-key material provisioned on the USIM, plus scheme/type identifiers that let the home network select the corresponding private operation. The exact cryptographic construction is specified in TS 33.501-family security architecture; this course teaches its trust placement, not its instantiation recipe.
- **Resolution placement:** only the home UDM (holding the private key) can recover the SUPI from a SUCI. Visited AMFs, RAN nodes, and any radio observer receive an opaque-to-them value.
- **Freshness/linkability nuance:** concealment defeats *permanent-identity disclosure* to observers. Whether repeated SUCI presentations are unlinkable depends on scheme behaviour and implementation (randomisation properties are specification/implementation matters studied in 5G privacy research). Analysts must therefore separate two claims: "SUPI not disclosed" (strong, architectural) from "presentations unlinkable" (conditional, implementation-graded).
- **Null-scheme consideration:** specifications contemplate identifier-type/scheme signalling including cases where concealment may be absent by configuration (for example emergency or specific identifier types). Whether null concealment is acceptable in a given deployment is a *policy* determination with direct privacy consequences — a first-order audit item, graded implementation-dependent.

### 3.3 Registration flow placement (conceptual)

In 5G SA initial registration, the UE presents SUCI (where no accepted 5G-GUTI context applies); the gNodeB relays NAS transparently; the visited AMF forwards authentication interaction toward home AUSF/UDM; the UDM de-conceals SUPI, verifies context, and home-confirmed AKA proceeds; the AMF allocates 5G-GUTI for subsequent procedures. Temporary-identity lifecycle discipline (Lesson 03) then governs routine privacy. In NSA, no SUCI step exists: EPS procedures govern (Module 01).

## 4. Architecture and Internal Working

### 4.1 Custody and provisioning chain

1. Home operator generates/controls the concealment key pair; public component is personalised onto USIMs (with scheme configuration) under provisioning QA (Module 02 Lesson 01).
2. UE/USIM computes SUCI presentations for SA registrations requiring permanent-identity involvement.
3. Home UDM de-conceals, looks up the subscription, and anchors AKA confirmation.
4. Visited/serving functions handle SUCI opaquely; they never hold SUPI or private key material.

Failure analysis follows the chain: wrong public key provisioned → presentations irresolvable or misdirected (availability + privacy-policy failure); null scheme configured where concealment expected → cleartext-class presentation (privacy failure); correct chain → architectural property holds.

### 4.2 Scheme/type signalling at research level

SUCI presentations carry type/scheme identification so the home network can process them. Analysts auditing deployments ask three policy questions:

- Which SUPI types are in use (IMSI-form vs. others, with different concealment applicability)?
- Which concealment schemes are provisioned/accepted, and is null concealment ever signalled/accepted outside explicitly justified cases?
- Does the home UDM enforce expected-scheme policy, rejecting downgraded presentations?

Answers are configuration evidence. Specification existence of a scheme does not grade a deployment.

### 4.3 Interworking and fallback interactions

- **NSA:** SUCI absent (EPS anchoring). Any SUCI claim for NSA traffic is a classification error.
- **EPS↔5GC mobility (N26-class):** SUPI↔IMSI and temporary mappings translate at interworking functions; SUCI protection applies to SA registration episodes, not retroactively to EPS episodes (Module 01 episodic-protection rule).
- **RAT fallback to GSM/UMTS:** legacy presentation conditions apply during those episodes. SUCI deployment without admission-path closure yields partial-population protection — reported per path, never averaged.
- **Roaming:** SUCI is home-directed by design; visited networks are structurally excluded from SUPI (Lesson 07). Roaming strengthens, rather than weakens, the SUCI value proposition — provided SEPP/SBI governance holds at TB-5.

### 4.4 What SUCI does not do

- Does not conceal *presence, timing, location-area-level activity, cell-level observations, or metadata* inherent to radio service (Module 09).
- Does not make 5G-GUTI unlinkable by itself (Lesson 03 lifecycle still applies).
- Does not negotiate or enforce ciphering/integrity (NAS/RRC security activation, Module 04, remains separate).
- Does not authenticate the serving cell/broadcast (selection layer, Module 01 Lesson 06, unchanged).
- Does not protect EPS/GSM-path registrations (path-set discipline).

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph HOME["Home PLMN (fictional Operator Fictional-01)"]
        direction TB
        PK["Concealment key pair<br/>private core in UDM<br/>public provisioned to USIMs"]
        UDM["UDM<br/>de-conceals SUCI → SUPI<br/>sole resolution point"]
        AUSF["AUSF<br/>home-confirmed AKA"]
        PK --> UDM
        UDM --- AUSF
    end
    subgraph VIS["Visited / serving (fictional Operator Fictional-02)"]
        direction TB
        RAN["gNodeB<br/>relays NAS"]
        AMF["AMF<br/>sees SUCI (opaque)<br/>allocates 5G-GUTI"]
        RAN --> AMF
    end
    UE["UE + USIM<br/>holds SUPI + home public key<br/>presents SUCI"]
    UE -->|"SUCI on TB-1<br/>(SUPI never presented)"| RAN
    AMF <-->|"TB-5 SBI/SEPP path"| AUSF
    AMF -.->|"after AKA: 5G-GUTI"| UE
```

*Figure 1 — SUCI trust placement. Concealment is computed at the edge; resolution authority is concentrated exclusively at home. The visited network is architecturally excluded from the permanent identity.*

```mermaid
sequenceDiagram
    participant UE as UE (USIM)
    participant RAN as gNodeB (visited)
    participant AMF as AMF (visited)
    participant HOME as AUSF/UDM (home)
    UE->>RAN: Initial registration with SUCI [no valid 5G-GUTI]
    RAN->>AMF: Relay NAS (N2)
    AMF->>HOME: Authentication interaction (SUCI forwarded opaquely)
    HOME->>HOME: De-conceal SUCI → SUPI (home private key)
    HOME-->>AMF: Home-confirmed authentication outcome
    AMF->>UE: AKA + security activation (via RAN)
    AMF->>UE: Allocate 5G-GUTI
    Note over UE,HOME: SUPI known only to UE/module and home UDM;<br/>never traverses TB-1/TB-3 in recoverable form
```

*Figure 2 — Conceptual SA registration with SUCI (simplified; messages in Module 06). Contrast Lesson 03 Figure 2: the bootstrap branch now presents a concealed form.*

## 6. Cellular Technologies Involved

- **5G SA registration:** SUCI presentation → home resolution → 5G AKA/EAP-AKA′ → security activation → 5G-GUTI (TS 24.501 procedures; TS 23.502 stage-2; TS 33.501 security architecture).
- **Numbering:** SUPI types and IMSI-form dominance (TS 23.003); PEI-class equipment identity kept separate from SUPI/SUCI (Lesson 02).
- **Roaming:** inter-PLMN SBI with SEPP mediation in later releases carries the authentication interaction without exposing SUPI to visited functions (Module 14).
- **Interworking:** EPS↔5GC identity translation; NSA absence of SUCI; legacy-RAT fallback regimes (Module 01 Lesson 07).
- **Provisioning ecosystem:** USIM personalisation of home public key; eSIM profile governance where applicable (Module 02 Lesson 01).

## 7. Protocols and Interfaces

| Interface / procedure | SUPI/SUCI relevance | Boundary |
| --- | --- | --- |
| N1 NAS registration (TS 24.501) | SUCI presented; 5G-GUTI thereafter | TB-1 |
| N2 NGAP relay (TS 38.413) | SUCI carried opaquely to AMF | TB-3 |
| Nudm / Nausf SBI (TS 23.501 architecture) | Home resolution + AKA confirmation | TB-4/TB-5 (SEPP-mediated inter-PLMN) |
| UDM subscription data (Nudr) | SUPI record lookup post-resolution | TB-4 home |
| EPS NAS (TS 24.301) in NSA/fallback | No SUCI; IMSI/GUTI regime | TB-1 legacy conditions |

No cryptographic construction steps, key formats, or encoding procedures are reproduced. Module 06 analyses protocol security properties; Module 14 audits deployment realisation.

## 8. Authentication and Security Mechanisms

- **Separation of presentation protection from proof:** SUCI protects *what is shown* before AKA; 5G AKA proves possession and (home-confirmed) network-side validity after presentation. Neither substitutes for the other — the Module 01 independence lesson, now with both mechanisms present.
- **Home confirmation:** AUSF/UDM confirmation of AKA outcomes prevents visited-side unilateral assertion — relevant even though SUCI already hides SUPI from visited functions.
- **Provisioning-bound assurance:** SUCI's architectural strength is conditional on correct home public-key personalisation and scheme policy. This is the cleanest example in the course of a standardised capability whose *field grade is implementation-dependent until audited*.
- **Residual linkability:** concealment prevents permanent disclosure; presentation-to-presentation unlinkability and 5G-GUTI lifecycle hygiene remain separate, graded properties (Lesson 03; Module 09).

## 9. Attack Surface Analysis

1. **Provisioning surface (primary modern risk).** Wrong/missing home public key, overly permissive scheme acceptance, or unjustified null-concealment signalling. Implementation-dependent; audited via personalisation records + resolution-success telemetry (privacy-preserving).
2. **Path-set surface.** NSA anchoring, EPS interworking episodes, and legacy-RAT fallback reintroduce cleartext-class presentation regimes around an otherwise correct SUCI deployment (Module 01 S-2). Owner: admission/interworking policy.
3. **Computation-implementation surface.** UE/USIM SUCI computation defects (randomisation, scheme handling) — vendor/device-class dependent. No product asserted; conformance evidence required per claim.
4. **Linkability surface.** SUCI repetition patterns (where observable), 5G-GUTI lifecycle failures, paging behaviours (Lesson 03 F-1…F-6 inherited).
5. **Home-concentration surface.** UDM resolution capability concentrates sensitivity (TB-4 insider/platform lane). SUCI moves trust to home; home governance must deserve it (access control, audit, key custody).
6. **Analyst-misclassification surface.** SA/NSA confusion, capability-vs-deployment conflation, and "encrypted therefore unlinkable" overreach. Controlled by Lesson 05 comparison discipline and Module 01 path-set reporting.

## 10. Threat Model

- **Assets:** SUPI confidentiality outside home; presentation unlinkability (conditional); provisioning integrity (home public key, scheme policy); home-resolution custody.
- **Adversary A (passive):** against correctly provisioned SA paths, learns SUCI-class presentations without SUPI recovery, plus radio metadata. Residual gains are linkability/metadata (Module 09), degraded by 5G-GUTI hygiene — not permanent disclosure.
- **Adversary B (false cell):** camping success (achievement i) no longer yields permanent-identity elicitation (ii) on SA paths as specified. B's residual objectives shift to fallback-path composition (Module 05), denial/observation, and implementation-defect exploitation where evidence exists.
- **Adversary D/E (home/platform):** resolution custody at UDM concentrates value; compromise yields SUPI-class disclosure at scale (TB-4 lane).
- **Class c (visited insider):** structurally denied SUPI by design; retains serving metadata and 5G-GUTI-scope linkage. Governance/minimisation remain relevant.
- **Assumptions under test:** SA anchoring actually in force for claimed population; provisioning correct (key identity + scheme/null policy); interworking/fallback path set closed or explicitly scoped; 5G-GUTI lifecycle disciplined; home UDM custody governed.

## 11. Documented Vulnerabilities and Research

- **Specification basis:** SUCI concealment and home-only resolution are standardised (TS 24.501 procedures; TS 33.501 security architecture; TS 23.003 identification). Grade: standardised capability.
- **Implementation-consideration research:** academic and industry analyses of SUCI deployment identify provisioning pitfalls (home-key management), scheme/null-scheme handling, interworking downgrade paths, and residual linkability questions as the live research frontier — not cleartext SUPI elicitation from correctly provisioned SA. Grade: implementation-dependent residuals (full review: Module 14, Module 15 Lesson 04).
- **Fallback-composition research:** downgrade-path studies show SA protections can be routed around where RAT/interworking configuration permits legacy regimes. Grade: standardised mechanisms; exposure per path-set audit.
- **Negative-consensus reporting:** no published consensus demonstrates trivial SUPI recovery from properly provisioned SA presentations by radio observers/false cells. This course reports the absence precisely: it bounds specification claims and redirects audit to provisioning/paths, without asserting universal field immunity.
- **Analyst-error record:** NSA-as-SA and capability-as-deployment misstatements recur in secondary sources. Grade: documented analytical error class (Module 01 Lesson 08).

## 12. Offensive Security Research Perspective

Analytical stance only. Research-grade questions:

1. For a claimed deployment: is anchoring truly SA for the population? What artefacts prove it (interface map, registration records in synthetic/authorised form, provisioning audit)?
2. Which home public key(s) are provisioned, under what QA, and is scheme/null policy enforced at UDM?
3. What is the full path set (interworking directions, admitted fallback RATs, voice-continuity mechanism) around the SA core claim?
4. What is the 5G-GUTI lifecycle posture (Lesson 03 controls) for the same population?

No elicitation, de-concealment, or provisioning-tampering procedure is described. Validation belongs to authorised assessment frameworks (Module 12) with test subscriptions in isolated environments.

## 13. Defensive Security Analysis

- **Provisioning assurance:** home public-key generation/custody, personalisation dual-control, per-batch verification that provisioned key *identity* matches home intent; UDM scheme-policy enforcement including null-concealment justification workflow.
- **Path-set closure:** SA migration completion for claimed populations; admission policy minimising legacy-RAT episodes; interworking direction/models documented and audited (N26-class custody).
- **Temporary lifecycle:** 5G-GUTI reallocation/unpredictability/paging hygiene inherited from Lesson 03 controls, audited identically.
- **Home custody:** UDM access governance, resolution-event auditing (privacy-preserving), key-ceremony/custody procedures proportionate to concentration risk.
- **Conformance procurement:** USIM/ME acceptance evidence for SUCI computation behaviour (test vectors under NDA/lab conditions handled by vendors/operators, summarised as pass/fail artefacts for auditors). This course specifies the audit questions, not test procedures.

## 14. Detection and Mitigation

- **Telemetry (operator-side, privacy-preserving):** SUCI resolution failure rates by batch/region (provisioning-error signal), scheme/null-presentation rates (policy signal), SA↔EPS transition volumes (path-set signal), 5G-GUTI lifetime distributions (Lesson 03 signals).
- **Radio-side posture:** with SA presentation closed, TB-1 detection refocuses on downgrade anomalies and broadcast/plan inconsistencies (Module 10) rather than permanent-identity elicitation alarms.
- **Mitigation priority:** (1) provisioning correctness → (2) path-set closure → (3) 5G-GUTI lifecycle → (4) home custody governance → (5) corroborated detection for residual active anomalies.
- **Reporting rule:** every SUCI claim states anchoring + provisioning evidence + path set + temporary-lifecycle posture. Missing any element → ungraded.

## 15. Research Exercise

Using only published specifications and Section 22 references:

1. From TS 23.003/TS 24.501 structure, list SUPI type considerations and SUCI presentation placement (which procedure, which direction) without reproducing cryptographic detail.
2. Build the audit artefact table: Claim element (anchoring / provisioning / scheme policy / path set / 5G-GUTI lifecycle) | Artefact requested | Failure signal in telemetry.
3. Grade three claims: (a) "SUCI deployed, estate is IMSI-catcher-proof"; (b) "NSA district enjoys SUCI privacy"; (c) "SUCI prevents all tracking." Restate each in path-scoped, gradeable form.
4. Explain why home-only resolution is simultaneously SUCI's strength and a concentration risk, naming the TB lane in each half of the sentence.

## 16. Example Scenarios

Fictional home **Operator Fictional-01**, fictional visited **Operator Fictional-02**, fictional subscriber **S-1001** (synthetic SUPI `000000000000000`, illustrative only), fictional device **D-2001**.

### Scenario A — Correct SA roaming (fictional, compliant)

S-1001 registers on Operator Fictional-02's SA network. D-2001 presents SUCI; the visited AMF forwards the authentication interaction home; Operator Fictional-01's UDM alone de-conceals and confirms AKA; AMF allocates 5G-GUTI. Radio observers obtain no SUPI. **Graded claim:** "For this SA population, permanent presentation is concealed as specified; provisioning verified by audit artefacts (fictional)."

### Scenario B — Provisioning failure (fictional, implementation-dependent)

A fictional USIM batch carries the wrong home public key. SUCI computation is internally consistent but home resolution fails at elevated rates; operations initially misreads this as radio faults. Telemetry by batch isolates provisioning. **Lesson:** resolution-failure analytics are privacy-security telemetry; key-identity QA is the control.

### Scenario C — Path-set incompleteness (fictional review)

"SUCI deployed estate-wide" is claimed, but review finds an NSA district and a GSM-admitted legacy fleet. Corrected report scopes SUCI protection to the SA handset population and grades NSA/EPS and GSM paths separately with separate owners. **Lesson:** Module 01 weakest-column rule applied to SUCI.

### Scenario D — Concealed but linkable carelessly (fictional)

SA presentation is correct, yet 5G-GUTI values persist for long periods and paging discipline is poor (fictional audit). Passive linkage remains feasible at temporary-identity level despite zero SUPI disclosure. **Lesson:** SUCI closes disclosure; lifecycle hygiene governs linkage. Both sentences in every report.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| 5G-GUTI | AMF-allocated 5G temporary identity (post-registration routine identity) |
| AUSF / UDM | Home authentication server function / unified data management (resolution custody) |
| De-concealment | Home-UDM recovery of SUPI from SUCI using the home private key |
| GUAMI | 5G AMF global identifier component of 5G-GUTI-class identities |
| IMSI-form SUPI | Dominant SUPI type (MCC+MNC+MSIN) |
| Null scheme | Presentation without concealment where specified/permitted by policy (audit item) |
| PEI | Permanent Equipment Identifier (equipment plane; not SUPI/SUCI) |
| Scheme policy | Provisioned/accepted concealment scheme set and its enforcement |
| SUCI | Subscription Concealed Identifier (concealed SUPI presentation) |
| SUPI | Subscription Permanent Identifier (5G permanent identity) |

## 18. Technical Interview Questions

1. Define SUPI and SUCI and place each in custody, presentation, and resolution terms.
2. Why is home-only de-concealment an architectural (not merely cryptographic) control? What concentration risk does it create, in which lane?
3. List five audit facts required before grading "SUCI protects this population".
4. Distinguish "SUPI not disclosed" from "presentations unlinkable". Which is architectural, which conditional?
5. How do NSA anchoring, EPS interworking, and GSM fallback each interact with SUCI claims?
6. What is the null-scheme policy question, and who owns its justification?
7. After SUCI, what routine-privacy mechanism takes over, and which Lesson 03 failures still apply?

## 19. Knowledge Assessment

**Short answers:**

1. Which function de-conceals SUCI, and where does it sit (home/visited)?
2. What provisioned USIM item enables SUCI computation?
3. Which TS family specifies 5GS NAS registration identity presentation?
4. In NSA, does SUCI presentation occur? Why?

**Applied:**

5. Grade and restate: (a) "5G devices never expose permanent identity"; (b) fictional NSA district claim of SUCI privacy; (c) fictional batch with null-scheme presentations in SA registrations.
6. Draft the four-element reporting header (anchoring, provisioning, path set, temporary lifecycle) for fictional Operator Fictional-01's SA claim.

**Answer-key outline:** (1) UDM; home only. (2) Home-network public key (+ scheme data). (3) TS 24.501 (with TS 33.501 security architecture; TS 23.003 identification). (4) No — EPS-anchored registration uses EPS identity regime. (5) (a) Overbroad: SA-path + provisioning + scheme conditions required. (b) Category error: NSA = EPS column. (c) Policy failure signal: cleartext-class presentation; justification/audit required, graded implementation-dependent. (6) Header enumerates SA scope/population, key/scheme QA artefacts, admitted fallback/interworking set, 5G-GUTI discipline evidence — verdict last, per population.

## 20. Summary

SUPI is the permanent 5G subscription identifier (dominantly IMSI-form); SUCI is its concealed presentation form, computed UE-side from provisioned home public-key material and resolved exclusively by the home UDM. The reform is architectural — placement of resolution authority at home, exclusion of visited networks and radio observers from the permanent identity — and it closes cleartext permanent-identity presentation for SA registrations as specified. Its field grade remains conditional on provisioning correctness, scheme/null policy, SA anchoring, fallback/interworking path closure, and 5G-GUTI lifecycle discipline inherited from temporary-identity practice. Lesson 05 now consolidates IMSI, IMEI, TMSI, GUTI, SUPI, and SUCI into a single comparison discipline for professional reporting.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.003, *Numbering, addressing and identification* (SUPI types, 5G-GUTI compositions) — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
2. 3GPP TS 24.501, *NAS protocol for 5G System (5GS); Stage 3* (SUCI/5G-GUTI registration procedures) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (SUPI/SUCI security architecture) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 23.502, *Procedures for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23502.htm
5. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* (UDM/AUSF/SEPP placement) — https://www.3gpp.org/ftp/Specs/html-info/23501.htm

**Research context**

6. SUCI implementation/provisioning research, 5G AKA privacy analyses, and downgrade-composition studies are reviewed with full, verified citations in Module 14 and Module 15 (Lesson 04). No prevalence claim about any commercial network is made in this lesson.

---
