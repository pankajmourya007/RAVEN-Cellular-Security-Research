# Lesson 05: Authentication Vectors, Failure Handling, and Downgrade Risks

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Compare authentication-vector handling across generations (GSM triplets, UMTS quintuplets, EPS vectors, 5G home-confirmed material) by custody, contents-role, freshness state, and consumption model.
2. Build a failure taxonomy: which failures the UE detects (in-module), which the serving node detects, which the home detects (5G), and which policy responses (reject, retry, resync, new vectors, re-identification, refusal) specifications permit.
3. Analyse failure paths as robustness surfaces (storms, denial), privacy surfaces (re-identification triggers, resync signalling), and downgrade enablers.
4. Describe downgrade threat models at property level: negotiation-allow-list weaknesses, fallback-path composition, and interworking reversion, with their specification basis and evidence grades.
5. Distinguish vector-custody risk (TB-4/TB-5, Adversary D/E) from presentation risk (TB-1, Adversary B) and from UE-handling variance (F/T-7) in any failure-path finding.
6. Grade claims of the form "failure handling re-exposes identities" or "downgrade attacks break AKA" precisely.

## 2. Introduction

Authentication is a stateful negotiation: vectors are minted, stored, consumed, and sometimes exhausted; exchanges fail in several distinct places; and policies decide what happens next. Those policies are where security engineering meets risk management. A reject that retries with a fresh vector costs availability; a reject that falls back to re-identification costs privacy; a retry that exhausts the batch costs both. Specifications permit several behaviours; deployments choose one.

Downgrade risk belongs to the same analysis because the most consequential failure-path outcome is not an error message but a *regime transition*: an episode that ends in a weaker column inherits that column's rows (Module 01 path sets; Lesson 02 UA-5). This lesson formalises vectors, failures, and downgrades together, then Lesson 06 closes the module with the ciphering/integrity comparison.

## 3. Technical Background

### 3.1 Vector models across generations (role level)

| Generation | Bundle role-name | Home state dependence | Serving custody | Consumption notes |
| --- | --- | --- | --- | --- |
| GSM | Triplet (challenge, expected response, cipher key) | None beyond sequence-free RAND discipline | VLR/SGSN batch storage | Reusable-window risks if RAND reused; batch exhaustion |
| UMTS | Quintuplet (+ network token, integrity key) | SQN window maintained home-side | VLR/SGSN batch storage | Token binds challenge to home generation; desync triggers resync |
| EPS | EPS vector (+ serving hierarchy inputs) | SQN state as UMTS; key derivation expanded | MME store; AS keys derived and forwarded | Local serving verdict (pre-5G) |
| 5G | Home-confirmed material (AUSF/UDM-mediated) | SQN + confirmation expectations | AMF receives challenge material; AUSF holds confirmation role | Serving quantity only; home verdict |

Property trend: vector *contents* became increasingly bound to home state (token → confirmation), while *custody points* multiplied (home store → serving store → SBI-mediated services). Theft impact shifts from replay-preparation (bounded by freshness) toward home-authority compromise concerns (D/E lane) without eliminating serving custody duties.

### 3.2 Failure taxonomy (conceptual)

Detected by USIM in-module (no response computed): MAC/token verification mismatch; sequence-number freshness failure (with resync signalling form).

Detected by serving node: response mismatch against expected value; vector exhaustion (no material); confirmation mismatch (5G, home-side verdict relayed).

Detected by home (5G): AUSF confirmation failure vs. its own expectation.

Permitted policy responses (properties, not procedures): reject-and-retry (new vector), resync handling, re-identification request (permanent identity involved again), refusal/attachment termination, and (5G) serving-side rejection or fallback attempts. Each response has a security reading:

- **Retry with fresh vector:** availability-positive, reveals nothing new; storm risk if repeated.
- **Resync:** restores freshness; signalling is privacy-sensitive (concealment design exists) and rate-discriminable.
- **Re-identification:** returns the UE to the P3 branch (Module 03) within an unprotected or weakly protected channel state depending on procedure point; the privacy-relevant response.
- **Refusal:** availability-negative, privacy-positive (no identity demanded); policy choice outweighing service.

### 3.3 Downgrade threat models (property level)

Three distinct mechanisms share the phrase "downgrade":

1. **Negotiation downgrade (algorithm/capability):** UE and network advertise algorithm sets; policy allow-lists decide the strongest mutually acceptable choice. If an estate accepts weak/null options (LA-4), protection is configured down regardless of adversary. Threat basis: configuration + capability advertisement; UE-side null-acceptance policy is device-class variable (F/T-7). Specification basis: mode procedures per generation (Lesson 06 compares). Grade: implementation-dependent policy surface; documented per class.
2. **Regime downgrade (path composition):** selection/steering/admission route the UE into a weaker RAT column (LTE/GSM), where that column's rows (presentation, one-way auth, cipher classes) apply for the episode. Threat basis: configuration conjunction (Module 03 Lesson 04 §3.3). Grade: standardised mechanisms; exploitability per audited path set.
3. **Interworking reversion (episode mechanics):** CSFB, EPS↔5GS transitions, NSA anchoring place the UE in an older core's procedures for the episode. Threat basis: service-continuity architecture. Grade: architectural fact; exposure per population/path.

Common analytical error: merging these into a single "downgrade attack" with a blended severity. Each has a different owner (algorithm-policy owner, radio-planning/admission owner, voice/interworking owner) and different evidence.

## 4. Architecture and Internal Working

### 4.1 Vector lifecycle (custody view)

Generation at home (HSM/credential custody) → delivery to serving node (protected core signalling; TB-4/TB-5 in roaming) → storage (batch, expiry, access control) → consumption per run (single-use discipline) → state update (SQN window, confirmation records) → retirement (expiry, exhaustion, key rotation). Each stage has an owner and an audit artefact (Module 02 Lesson 06 custody template applies unchanged). Findings at delivery/storage are infra-lane; findings at "insufficient vectors force re-identification" are policy-lane; findings at token/confirmation mismatch are mechanism-lane.

### 4.2 Failure-path decision structure (defensive reading)

Serving policy at a failure chooses among {retry fresh vector, resync, re-identify, refuse}. The privacy-ordered preference for equivalent availability is: refuse or retry > resync (rate-scoped) > re-identify. Specifications permit ranges; deployments must document their choice as risk acceptance (Module 12 assessment question: "what triggers re-identification, and what protects the identity request when it does?"). A re-identification trigger combined with an unanchored camped cell is exactly the composition Module 03 models at P3.

### 4.3 Downgrade decision points (configuration map)

- Algorithm allow-lists and null-acceptance (UE policy + network policy).
- Admission of legacy RATs and steering priorities (network policy).
- Voice continuity mechanism (IMS vs. CSFB) and interworking enablement (network policy).
- Anchoring choice per deployment (SA/NSA/EPC interworking) (network policy).

Every item is observable as an artefact, auditable per population, and owned outside the radio. None requires adversary detail to assess.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph VEC["Vector lifecycle"]
        direction LR
        GEN["Home generation<br/>(credentials, SQN state)"]
        DEL["Delivery<br/>(TB-4/TB-5)"]
        STO["Serving storage<br/>(batch, expiry)"]
        USE["Consumption<br/>(single-use runs)"]
        RET["Retirement<br/>(expiry/rotation)"]
        GEN --> DEL --> STO --> USE --> RET
    end
    subgraph FAIL["Failure policy node"]
        direction TB
        POL{"Response choice"}
        R1["Retry fresh vector"]
        R2["Resync"]
        R3["Re-identify (P3 return!)"]
        R4["Refuse"]
        POL --> R1
        POL --> R2
        POL --> R3
        POL --> R4
    end
    USE --> POL
```

*Figure 1 — Vector lifecycle and failure-policy node. The re-identify branch is the privacy-relevant edge into Module 03's presentation surface.*

```mermaid
flowchart TB
    subgraph DG["Three downgrade mechanisms"]
        direction TB
        N1["Negotiation downgrade<br/>algorithm/capability allow-lists"]
        N2["Regime downgrade<br/>path composition (RAT column)"]
        N3["Interworking reversion<br/>episode mechanics (CSFB/N26/NSA)"]
    end
    OWN["Owners: algorithm-policy<br/>vs. radio-planning/admission<br/>vs. voice/interworking"]
    EVID["Evidence: policy artefacts<br/>vs. path audits<br/>vs. interworking inventory"]
    DG --> OWN
    DG --> EVID
```

*Figure 2 — Downgrade separation. One phrase, three findings, three owners.*

## 6. Cellular Technologies Involved

- **GSM:** triplets, A5-class negotiation (incl. no-cipher), one-way auth (failure semantics without network tokens).
- **UMTS:** quintuplets, SQN/resync, RRC integrity.
- **LTE/EPS:** EPS vectors, NAS counters, local serving verdicts, CSFB/SGs interworking.
- **5G SA:** home-confirmed AKA, SUCI presentation, SBI custody; SEPP in roaming.
- **Interworking:** N26-class translation, NSA anchoring, legacy fallback.
- **Device:** USIM/ME failure-handling and policy conformance (F/T-7).

## 7. Protocols and Interfaces

| Interface/mechanism | Failure/vector content (research level) | Boundary |
| --- | --- | --- |
| Um/Uu authentication exchanges | Challenges, tokens, responses, rejects (per generation) | TB-1 |
| Security-mode procedures | Algorithm negotiation inputs and activation (Lesson 06) | TB-1 (policy applied from core) |
| MAP / S6a / Nudm-Nausf paths | Vector material transit | TB-4/TB-5 |
| S1/NG serving paths | Policy decisions, re-identification triggers | TB-3 |
| Resync signalling | SQN-state indication (concealed forms) | TB-1/TB-3 |

Normative anchors: TS 43.020 (GSM functions), TS 33.102 (UMTS), TS 33.401 (EPS), TS 33.501 (5G), NAS Stage-3 specs for procedure detail.

## 8. Authentication and Security Mechanisms

Failure-handling security matrix:

| Response | Availability | Privacy | Downgrade link | Notes |
| --- | --- | --- | --- | --- |
| Retry fresh vector | Good | Neutral | None | Storm-bounded by policy |
| Resync | Restores state | Sensitive signalling (rate-scoped) | None | Oracle concerns per analysis literature |
| Re-identify | Restores service | **Worst** (P3 return) | Enables B-class composition if unanchored | Must be policy-documented + protected |
| Refuse | Poor | **Best** | None | Service-vs-privacy trade stated |
| Fallback to weaker RAT | Good (coverage) | Worst (column rows) | Regime downgrade itself | Owner: admission/steering |

## 9. Attack Surface Analysis

1. **FV-1 Re-identification policy surface:** triggers, protection state at request, serving-node owner.
2. **FV-2 Vector custody surface:** delivery/storage/exhaustion (D/E lane).
3. **FV-3 Resync signalling surface:** rate/clustering observability, oracle-class analyses.
4. **FV-4 Negotiation policy surface:** allow-lists, null acceptance (LA-4).
5. **FV-5 Path-reversion surface:** regime/interworking transitions (S-2/UA-5/NA-6).
6. **FV-6 Device-handling surface:** UE conformance to counters, rejects, and security-mode enforcement (F/T-7).

## 10. Threat Model

- **Adversary B (false cell):** benefits from FV-1 when serving policy re-identifies on failure; benefits from FV-5 when paths re-enter legacy columns. Does not interact with FV-2 stores.
- **Adversary A (passive):** resync/identity/failure emissions where observable (TB-1), plus metadata.
- **Adversary D/E:** FV-2 custody (vectors, SQN state, confirmation records) and SBI stores.
- **Adversary F/T-7:** FV-6 conformance variance, including null-acceptance behaviour classes.
- **Configuration adversary (operator policy):** weak allow-lists, permissive re-identification, retained legacy admission. Not malicious-party modelling but risk-acceptance auditing (§4.3).
- **Assumptions under test:** re-identification triggers documented/minimised; algorithm allow-lists current; path inventory current; vector custody governed; counters/storm baselines established.

## 11. Documented Vulnerabilities and Research

- **Specification properties:** the failure taxonomy and permitted response ranges are standardised (NAS Stage-3 + security architecture families); no-cipher acceptance and algorithm negotiation ranges are specified options.
- **Analysis literature:** SQN/resync privacy and oracle analyses; EPS/5G false-base-station studies tying re-identification to P3 exposure; downgrade-composition research (path-based). Grade: peer-reviewed property findings; per-deployment prevalence requires evidence.
- **Measurement record:** paging/temporary-lifecycle and authentication-failure telemetry studies in studied deployments. Grade: experimentally demonstrated per deployment.
- **Implementation classes:** UE null-acceptance and counter-handling variance reported per device class. Grade: implementation-dependent.
- **Negative record:** no consensus that conformant mutual AKA is breakable by failure-path manipulation alone; downgrades route to weaker columns rather than breaking AKA cryptography.

## 12. Offensive Security Research Perspective

Analytical questions only:

1. For a named deployment: which failure classes trigger which responses (from published policy summaries or authorised audit artefacts)?
2. Which downgrade mechanism does a claim actually concern, and what is its owner-specific artefact?
3. What does the vector custody map contain, with what retention and access?
4. Which observations discriminate resync anomalies from faults (rates, clustering, maintenance correlation)?

No procedure for inducing failures or downgrades is described anywhere in this course.

## 13. Defensive Security Analysis

- **FV-1:** minimise re-identification triggers; protect identity request (path closure toward legacy columns; SUCI in SA); document policies as risk acceptance with owner sign-off.
- **FV-2:** batch minimisation, expiry, custody access control/audit, rotation (Module 02 Lesson 06 template).
- **FV-3:** resync rate telemetry, storm discrimination, concealment-conformance scope.
- **FV-4:** allow-list hygiene (prohibit null/legacy per policy), capability-review, per-class device scope.
- **FV-5:** path/interworking inventory, per-episode labelling, sunset/steering policy, anchoring choice review.
- **FV-6:** conformance-evidence scoping in claims; update discipline.

## 14. Detection and Mitigation

- **Signals:** re-identification event rates (policy telemetry), resync-rate anomalies, vector-exhaustion patterns, algorithm-choice distributions, RAT-transition volumes per population.
- **Confounders:** provisioning drift, coverage outages, maintenance, device mix, roaming partner change.
- **Correlation standard:** Lesson 05 (Module 03) attribution workflow; absence/presence arguments for anchoring where relevant.
- **Mitigation order:** path closure/policy restraint (privacy) → allow-list/custody assurance → failure telemetry governance → corroborated detection.

## 15. Research Exercise

Using §3 tables and verified TS families:

1. Complete the vector-model table with citation families per row; annotate custody points per generation.
2. Failure-policy audit design for fictional Operator Fictional-01: question list per response class (trigger, protection state, owner, evidence artefact) with no live procedures.
3. Rewrite three claims: (a) "A resync storm proves IMSI-catcher activity"; (b) "If AKA fails the phone falls back to 2G and is harvested"; (c) "Downgrade attacks break 5G authentication". Each: mechanism, owner, evidence grade.
4. Classify five findings by surface FV-1…FV-6 and lane (B/A/D/E/F/policy): re-identification rate spike; SBI key-store overreach; allow-list containing null cipher; RAT-transition volume jump after policy change; UE accepting a null algorithm class.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only). No key values appear.

### Scenario A — Policy-induced privacy loss (fictional audit)

Serving policy re-identifies on the first response mismatch (fictional). Audit reading: FV-1 trigger too permissive; recommendation retry-with-fresh-vector first, re-identify only after bounded attempts, and pair every re-identification with protection-state analysis. Availability argument recorded. **Lesson:** failure policy is a privacy control.

### Scenario B — Three downgrades, three findings (fictional estate)

One review separates: allow-list containing a prohibited generation (FV-4, algorithm owner); GSM fallback admitted for a fleet (FV-5, admission owner); CSFB enabled where VoLTE agreed (FV-5/interworking owner). Three findings, three fixes, no blended severity. **Lesson:** §3.3 separation applied.

### Scenario C — Resync storm attributed (fictional)

Post-maintenance storm: batch desync (fictional custody issue) rather than adversary. Correlation artefacts: maintenance record + batch audit. Residual telemetry retained as baseline; no attack claim filed. **Lesson:** confounder discipline protects credibility.

### Scenario D — Device class variance (fictional procurement)

Acceptance review notes a device class accepting a null algorithm where policy forbids it (F/T-7, FV-6). Finding: per-class scope, procurement remediation question, no generation-wide claim. **Lesson:** UE policy is a device property.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Confirmation mismatch | 5G home-side verdict inconsistency (AUSF expectation vs. serving quantity) |
| Downgrade (three senses) | Negotiation / regime / interworking reversion (§3.3) |
| Expected response | Network-side expected value for UE response comparison |
| Home-confirmed material | 5G AKA material with home expectation/confirmation roles |
| Quintuplet / triplet / EPS vector | Generation-specific authentication bundles (role level) |
| Re-identification | Serving request for permanent (or concealed) identity after failure |
| Resync | Sequence-state realignment signalling |
| SQN window | Home-side freshness state bounding vector acceptance |

## 18. Technical Interview Questions

1. Compare triplet/quintuplet/EPS/5G vector custody: what is stored where, and which adversary lane owns each custody point?
2. Failure taxonomy: who detects what, and which response is privacy-worst? Justify.
3. Distinguish the three downgrade mechanisms with one owner and one artefact each.
4. "Resync storms prove attack" — refute with two benign mechanisms and the correlation needed.
5. Why does re-identification interact with camped-cell anchoring even though it is a serving-core decision?
6. Which failure-path findings belong to F-lane (device) rather than policy or custody lanes?
7. How should a report express the trade-off between refusal and availability?

## 19. Knowledge Assessment

**Short answers:**

1. Name the four policy response classes after an authentication failure.
2. Which generation first added home-side confirmation of outcomes?
3. Which downgrade sense is entirely a configuration conjunction?
4. Where does SQN state live?

**Applied:**

5. Classify: (a) MME re-identifies after first mismatch; (b) AMF rejects without identity request; (c) UE accepts null cipher class; (d) visited-network vector store exposure.
6. Write the two-line reasoning for preferring "retry fresh vector" over "re-identify" under equal availability in a fictional estate.

**Answer-key outline:** (1) Retry, resync, re-identify, refuse. (2) 5G (AUSF confirmation). (3) Regime downgrade (path composition). (4) Home (AuC/UDM) with window tracking. (5) (a) FV-1 policy, privacy-worst branch; (b) FV-1 privacy-positive, availability cost; (c) FV-6 device class; (d) FV-2 custody, D/E lane. (6) Fresh vector preserves P3 avoidance and reveals nothing new; re-identification enters the identity branch; prefer the former unless bounded attempts fail.

## 20. Summary

Vector custody, failure policy, and downgrade mechanisms form one analytical unit: home state binding grew (token → confirmation) while custody points multiplied; failure responses trade privacy against availability with re-identification as the pivotal privacy branch; and "downgrade" denotes three configuration-owned mechanisms, not one attack. Evidence discipline (lanes, owners, confounders) keeps findings actionable. Lesson 06 completes Module 04 by comparing ciphering, integrity, and security-mode procedures across all four generations.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.102, *3G security; Security architecture* (UMTS AKA/failure semantics) — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
2. 3GPP TS 33.401, *SAE Security architecture* (EPS vectors/failure handling) — https://www.3gpp.org/ftp/Specs/html-info/33401.htm
3. 3GPP TS 33.501, *Security architecture and procedures for 5G System* (home confirmation/failure handling) — https://www.3gpp.org/ftp/Specs/html-info/33501.htm
4. 3GPP TS 43.020, *Security related network functions* (GSM vectors/ciphering negotiation) — https://www.3gpp.org/ftp/Specs/html-info/43020.htm
5. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (LTE failure paths) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
6. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* (5G failure paths) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

7. SQN/resync analyses, downgrade-composition studies, vector-custody incident records, and device-conformance findings are reviewed with full, verified citations in Modules 05, 09, 14, and 15. No prevalence claim is asserted here.

---
