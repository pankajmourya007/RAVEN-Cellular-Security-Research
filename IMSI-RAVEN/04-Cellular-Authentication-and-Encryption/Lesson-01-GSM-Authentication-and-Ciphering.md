# Lesson 01: GSM Authentication and Ciphering

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe GSM one-way authentication conceptually: challenge–response proof of SIM key possession, triplet generation at the home AuC, and the absence of any network-to-UE verification.
2. Explain GSM ciphering (A5 family) and GPRS-era GEA lineage at property level: negotiated/optional activation, confidentiality-only protection, absence of integrity.
3. State the security properties GSM provides and fails to provide (entity authentication directionality, confidentiality strength classes, integrity, replay/freshness limits) per mechanism.
4. Summarise documented cryptanalysis classes (design weaknesses in early A5/GEA generations, prohibition decisions in later releases) at research level without constructions.
5. Map GSM mechanisms to false-cell achievements (Module 03): why the P4 wall is absent, why (iii) compositions existed, and which configuration levers modulate them.
6. Distinguish specification weaknesses (one-way authentication, no integrity) from algorithm-strength findings (weak generations prohibited over time) in grading.

## 2. Introduction

GSM security was designed when cellular networks were assumed closed, radios expensive, and device compromise out of scope. Its two mechanisms — one-way authentication and optional stream ciphering — faithfully implement that era's model. Understanding exactly what they do and do not prove is prerequisite to everything this course claims about legacy exposure: the GSM column is the only regime in which the P4 wall (Module 03) is absent *by specification*, and the only one whose session continuation required no credentials at all.

This lesson treats GSM mechanisms as security properties with documented strength classes. Cryptographic constructions (challenge/response functions, cipher internals) are referenced by name and role only; the course analyses guarantees, not implementations.

## 3. Technical Background

### 3.1 Actors and secrets (conceptual)

- **Subscriber long-term key Ki:** shared secret personalised into the SIM and held at the home Authentication Centre (AuC, within/partnered to the HLR). Never transmitted; never leaves the module (Module 02 Lesson 01 custody model).
- **RAND (challenge):** fresh random value generated network-side per authentication run.
- **SRES (Signed RESponse):** SIM-computed response proving Ki possession for the given RAND, verified by the network against its precomputed expected value.
- **Kc (cipher key):** session key material derived alongside SRES, used to seed air-interface ciphering when activated.

Output bundle per challenge is conventionally called a **triplet** (RAND, SRES-expected, Kc). Triplets are pre-generated at home in batches and delivered to serving nodes (VLR/SGSN) over core signalling — a custody pattern (batch precomputation) whose properties matter in §9.

### 3.2 One-way authentication: what is proved

Flow (conceptual): serving network presents RAND → SIM computes SRES from (Ki, RAND) → UE returns SRES → network compares. Success proves: *the responding module holds Ki*. Failure proves nothing about the network to the UE (there is no reciprocal proof — the network presents no verifiable function of Ki). Directionality is the mechanism's defining property and its defining weakness (trust T-3, Module 03 Lesson 07).

Freshness rests entirely on RAND uniqueness per run; there is no sequence/state binding authentication to a specific serving node, cell, or session context beyond the run itself. Replay resistance therefore depends on home/serving challenge generation discipline — an implementation/operations property.

### 3.3 Ciphering: A5 family and GEA lineage (property level)

- **Circuit-switched voice/data (Um):** A5-family stream ciphering keyed by Kc (+ frame-dependent inputs) scrambles the traffic channel when ciphering mode is activated. Generation classes in historical deployment: early generations later prohibited/restricted by standards decisions (GEA1/GEA2-class prohibitions recorded in TS 43.020 release history), mid generations strengthened (A5/3-class), later 128-bit evolution (A5/4-class work items). This lesson grades *classes*: prohibited-weak, legacy-practical, modernised — without constructions, key lengths beyond class identity, or cryptanalytic detail.
- **Packet data (GPRS/EDGE, Gb/Um packet domains):** GEA-family ciphering with analogous property profile (confidentiality-only, algorithm-class-dependent strength).
- **Activation optionality:** ciphering mode is a network configuration/negotiation outcome, including the historically significant possibility of *no ciphering* (A5/0-class operation in some deployments). UE-side refusal policy is device-class dependent (T-7).
- **No integrity:** GSM provides no cryptographic integrity protection for signalling or traffic. Manipulation detection rests on channel coding/error detection (not security mechanisms) and behavioural anomaly detection. This absence — not cipher weakness alone — enables documented manipulation classes in the literature.

### 3.4 Security-mode composition (conceptual)

Normal GSM security establishment composes: identity procedures (Module 02) → authentication run (triplet use) → ciphering-mode setting (algorithm class or none) → protected (confidentiality-only) operation. Each arrow is a configuration/policy surface in real deployments: triplet batch handling at serving nodes, algorithm allow-lists, no-cipher acceptance. Module 04 Lesson 05/06 systematise vector/failure handling and cross-generation comparison.

## 4. Architecture and Internal Working

### 4.1 Authentication run (conceptual sequence)

1. Serving node (VLR/SGSN, with AuC-generated material) issues RAND to the UE via the camped cell.
2. SIM computes SRES(+Kc derivation) in-module; ME returns SRES.
3. Serving node verifies equality with expected SRES. Match ⇒ subscription-present proof (UE→network direction only).
4. On success, Kc (serving-side copy + SIM-derived copy) seeds ciphering if activated; TMSI-class temporary identity handling proceeds per Module 02 lifecycle (allocation delivery protection is ciphering-dependent in this regime — a composition caveat, §8).

No network-side computation verifiable by the SIM occurs at any step. False-cell consequence (Module 03): R2 can conduct steps 1–2-shaped exchanges with genuine UEs because the UE has nothing to verify; step 3's verdict is rendered by the false cell itself.

### 4.2 Ciphering activation (conceptual)

The network indicates ciphering mode (algorithm class or none per configuration/negotiation); UE and network initialise matching cipher state from Kc. Properties:

- **Confidentiality-only:** ciphertext without authentication tags; tampering is not cryptographically detectable.
- **Class-dependent strength:** prohibited generations (standards decisions over releases) vs. modernised generations vs. no-cipher operation span the practical security range — deployment allow-lists decide where an estate sits.
- **Scope:** Um traffic channel (voice/data bursts). Signalling before activation, broadcast channels, and RACH-class openings remain unprotected by design (discovery premise).

### 4.3 Triplet logistics (custody pattern)

Home AuC precomputes triplet batches; serving nodes store and consume them (including for roaming subscribers). Custody properties: batch theft/leakage at a serving node exposes verification data for unused challenges (privacy/impersonation-of-subscriber risk classes — Lesson 05 vector handling); batch reuse discipline affects replay resistance. Modern AKA designs (Lesson 02 onward) replace triplets with quintuplets carrying network-verifiable tokens and sequence state — the contrast is the point.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
    participant UE as UE + SIM
    participant SERV as Serving VLR/SGSN
    participant HOME as Home AuC/HLR
    HOME-->>SERV: Triplet batches (RAND, expected SRES, Kc) via core signalling
    SERV->>UE: RAND challenge (via camped cell, TB-1)
    UE->>UE: Compute SRES (+Kc) in-module from Ki
    UE-->>SERV: SRES response
    SERV->>SERV: Compare with expected SRES
    alt Match
        SERV->>UE: Ciphering mode setting (algorithm class or none)
        UE->>UE: Initialise cipher state from Kc (if activated)
        Note over UE,SERV: One-way proof only;<br/>UE verified nothing about network
    else Mismatch
        SERV-->>UE: Authentication failure handling (Lesson 05)
    end
```

*Figure 1 — GSM authentication/ciphering composition (conceptual; functions unnamed by design). The missing arrow — network proof verifiable by the SIM — is the regime's defining absence.*

```mermaid
flowchart LR
    subgraph PROV["Provided (at best)"]
        P1["UE→network<br/>possession proof"]
        P2["Optional confidentiality<br/>(class-dependent)"]
    end
    subgraph ABS["Absent by specification"]
        A1["Network→UE<br/>authentication"]
        A2["Integrity<br/>(signalling/traffic)"]
        A3["Session binding<br/>(node/cell/context)"]
        A4["Presentation protection<br/>(P3 identities)"]
    end
    GSM["GSM security<br/>composition"] --> PROV
    GSM --> ABS
```

*Figure 2 — Property balance sheet. Absences, composed, are the false-cell walk's open corridor (Module 03 Lesson 04 §4.1).*

## 6. Cellular Technologies Involved

- **2G GSM circuit domain:** triplet authentication + A5-family ciphering on Um; MSC/VLR serving; HLR/AuC home.
- **GPRS/EDGE packet domain:** GEA-family ciphering; SGSN serving with analogous triplet logistics (packet authentication variants per release; property profile unchanged: one-way, confidentiality-only).
- **Roaming:** visited VLR/SGSN consumes home-generated triplets via MAP — custody crosses TB-5 in batch form (Module 01 Lesson 07).
- **Later-release hardening (property level):** weak algorithm generations prohibited; stronger/longer-key classes introduced (A5/3, GEA3-class, A5/4-GEA4 work recorded in TS 43.020 lineage). Deployment allow-lists remain the operative variable.
- **GERAN evolution:** EDGE radio changes do not alter the authentication directionality or integrity absence analysed here.

## 7. Protocols and Interfaces

| Interface/procedure | Security content (research level) | Boundary |
| --- | --- | --- |
| Um authentication exchanges | RAND/SRES one-way proof | TB-1 |
| Um ciphering-mode setting | Algorithm class + Kc-seeded state | TB-1 |
| BSC/MSC, Gb/SGSN paths | Triplet consumption, failure handling | TB-3 |
| MAP AuC↔serving (incl. roaming) | Triplet batch delivery | TB-4/TB-5 |
| Broadcast channels | Unprotected by design (discovery premise) | TB-1 |

Message/command detail is out of scope (Module 06 protocol treatment at property level). Normative anchors: TS 43.020 (*Security related network functions*) for GSM security functions; TS 24.008 family for Layer-3 procedure placement.

## 8. Authentication and Security Mechanisms

Property matrix (specified behaviour):

| Property | GSM provision |
| --- | --- |
| Entity authentication UE→network | Yes (SRES proof of Ki possession) |
| Entity authentication network→UE | **No** (no verifiable network proof exists) |
| Confidentiality | Optional; class-dependent (prohibited-weak → modernised → none) |
| Integrity | **None** (no MAC/fragment authentication in regime) |
| Freshness/replay resistance | RAND-dependent; batch/reuse discipline is operational |
| Context binding | None specified (no node/cell/session binding in proof) |
| Identity presentation protection | None (Module 02 ladder state 1 at bootstrap) |
| Home confirmation | No (serving verifies against delivered expected values) |

Composition note: temporary-identity allocation delivery and signalling confidentiality inherit the ciphering row — where ciphering is absent/weak, allocation privacy and signalling privacy degrade together. UMTS integrity (next lesson) is designed precisely against this composition.

## 9. Attack Surface Analysis

GSM mechanism surfaces (research classes; no constructions or procedures):

1. **GS-1 Unauthenticated-network surface (T-3):** false cells indistinguishable to the UE by any specified check. Primary false-cell enabler (Module 03).
2. **GS-2 Cipher-class surface:** prohibited/legacy algorithm generations and no-cipher configurations reduce confidentiality to practical-break or nil classes. Documented by extensive cryptanalysis literature (classes graded in §11).
3. **GS-3 Integrity-absence surface:** undetectable manipulation classes for signalling/traffic in legacy compositions; behavioural detection only.
4. **GS-4 Triplet-custody surface:** serving-node batch storage and roaming delivery (TB-4/TB-5); leakage enables subscriber-impersonation preparation classes (Lesson 05 vector handling).
5. **GS-5 Freshness-discipline surface:** RAND reuse/predictability operational failures weakening replay resistance (implementation-dependent).

## 10. Threat Model

- **Assets:** subscription presence proof integrity; signalling/traffic confidentiality (class-dependent); identity presentation privacy (absent by regime design).
- **Adversary B (legacy compositions):** needs no credentials; (ii) via specified P3 conditions; (iii) sessions under weak/no ciphering with manipulation blindness (no integrity). Ceilings: none specified at P4 — historical baseline model M-GSM.
- **Adversary A:** passive harvest of cleartext presentations + weak-cipher traffic where configured; strengthened by GS-2/GS-5 configurations.
- **Adversaries D/E (custody lanes):** triplet-batch access (GS-4) enables prepared impersonation classes against subscribers (presenting expected SRES for known RANDs) — vector-custody threat formalised in Lesson 05.
- **Defender assumptions under test:** algorithm allow-lists exclude prohibited classes and (where policy demands) no-cipher; triplet custody minimal/audited; RAND generation sound; GSM admission itself scoped (path closure dominates — Module 01).

## 11. Documented Vulnerabilities and Research

- **Design cryptanalysis (peer-reviewed, extensive):** early A5 generations (A5/1-class) and GEA1/GEA2-class algorithms shown practically weak through academic cryptanalysis beginning in the late 1990s–2000s, with time/memory/data refinements published over subsequent years. Standards response recorded in TS 43.020 lineage: GEA1/GEA2 prohibited (Release 6/7-era decisions visible in specification history); A5/3-class and later evolutions standardised. Grade: experimentally demonstrated (research); this lesson asserts classes, not attack parameters.
- **Passive-decryption tooling announcements (2010s conference demonstrations)** brought GSM cipher weaknesses to wide research attention; handled in Module 15 as documented demonstrations with stated conditions.
- **No-integrity manipulation classes:** academic literature on GSM signalling/traffic manipulation following from GS-3 (undetectable-by-design tampering in legacy compositions).
- **Triplet-batch analyses:** relay/reuse and custody incidents studied in vector-security literature (Lesson 05).
- **Specification-vs-deployment grading:** one-way authentication and integrity absence are *standardised* findings (verify in TS 43.020/33.102-lineage texts); algorithm practicality is *class-and-era-dependent*; no-cipher prevalence is *deployment-dependent*. Reports must not merge the three grades.

## 12. Offensive Security Research Perspective

Analytical stance (no constructions, parameters, or procedures):

1. **Property-first reading:** extract directionality/integrity/context claims from TS 43.020-family texts; treat algorithm internals via published cryptanalysis *verdicts* (broken/prohibited/modernised classes), not via reproduction.
2. **Configuration auditing:** allow-lists, no-cipher acceptance, triplet custody/retention, RAND-generation assurance — artefacts an authorised assessor requests (Module 12).
3. **Composition tracing:** follow Kc-dependent protections (temporary allocation delivery, signalling confidentiality) to expose coupled degradations.
4. **Sunset accounting:** GSM-column retirement is measured as trust-row elimination (T-3), with population-scoped residuals (Module 03 Lesson 07).

## 13. Defensive Security Analysis

- **GS-1:** no UE-side repair exists within GSM (no network proof to require). Mitigation is architectural: path closure/sunset; interim device policy restricting GSM acceptance where platforms support it (T-7 scoped).
- **GS-2:** allow-list modernised algorithm classes only; prohibit legacy generations per current TS lineage; eliminate no-cipher acceptance where service permits; audit RAN/core ciphering configuration estate-wide.
- **GS-3:** accept as specified absence — compensate by migration to integrity-bearing regimes; behavioural anomaly detection is residual, not corrective.
- **GS-4/GS-5:** triplet minimisation (batch sizing, expiry), custody access control/audit, RAND-generation assurance; roaming-delivery governance (TB-5).
- **Priority:** admission/path closure dominates all GSM-internal hardening (Module 01 weakest-column rule applied to cryptography).

## 14. Detection and Mitigation

- **Detection signals (operator-side):** no-cipher/weak-algorithm mode incidence in serving telemetry; triplet-consumption anomalies; authentication-failure clusters (also fault-confounded); downgrade-traversal volumes into GSM columns (composition signal, Module 03).
- **Detection limits:** passive decryption/harvest under weak classes leaves no network trace (L-7 analogue); integrity absence means manipulation may be cryptographically invisible (behavioural layers only).
- **Mitigation order:** path closure → algorithm allow-list enforcement → custody/freshness assurance → telemetry. GSM-internal measures are interim risk reduction for retained legacy populations, explicitly time-boxed by sunset planning.

## 15. Research Exercise

Using TS 43.020/TS 33.102-lineage property statements and §11 classes only:

1. Complete the §8 property matrix with citation families per row; mark which rows changed in UMTS (Lesson 02 preview) vs. persisted.
2. Triplet-custody audit list (artefact-level): batch generation provenance, serving storage controls, expiry/reuse discipline, roaming delivery governance, compromise-response criteria. No live procedures.
3. Rewrite three claims graded: (a) "GSM calls are encrypted, therefore private"; (b) "A5 was hacked, therefore all GSM confidentiality is zero today"; (c) "The phone should just refuse fake networks." Each: property, class, deployment variable.
4. Diagram (table form) GSM P3→P5 composition showing which protections depend on Kc delivery succeeding — identify coupled-degradation points.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only). No cryptographic values appear.

### Scenario A — Normal legacy run (fictional, compliant)

S-1001's device authenticates one-way, ciphering activates in a modernised algorithm class, temporary identity allocated. Properties realised: UE→network proof + class-strength confidentiality. Properties absent regardless: network proof, integrity. **Lesson:** even perfect GSM deployment caps at the §8 matrix right-hand column.

### Scenario B — Coupled degradation (fictional audit)

A fictional GSM area permits no-cipher operation. Audit finds TMSI-class allocation deliveries and signalling equally exposed (Kc-dependent protections fall together), plus passive-harvest exposure at bootstrap. Finding filed GS-2 with allow-list remediation; sunset scoping noted. **Lesson:** absence of ciphering is a composition failure, not a single-channel gap.

### Scenario C — Triplet custody incident shape (fictional, class-level)

Fictional serving-node batch leakage (fictional) exposes unused expected-SRES material. Impact graded GS-4: prepared subscriber-impersonation risk for affected challenges; remediation: batch minimisation, expiry, custody audit, forced re-issuance process. **Lesson:** precomputation custody is a designed-in cost of triplet logistics (Lesson 02 contrasts quintuplet/token design).

### Scenario D — Claim repair (fictional review)

Draft: "GSM encryption protects subscribers from fake towers." Correction: one-way authentication offers no fake-tower check; ciphering (when present/strong) protects session content after presentation, not identity at P3. Rewritten per §8 rows. **Lesson:** phase-ordered properties prevent category errors.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| A5 / GEA families | GSM circuit / packet ciphering algorithm classes (property-level classes in this course) |
| AuC | Authentication Centre (home triplet generation) |
| Kc | Cipher-key material derived with SRES (session confidentiality seed) |
| Ki | Long-term subscriber key (SIM + AuC custody) |
| No-cipher operation | Configuration permitting unencrypted Um operation (policy surface) |
| One-way authentication | UE→network proof only; no network→UE verification (T-3) |
| RAND / SRES | Challenge value / SIM-computed signed response |
| Triplet | (RAND, expected SRES, Kc) batch-precomputed authentication bundle |

## 18. Technical Interview Questions

1. State GSM authentication's proved direction and the exact missing reciprocal proof. Why can't configuration add it?
2. Triplets: generation custody, delivery path, consumption, and the replay/custody costs of precomputation.
3. "Encrypted therefore private/authenticated": refute using §8 rows (confidentiality class × integrity absence × directionality).
4. Which GSM properties did standards later prohibit or modernise, and which absences persist by design in the regime?
5. Coupled degradation: name three protections that fall together when ciphering is absent.
6. Map GS-1…GS-5 to Modules 03 objectives/trusts (T-3, O-1, O-4).
7. Why does path closure dominate GSM-internal hardening in the mitigation order?

## 19. Knowledge Assessment

**Short answers:**

1. Who generates triplets, and where is Ki custodied?
2. What does a successful GSM authentication prove, and to whom?
3. Name the two specification absences (integrity; network proof) in one line each.
4. Which TS specifies GSM security-related network functions?

**Applied:**

5. Grade claims: (a) modernised-class GSM ciphering = strong confidentiality, still no integrity/network-proof; (b) prohibited-generation class in a retained deployment = practical-break exposure class; (c) no-cipher acceptance = coupled P3/P5 degradation.
6. Draft the GS-2 allow-list audit paragraph for fictional Operator Fictional-01 (classes question, telemetry artefact, sunset linkage).

**Answer-key outline:** (1) AuC (home); SIM + AuC. (2) Module holds Ki (UE→network only); network learns nothing proven to UE. (3) No network→UE authentication; no integrity protection. (4) TS 43.020. (5) (a) Correct per §8; (b) correct class-level (prohibited generations); (c) correct composition finding. (6) Allow-list artefact families: RAN/core ciphering configuration inventory, mode-incidence telemetry, prohibition-conformance statement, sunset plan linkage.

## 20. Summary

GSM authentication proves only that a module holds Ki, toward a network the UE cannot verify; GSM ciphering optionally adds class-dependent confidentiality with no integrity and no presentation protection. Triplet precomputation adds custody costs. These are specification properties — the historical baseline whose absences (T-3, GS-3) define the false-cell corridor and whose algorithm classes were progressively prohibited/modernised. UMTS (next lesson) keeps the challenge–response skeleton but installs the missing wall: mutual verification, sequence freshness, integrity keys, and quintuplet logistics.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 43.020, *Security related network functions* (Release 4 onward; GSM security functions, algorithm prohibition lineage incl. GEA1/GEA2) — https://www.3gpp.org/ftp/Specs/html-info/43020.htm
2. 3GPP TS 33.102, *3G security; Security architecture* (GSM heritage contrast) — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
3. 3GPP TS 24.008, *Mobile radio interface Layer 3 specification; Stage 3* (procedure placement) — https://www.3gpp.org/ftp/Specs/html-info/24008.htm

**Research context**

4. GSM cryptanalysis classes (A5/GEA generation weaknesses, prohibition decisions, no-integrity manipulation literature, triplet-logistics analyses) are reviewed with full, verified citations in Module 15 and Module 04 Lesson 06. This lesson asserts classes and verdicts only — no constructions or parameters.

---
