# Lesson 03: TMSI and GUTI — Temporary Identities and Their Limits

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define Temporary Mobile Subscriber Identity (TMSI) (including packet-domain P-TMSI heritage) and Globally Unique Temporary Identifier (GUTI), including GUTI composition at research level (Globally Unique Temporary Identity structure per TS 23.003).
2. Explain allocation, scope, lifetime, reallocation, and validity handling by serving nodes (VLR/SGSN; MME), and inter-node context transfer implications.
3. State the privacy properties temporary identities are designed to provide (non-presentation of permanent identity; reduced passive linkability) and the conditions each property depends on.
4. Analyse documented failure modes: permanent-identity paging, infrequent/predictable reallocation, cross-node linkage, identity-request conditions, and interworking translation custody.
5. Distinguish temporary-identity weaknesses from permanent-identity presentation weaknesses, and assign each to the correct defensive owner.
6. Evaluate claims of the form "TMSI/GUTI protects privacy" or "temporary identities are useless" with generation-, configuration-, and procedure-specific evidence grades.

## 2. Introduction

If permanent identities are the asset, temporary identities are the shield — designed so the air interface need not carry the IMSI in routine operation. The shield is real and valuable: in normal LTE operation with a valid context, the network addresses the UE by GUTI, not by IMSI. Yet two decades of cellular privacy research have shown that shields fail in patterned ways: when they are not rotated, when paging falls back to the permanent identity, when allocations are predictable or linkable across nodes, and when the conditions for requesting the permanent identity are looser than operators assume.

This lesson studies temporary identities as a mechanism with stated assumptions, tested failure modes, and auditable controls. It prepares the comparison in Lesson 05 and the privacy threat models of Module 09.

## 3. Technical Background

### 3.1 TMSI (GSM/UMTS heritage)

The TMSI is a serving-network-allocated alias for the IMSI, used in GSM circuit-switched mobility (with P-TMSI heritage for packet-switched contexts in GPRS/UMTS). Properties:

- **Scope:** meaningful within the allocating VLR/SGSN domain (and its Location/Routing Area context); another serving node may not recognise it, triggering fresh identification procedures.
- **Allocation moment:** delivered to the UE over a protected channel after successful authentication/security establishment in normal flows (ciphered where GSM ciphering applies; integrity-protected contexts in UMTS).
- **Size/structure:** short opaque value (up to 4 octets) with no subscriber-derived content by design. Any structure or predictability is an allocation-policy property, not a specification requirement.
- **Validity:** the UE presents its TMSI at location updating/attach attempts; the serving node accepts (and avoids requesting the IMSI) only if the TMSI maps to a known, valid record in its scope.

### 3.2 GUTI (LTE/EPS)

The GUTI is the EPS temporary identity allocated by the MME (specified in TS 23.003 numbering/identity provisions; procedures in TS 24.301, *Non-Access-Stratum (NAS) protocol for EPS; Stage 3*). Composition at research level:

- **GUMMEI part:** globally unique MME identifier component (PLMN-derived MME group/identity fields) — locates the allocating MME's domain.
- **M-TMSI part:** MME-allocated temporary subscriber part, opaque to outsiders.

The GUMMEI portion is *intentionally* informative (it routes context retrieval between MMEs); the M-TMSI portion carries the privacy load. Analysts must not treat the whole GUTI as a random opaque string: its structure is part of its security analysis (Lesson 05).

LTE also recognises related temporary forms in procedure contexts (for example S-TMSI used in paging-related identification, derived for compact paging references). This lesson treats S-TMSI as a paging-efficiency derivative of GUTI-class identity, not as an independent privacy mechanism.

### 3.3 The 5G successor in one paragraph

5G SA uses the 5G-GUTI, allocated by the AMF with analogous structure (GUAMI + 5G-TMSI-class parts; TS 23.003/TS 24.501). Its differences matter (Lesson 04), but its privacy logic is inherited: temporary presentation after initial SUCI-based registration, serving-scoped validity, reallocation discipline as an operator property. Temporary-identity failure modes therefore transfer conceptually across generations even where permanent-identity presentation was fixed by SUCI.

## 4. Architecture and Internal Working

### 4.1 Allocation lifecycle (conceptual, all temporary systems)

1. **Bootstrap:** initial registration/attach without accepted temporary identity → permanent-identity involvement (IMSI conditions or SUCI) → AKA → security activation.
2. **Allocation:** serving node (VLR/SGSN/MME/AMF) creates a fresh temporary identity, binds it to the subscriber context internally, and delivers it to the UE inside protected signalling.
3. **Routine use:** subsequent procedures present the temporary identity; serving node resolves locally without permanent presentation or home-record fetch where context permits.
4. **Reallocation:** on policy triggers (new attach, periodic refresh, node change, security events), serving node replaces the temporary identity and retires the old mapping subject to in-flight procedure completion.
5. **Invalidation:** context loss, deregistration, node/domain exit, or expiry forces return to bootstrap conditions — the moment permanent-identity design matters again.

Defensive quality lives almost entirely in steps 2–4 as *policy*: freshness frequency, unpredictability of values, mapping retention, and refusal discipline when presented values are stale/foreign.

### 4.2 Scope and context transfer

- **Intra-node:** trivially valid; no permanent presentation needed for routine procedures.
- **Inter-node within operator (MME relocation, VLR change):** context transfer mechanisms let the new serving node obtain the subscriber context using the GUMMEI-located old MME (LTE) or MAP-based retrieval (2G/3G). Whether permanent presentation is avoided depends on transfer success and policy. Failure falls back to bootstrap conditions.
- **Inter-operator (roaming):** temporary identity is visited-scoped (Module 01, Lesson 07). Home remains authoritative; visited mappings are local custody.
- **Inter-system (EPS↔5GC, RAT transitions):** identity translation at interworking functions creates cross-regime mappings (Module 01, Lesson 07). Custody and retention of those mappings are TB-4 governance items.

### 4.3 Paging: where temporary identity is stressed

Paging is the network's way to reach an idle UE. Privacy-optimal paging addresses the UE by temporary identity. Failure modes studied in the literature and taught here as *classes*:

- **Permanent-identity paging:** the network pages by IMSI/SUPI-class identity, broadcasting the permanent identifier to every observer in the paging area regardless of TMSI/GUTI discipline elsewhere.
- **Linkable paging correlation:** repeated paging events with constant temporary values let passive observers build presence/activity timelines linkable across time (Adversary A), even without permanent disclosure.
- **Forced-identity conditions:** procedures that reject temporary presentation and demand permanent identity under attacker-influencable conditions belong to the false-cell lane (Module 05) and are stated here only as a lifecycle interaction: bootstrap conditions are the attack surface; allocation discipline decides how often bootstrap occurs.

Paging behaviour is serving-core/RAN configuration plus specification permissions. It is auditable — and in published research it has repeatedly been found wanting in specific deployments. Prevalence claims require deployment evidence.

### 4.4 Relationship to AKA and security contexts

Temporary-identity acceptance is not authentication. A presented TMSI/GUTI asserts context continuity ("recognise me"); AKA proves subscription possession. Serving nodes combine both: recognised temporary identity can shorten procedures, but security activation and fresh AKA follow specification/policy triggers. Conversely, AKA success enables fresh temporary allocation. Reports must never describe temporary-identity presentation as proof of identity (cf. Lesson 02: identifiers select records; AKA proves possession).

## 5. Architecture Diagram

```mermaid
flowchart TD
    BOOT["Bootstrap needed<br/>(no valid temp. identity)"]
    PERM["Permanent-identity involvement<br/>IMSI conditions / SUCI (5G)"]
    AKA["AKA + security activation"]
    ALLOC["Serving node allocates<br/>fresh TMSI / GUTI / 5G-GUTI"]
    USE["Routine procedures<br/>present temporary identity"]
    REALLOC{"Reallocation trigger?<br/>(policy: attach, refresh,<br/>node change, security event)"}
    PAGE["Network paging<br/>by temporary id (optimal)<br/>vs. permanent id (failure mode)"]
    INVALID["Context invalid / foreign temp. id"]
    BOOT --> PERM --> AKA --> ALLOC --> USE
    USE --> REALLOC
    REALLOC -->|"yes"| ALLOC
    REALLOC -->|"no"| USE
    USE --> PAGE
    USE -->|"mobility / expiry"| INVALID --> BOOT
```

*Figure 1 — Temporary-identity lifecycle. Privacy holds only while allocation is fresh, unpredictable, correctly scoped, and paging-disciplined; every return to bootstrap re-exposes the permanent-presentation question.*

```mermaid
sequenceDiagram
    participant UE as UE
    participant SERV as Serving core (VLR/SGSN/MME)
    participant HOME as Home (HLR/HSS)
    UE->>SERV: Attach with presented TMSI/GUTI (or none)
    alt Presented temporary identity valid in scope
        SERV->>UE: Accept context; AKA/security per procedure
        SERV->>UE: Fresh temporary identity (reallocation policy)
    else Unknown / expired / foreign temporary identity
        SERV->>UE: Request permanent identity (via RAN)
        UE->>SERV: IMSI (legacy conditions) [5G SA: SUCI at registration]
        SERV->>HOME: Fetch/confirm subscriber context
        HOME-->>SERV: Context / vectors
        SERV->>UE: AKA + security activation
        SERV->>UE: Allocate temporary identity
    end
    Note over UE,SERV: Paging thereafter should use temporary identity;<br/>permanent-identity paging defeats the lifecycle (failure mode)
```

*Figure 2 — Acceptance vs. bootstrap branches (conceptual; per-generation messages in Module 06). Serving-node policy at the branch point is the auditable control.*

## 6. Cellular Technologies Involved

- **GSM:** TMSI in location updating and paging; LA-scoped validity; MAP context retrieval on VLR change.
- **UMTS:** TMSI (CS) / P-TMSI (PS) heritage; routing-area contexts; inter-system (GERAN↔UTRAN) temporary-identity non-portability driving bootstrap frequency.
- **LTE:** GUTI (GUMMEI + M-TMSI), S-TMSI paging derivative; MME context transfer via GUMMEI routing; EPS NAS procedures (TS 24.301).
- **5G SA:** 5G-GUTI (GUAMI + temporary part), allocated by AMF; registration-area mobility; RRC_INACTIVE notify-area paging variants (Modules 06/09 for procedure depth).
- **Interworking:** EPS↔5GC and RAT transitions translate or replace temporary identities (Module 01, Lesson 07); mappings concentrate at translation functions.

## 7. Protocols and Interfaces

| Function | Protocol anchor (research level) | Identity involved | Trust boundary |
| --- | --- | --- | --- |
| TMSI allocation/use (2G/3G) | Layer 3 mobility management (TS 24.008 family) | TMSI/P-TMSI after security establishment | TB-1 presentation; TB-4 mapping custody |
| GUTI allocation/use (LTE) | EPS NAS (TS 24.301) | GUTI/S-TMSI-class | TB-1; TB-3 relay; TB-4 context transfer |
| 5G-GUTI allocation/use | 5GS NAS (TS 24.501) | 5G-GUTI | TB-1; TB-3/TB-4 |
| Numbering structure | TS 23.003 | Compositions/scopes | Specification basis for claims |
| Paging | RAN broadcast procedures per generation | Temporary (required) vs. permanent (failure) | TB-1 broadcast exposure |

Message-level paging encodings and reallocation triggers are Module 06 subjects. This lesson fixes lifecycle, scope, and failure classes.

## 8. Authentication and Security Mechanisms

- **Confidentiality of allocation:** fresh temporary identities are delivered after security establishment in normal flows, so passive observers should not witness the new↔old binding at allocation time. GSM ciphering weakness (where absent/weak) undermines this delivery protection — a composition finding, graded per regime/configuration.
- **Integrity of acceptance:** temporary presentation rides inside procedures that proceed to AKA/security activation per specification. Over-trusting temporary presentation without required AKA triggers is a serving-implementation finding (implementation-dependent), not a specification property.
- **Unpredictability as policy:** specifications require opaque allocation behaviour implicitly via privacy goals; concrete entropy/sequencing discipline is operator/vendor policy. Predictable allocation converts temporary identities into stable pseudonyms — functionally permanent for linkage purposes.
- **Scope enforcement:** visited/foreign temporary rejection and bootstrap fallback are specified behaviours; *frequency* of fallback is configuration-shaped (context-transfer success, validity windows, inter-node relations).

## 9. Attack Surface Analysis

1. **F-1 Permanent-identity paging (TB-1 broadcast).** Defeats temporary-identity privacy wholesale for affected populations. Documented class in cellular privacy research; deployment prevalence varies. Owner: serving-core/RAN paging configuration audit.
2. **F-2 Infrequent or absent reallocation.** Long-lived temporary values enable passive session/presence linkage (Adversary A) and strengthen false-cell correlation (B). Owner: MME/VLR/AMF allocation policy.
3. **F-3 Predictable allocation.** Sequential/structured temporary values leak ordering/census inferences and ease linkage hypotheses. Owner: allocation implementation (vendor + operator acceptance).
4. **F-4 Bootstrap-frequency engineering (threat-model level).** Conditions forcing context invalidity return UEs to permanent-presentation exposure. Stated here as lifecycle interaction only (Module 05 grades false-cell compositions); defensive lever is refusal/restraint policy plus admission closure.
5. **F-5 Mapping custody and translation concentration (TB-4).** Serving-node and interworking translation stores bind temporary↔permanent. Insider/platform compromise (D/E lanes) yields linkage at scale. Owner: data governance, retention limits, access audit.
6. **F-6 Foreign-scope acceptance variance.** Inconsistent validity handling across nodes/operators causes fallback storms (privacy loss) or, inversely, over-acceptance risks. Owner: inter-node/inter-operator configuration audits.

## 10. Threat Model

- **Assets:** unlinkability of sessions across time/place; non-disclosure of permanent identity in routine operation; secrecy of temporary↔permanent bindings from unauthorised parties.
- **Adversary A (passive):** primary beneficiary of F-2/F-3 (linkage without interaction) and F-1 (wholesale disclosure). Defeated only by fresh, unpredictable, paging-disciplined temporary operation — or, for permanent presentation, by SUCI in SA paths.
- **Adversary B (false cell):** benefits when bootstrap conditions (permanent-presentation regimes) are reachable (F-4 composition; Module 05). Temporary-identity validity handling at the *real* serving core does not restrain B, who has no core; restraint policies matter because they govern what genuine procedures demand, shaping the conditions literature reports.
- **Adversaries D/E (insider/platform):** target F-5 mapping stores. Impact is retrospective linkage of recorded temporary observations to permanent identities — the reason retention limits are security controls.
- **Assumptions under test:** reallocation occurs on every attach/security event (or justified policy equivalent); allocation values are unpredictable; paging never uses permanent identity outside specified exceptions; mappings retained minimally; foreign-scope handling consistent.

## 11. Documented Vulnerabilities and Research

- **LTE paging/temporary-identity privacy analyses:** peer-reviewed cellular-privacy research (2010s onward) documented that LTE temporary-identity mechanisms, as deployed in studied networks, permitted subscriber linkage/tracking in defined conditions — including permanent-identity paging behaviours and insufficient reallocation. Grade: experimentally demonstrated in studied deployments; prevalence implementation-dependent. Full citations: Module 15 (privacy case studies) and Module 09.
- **GSM TMSI analyses:** long-standing academic record on TMSI reallocation absence and passive linkage against GSM. Grade: standardised mechanism + demonstrated deployment behaviours.
- **Identity-request-condition research:** false-base-station studies (LTE/GSM) compose bootstrap conditions with elicitation (Module 15). Temporary-identity invalidity is a stated precondition in those results — reports must quote conditions, not generalise to "LTE broken".
- **Allocation-predictability findings:** device/network measurement studies have reported structured temporary allocation in specific implementations. Grade: implementation-dependent, per-deployment evidence required.
- **Specification direction:** successive TS 23.003/NAS revisions tighten identity-handling guidance (including paging constraints and reallocation expectations). Auditors cite the release applicable to the deployment under review.

## 12. Offensive Security Research Perspective

Analytical questions only; no linkage or elicitation procedure is taught:

1. For a named deployment (from published measurements/specifications): how often is the temporary identity reallocated, how predictable are values, is paging ever permanent-identity-based, and how are foreign/expired presentations handled?
2. Which lifecycle transitions (node change, RAT change, roaming entry) force bootstrap, and what permanent-presentation regime then applies?
3. Who custodies temporary↔permanent bindings (serving nodes, translation functions, logs), with what retention and access?
4. For published linkage claims: which cell/conditions were demonstrated (lab vs. field, network, release, configuration), and what would falsify generalisation?

## 13. Defensive Security Analysis

- **Reallocation discipline:** fresh temporary identity on attach/security events and defined refresh triggers; old-value retirement prompt. Audit metric: distribution of temporary-value lifetimes per serving node (privacy-preserving aggregates).
- **Unpredictable allocation:** cryptographically sound generation inside serving nodes; acceptance testing for sequential/structure leakage.
- **Paging hygiene:** prohibit permanent-identity paging outside explicitly specified exceptions; audit paging-identity usage rates per node/area. This single control closes F-1.
- **Validity-scope consistency:** harmonised foreign/expired handling across nodes and roaming partners; context-transfer reliability so bootstrap is rare in routine mobility.
- **Mapping governance:** minimise retention of temporary↔permanent bindings and translation logs; role-based access with audit; purpose limitation enforced technically where possible.
- **Bootstrap restraint (interface to Module 01 S-1):** serving-node refusal to demand permanent presentation where valid context transfer exists; SUCI path correctness in 5G (Lesson 04).

## 14. Detection and Mitigation

- **Operator telemetry (privacy-preserving):** permanent-identity request/paging rates by node; temporary-lifetime distributions; bootstrap-frequency by RAT-transition type; allocation-sequence anomaly checks. Sudden changes indicate misconfiguration or attack-relevant conditions and trigger audit.
- **Researcher observation (published-data level):** literature-grade linkage claims require passive-observation methodology statements (vantage, duration, ground truth) — Module 09/10 standards. Course exercises use synthetic logs only.
- **Mitigation priority:** (1) paging hygiene (F-1) → (2) reallocation + unpredictability (F-2/F-3) → (3) bootstrap restraint/minimisation (F-4 interface) → (4) mapping governance (F-5) → (5) scope-consistency audits (F-6).
- **Limit:** temporary-identity hygiene cannot compensate for a reachable cleartext-presentation regime (GSM column). Path-set closure (Module 01) remains primary; temporary discipline is the second layer, decisive inside LTE/5G paths.

## 15. Research Exercise

Using only published specifications and Section 22 references (synthetic logs only):

1. From TS 23.003, state GUTI composition (GUMMEI-class + M-TMSI-class parts) and explain which part carries routeability vs. privacy. Do the same, at lineage level, for 5G-GUTI via TS 24.501 structure.
2. Build a failure-mode table: F-1…F-6 | lifecycle step | adversary lane | audit artefact | primary control. 
3. Analyse a synthetic paging log (fictional values): compute paging-identity type distribution and temporary-value lifetime summary; write the finding at correct grade (no real-world prevalence claim).
4. Rewrite three claims precisely: (a) "GUTI is anonymous"; (b) "TMSI protects GSM privacy"; (c) "If paging uses IMSI, reallocation policy doesn't matter." State conditions under which each becomes defensible.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only); temporary values are labels `T-001`, `G-001` etc., not real encodings.

### Scenario A — Disciplined lifecycle (fictional, compliant)

S-1001 attaches; after AKA the MME allocates fresh GUTI label `G-101`. Idle paging uses `G-101`. On next attach a fresh `G-102` replaces it; `G-101` mapping retired promptly. A passive observer sees unlinkable labels per episode and never the IMSI. **Lesson:** all four lifecycle conditions (fresh, unpredictable-as-policy, scoped, paging-clean) jointly deliver the design privacy.

### Scenario B — Paging defeats allocation (fictional finding)

Operator Fictional-01 (fictional audit) reallocates GUTIs diligently, yet paging records show permanent-identity paging in one area. Passive-disclosure finding F-1 is filed against paging configuration; reallocation programme receives no credit against it. **Lesson:** per-failure-mode findings; no averaging.

### Scenario C — Long-lived temporary value (fictional)

A fictional SGSN (fictional audit) retains one P-TMSI across weeks of routine use. Synthetic logs show stable presence correlation across areas. Finding F-2 with control: attach-triggered reallocation + lifetime telemetry. **Lesson:** pseudonym stability is functionally permanent identity for linkage.

### Scenario D — Bootstrap moment (conceptual)

After RAT transition into a legacy regime (fictional path), context validity ends; bootstrap conditions apply and permanent-presentation exposure is governed by the entered regime (Module 01 Lesson 07), not by prior GUTI hygiene. **Lesson:** temporary discipline is per-path; path closure dominates.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| 5G-GUTI | 5G temporary identity allocated by AMF (GUAMI + temporary part) |
| Bootstrap | Registration without accepted temporary identity; permanent-presentation conditions apply |
| GUMMEI / M-TMSI | GUTI routeability part (MME domain) / privacy-bearing temporary part |
| GUTI | Globally Unique Temporary Identifier (LTE; MME-allocated) |
| P-TMSI | Packet-domain TMSI heritage (GPRS/UMTS PS) |
| Permanent-identity paging | Failure mode: paging by IMSI/SUPI-class identity (F-1) |
| Reallocation | Serving-node replacement of temporary identity with fresh value |
| S-TMSI | Compact paging-related derivative identity in LTE procedures |
| Scope | Node/domain within which a temporary identity is valid |
| TMSI | Temporary Mobile Subscriber Identity (GSM/UMTS serving alias) |

## 18. Technical Interview Questions

1. Decompose GUTI. Which part routes, which part protects, and why does the distinction matter for privacy claims?
2. Walk the five-step lifecycle. At which steps do F-1…F-6 attach?
3. Why is temporary presentation not authentication? What two errors follow from confusing them?
4. A network reallocates diligently but pages by permanent identity. Grade its passive-observer privacy. Which control was missing?
5. How do inter-node transfer and inter-system translation affect bootstrap frequency and linkage custody?
6. Published LTE linkage findings: what exactly was demonstrated, in what deployment scope, and what generalisation is prohibited?
7. Temporary hygiene vs. path-set closure (Module 01): which dominates in a GSM-fallback estate, and why?

## 19. Knowledge Assessment

**Short answers:**

1. Who allocates TMSI-class and GUTI-class identities respectively?
2. Which TS specifies EPS NAS temporary-identity procedures, and which specifies numbering composition?
3. Name failure modes F-1 and F-2 in one phrase each.
4. In 5G SA, which function allocates the 5G-GUTI?

**Applied:**

5. Synthetic audit: attach reallocation present, paging permanent-identity rate 8% in one area (fictional). Write the finding set with lanes and owners.
6. Rewrite: "GUTI use proves the subscriber is anonymous on LTE." Provide the conditional, gradeable version.

**Answer-key outline:** (1) VLR/SGSN (TMSI/P-TMSI heritage); MME (GUTI). (2) TS 24.301; TS 23.003. (3) Permanent-identity paging; infrequent/absent reallocation. (4) AMF. (5) F-1 open (paging config.), F-2 closed for attach-triggered scope; passive lane; no averaging. (6) "Where GUTI reallocation is fresh/unpredictable, paging is temporary-based, and bootstrap conditions avoid cleartext presentation, passive observers obtain per-episode pseudonyms rather than permanent identity; linkage resistance is deployment-graded."

## 20. Summary

TMSI and GUTI implement serving-scoped pseudonymity: fresh, opaque, locally resolvable aliases that keep permanent identities off the air in routine operation. Their privacy is conditional, not intrinsic — it requires disciplined reallocation, unpredictable allocation, temporary-based paging, reliable context transfer, restrained bootstrap demands, and governed mapping custody. Documented failures concentrate exactly on those conditions (permanent paging, long-lived values, predictable allocation, bootstrap composition), each auditable per deployment. SUCI (next lesson) removes permanent presentation from 5G SA bootstrap, but inherits this lifecycle: 5G-GUTI discipline remains an operator property. Lesson 04 examines SUPI/SUCI; Lesson 05 then compares all six identities on one disciplined table.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.003, *Numbering, addressing and identification* (TMSI/GUTI/5G-GUTI compositions and scopes) — https://www.3gpp.org/ftp/Specs/html-info/23003.htm
2. 3GPP TS 24.301, *Non-Access-Stratum (NAS) protocol for Evolved Packet System (EPS); Stage 3* (Release 8 onward; GUTI procedures) — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
3. 3GPP TS 24.008, *Mobile radio interface Layer 3 specification; Core network protocols; Stage 3* (Release 1999 onward; GSM/UMTS mobility-management identity handling) — https://www.3gpp.org/ftp/Specs/html-info/24008.htm
4. 3GPP TS 24.501, *NAS protocol for 5G System (5GS); Stage 3* (5G-GUTI procedures) — https://www.3gpp.org/ftp/Specs/html-info/24501.htm
5. 3GPP TS 23.502, *Procedures for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23502.htm

**Research context**

6. Cellular-privacy measurement literature on TMSI/GUTI reallocation, paging, and LTE subscriber linkage is reviewed with full, verified citations in Module 09 and Module 15. Prevalence claims are deployment-scoped there; none is asserted beyond studied deployments in this lesson.

---
