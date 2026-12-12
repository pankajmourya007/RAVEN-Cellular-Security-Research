# Lesson 02: UMTS AKA and Mutual Authentication

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Describe UMTS AKA's mutual-authentication construction conceptually: challenge/expected-response material (quintuplets), network-token verification inside the USIM, sequence-number freshness, and resynchronisation handling at property level.
2. Explain derived key outputs (cipher/integrity key classes) and their separation roles (confidentiality vs. integrity), without constructions.
3. State which GSM absences UMTS eliminates (network proof, integrity absence, context binding) and which persist (pre-AKA presentation conditions, broadcast trust).
4. Analyse quintuplet logistics and failure handling (token mismatch, sequence desynchronisation, serving-node refusal options) as security properties.
5. Map UMTS mechanisms to false-cell ceilings: why (iv) is blocked while conditional (ii) survives, and how fallback composition reopens legacy walks.
6. Grade UMTS claims precisely (specified mutual authentication vs. deployment-conditioned presentation exposure).

## 2. Introduction

UMTS AKA is the hinge of modern cellular authentication. It keeps the SIM-proves-possession skeleton but adds the missing reciprocity: the network must prove, with home-generated material verifiable inside the USIM, that it is entitled to authenticate this subscriber. Sequence state adds freshness; derived integrity keys add tamper evidence to radio signalling for the first time.

Everything since — EPS-AKA refinement, 5G home confirmation — is evolution of this construction. Its limits are equally instructive: mutual authentication protects the *exchange*, not the *presentation* that precedes it (Module 01), which is why conditional identity exposure survived into LTE and required SUCI in 5G.

## 3. Technical Background

### 3.1 Actors, secrets, and material (conceptual)

- **Long-term key K:** USIM + home AuC custody (successor role to Ki; Module 02 Lesson 01).
- **Authentication quintuplet:** home-generated bundle per run containing (conceptual roles): challenge value, expected response, cipher key material, integrity key material, and a network authentication token binding challenge freshness/identity to home generation. Delivery: AuC/HLR → serving node (VLR/SGSN/RNC-path via core) in batches — logistics analogous to triplets but with verifiable network proof added.
- **Sequence number (SQN):** home-maintained evolving state preventing replay of old authentication material; USIM tracks expected window/concealment structure (concealed SQN forms are a specification detail referenced at role level only).

### 3.2 Mutual verification (the new wall)

Conceptual flow: network presents challenge + token → USIM verifies token against K-derived expectations and SQN freshness → only on success computes response and session keys. Token failure or freshness failure causes USIM-side rejection/resynchronisation signalling rather than response disclosure — the subscriber module *refuses* unauthorised networks before proving itself. This inversion (prove-to-me-first) is the architectural core of the reform and the direct ancestor of the P4 wall in Module 03.

### 3.3 Key separation: ciphering vs. integrity

Successful AKA yields distinct material classes:

- **Cipher keys** — confidentiality for radio bearers (user/signalling encryption per regime configuration; algorithm requirements lineage in TS 33.105).
- **Integrity keys** — per-message authentication for (initially) radio-resource signalling, the first cellular integrity protection. Integrity failure handling (drop/reject semantics) is a security property audited in Lessons 05–06.

Separation matters analytically: confidentiality without integrity (GSM) permits undetectable manipulation; UMTS binds manipulation detection into the access stratum from the first integrity-bearing release — while noting RRC-vs-NAS scope evolution completed in LTE (Lesson 03).

### 3.4 Resynchronisation and failure semantics (property level)

SQN desynchronisation (node changes, batch ageing, failures) triggers a resync procedure: USIM signals its view of expected sequence state (concealed forms) so home can realign. Security reading: resync is availability-critical (false desync storms deny service) and privacy-sensitive (state signalling must not become a tracking oracle — concealment design exists for this reason). Repeated token/freshness failures are telemetry-grade signals (Lesson 05 formalises handling options including serving-node refusal to proceed).

## 4. Architecture and Internal Working

### 4.1 Authentication run (conceptual sequence)

1. Serving node obtains quintuplet(s) from home (batch logistics, §4.3) and presents challenge + token to the UE via the camped cell.
2. USIM verifies token + SQN freshness in-module. **Failure ⇒ no response computed** (resync signalling per §3.4 instead).
3. On verification success, USIM computes expected response + cipher/integrity key material; ME returns response.
4. Serving node verifies response; on match, security contexts activate (ciphering/integrity per configuration) and session proceeds under temporary-identity handling (Module 02 Lesson 03).

False-cell consequence: an unanchored cell reaches step 2's gate with nothing verifiable to present. GSM's open corridor (Lesson 01) is walled here — the precise sense in which Module 03's (iv) is *blocked*, not merely unachieved.

### 4.2 What mutual verification does not cover

- **Broadcast/selection (P0–P1):** unchanged premise (T-1). Camping on false claims remains possible; verification fires only at P4.
- **Presentation (P3):** IMSI involvement conditions persist where temporary validity fails (specified circumstances). Mutual AKA afterwards proves the *genuine* network to the UE — it cannot retract identity already presented to a camper. Phase ordering (Lesson 04) is the analytic guard against crediting AKA with presentation protection.
- **Fallback episodes:** GSM interworking re-enters one-way regime per episode (composition, §4.4).

### 4.3 Quintuplet logistics and custody

Batches generated at home AuC, delivered to serving nodes, consumed per run, with SQN windows tracked home-side. Custody parallels GSM triplets (serving-node storage exposure) with upgraded contents: leaked unused quintuplets still cannot forge USIM token acceptance without K — but batch theft enables prepared replay/verification-oracle preparations ≤ SQN-window discipline, and denial via exhaustion. Lesson 05 compares vector-handling generations (triplet → quintuplet → EPS/5G vectors with home confirmation).

### 4.4 Interworking with GSM (composition surface)

UMTS/GSM inter-system mobility and CS fallback reintroduce GSM authentication/ciphering for affected episodes (Module 01 Lesson 07; CSFB lineage TS 23.272 for EPS-era voice — UMTS-era interworking analogous). Security reading: mutual-verification guarantees are *per-regime-episode*; a subscription protected at P4-UMTS is unprotected at P4-GSM during fallback. Path-set auditing (admission/steering) is therefore part of AKA assurance, not an optional extra.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
    participant UE as UE + USIM
    participant SERV as Serving node
    participant HOME as Home AuC/HLR
    HOME-->>SERV: Quintuplet batch (challenge, token, keys, expected resp.)
    SERV->>UE: Challenge + network token (via camped cell)
    UE->>UE: Verify token + SQN freshness in-module
    alt Verification succeeds
        UE-->>SERV: Response (+ derives CK/IK-class keys)
        SERV->>SERV: Verify response; activate security contexts
        Note over UE,SERV: Mutual proof complete;<br/>integrity now available (RRC)
    else Verification / freshness fails
        UE-->>SERV: Reject / resync signalling (no response)
        Note over UE,SERV: False cell stops here (P4 wall);<br/>no possession proof disclosed
    end
```

*Figure 1 — UMTS AKA conceptual flow. The in-module verification gate (absent in GSM Figure 1 of Lesson 01) is the reform.*

```mermaid
flowchart LR
    GSM["GSM<br/>one-way, no integrity<br/>triplets"] --> UM["UMTS AKA<br/>mutual + SQN + IK/CK<br/>quintuplets"]
    UM --> EPS["EPS-AKA (Lesson 03)<br/>NAS/AS split contexts"]
    EPS --> F5["5G AKA (Lesson 04)<br/>home-confirmed"]
    NOTE["Presentation (P3) unchanged<br/>until SUCI (5G SA)"]
    UM ~~~ NOTE
```

*Figure 2 — AKA lineage. Directionality fixed at UMTS; presentation protection arrives two generations later.*

## 6. Cellular Technologies Involved

- **UMTS RAN/core:** NodeB/RNC access with RRC integrity termination at RNC (Lesson 03 Module 01); MSC/VLR + SGSN serving consuming quintuplets; HLR/AuC home.
- **USIM application:** token verification + key derivation in-module (TS 31.102); SIM-application modules cannot execute mutual verification (application-selection path dependency, Module 02 Lesson 01).
- **GERAN interworking:** GSM↔UMTS mobility/fallback compositions (§4.4).
- **Algorithm requirements:** TS 33.105 (*Cryptographic algorithm requirements*) lineage for cipher/integrity algorithm classes (property-level here; prohibited/legacy handling analogous to Lesson 01).

## 7. Protocols and Interfaces

| Interface/procedure | Security content (research level) | Boundary |
| --- | --- | --- |
| Uu AKA exchange | Token verification gate; response; key activation inputs | TB-1 |
| RRC security activation | Integrity/ciphering contexts applied (RNC-terminated AS) | TB-1 (keys via TB-3) |
| Iu / core serving paths | Quintuplet consumption, failure/resync handling | TB-3 |
| MAP AuC↔serving (incl. roaming) | Quintuplet batch delivery | TB-4/TB-5 |
| USIM-internal verification | Token/SQN checks (no wire protocol) | Module boundary |

Normative anchors: TS 33.102 (*3G security; Security architecture*), TS 33.105 (algorithm requirements), TS 31.102 (USIM), TS 24.008 family (procedure placement).

## 8. Authentication and Security Mechanisms

Property matrix vs. GSM (specified behaviour):

| Property | GSM | UMTS AKA |
| --- | --- | --- |
| UE→network proof | Yes | Yes |
| Network→UE proof | **No** | **Yes** (token verification in USIM) |
| Freshness | RAND discipline | SQN-window freshness (stateful) |
| Confidentiality | Optional, class-dependent | Configured ciphering with integrity keys alongside |
| Integrity | **None** | **Yes** (RRC integrity from activation) |
| Context binding | None | Improved (session keys bound to run; serving-context handling per spec) |
| Presentation protection | None | **Still none** (P3 conditions persist) |
| Home confirmation | No | No (serving verifies; 5G adds confirmation — Lesson 04) |

The table's last-but-one row is the lesson's caution: two generations of AKA excellence left Module 03's O-1 branch conditionally open.

## 9. Attack Surface Analysis

UMTS-AKA surfaces (research classes):

1. **UA-1 Residual presentation surface:** P3 IMSI conditions (T-2 legacy persistence) — false-cell conditional (ii); fallback-amplified (O-6).
2. **UA-2 Verification-bypass hunting (implementation):** USIM/ME token-verification defects (e.g., failure to enforce, resync misuse) — implementation-dependent, per-device/vendor evidence required; no constructions taught.
3. **UA-3 SQN/resync abuse surface:** desync induction and resync-oracle probing as *threat-model classes* (availability + linkage concerns); concealed-SQN design is the specification countermeasure; serving refusal policy is the operational one (Lesson 05).
4. **UA-4 Quintuplet-custody surface:** batch storage/delivery (TB-4/TB-5) — prepared-replay/exhaustion classes bounded by SQN windows and token binding (Lesson 05).
5. **UA-5 Fallback reversion surface:** GSM episodes discarding mutual guarantees for their duration (§4.4).

## 10. Threat Model

- **Adversary B (unanchored false cell):** reaches P3 conditionally, P4 never (token gate). O-1 conditional on UA-1 conditions; O-4 unavailable (integrity + mutual verification); O-6 via UA-5 path composition. Sophistication inside R1/R2 does not raise ceilings (Module 03 Lesson 06).
- **Adversary A (passive):** harvests P3 presentations where conditions emit them + pre-activation signalling; post-activation integrity/ciphering bounds content/linkage classes per configuration.
- **Adversary F (device-side):** verification-enforcement defects (UA-2) are the F-lane form of AKA risk — device-class graded, never generation-universal.
- **Adversaries D/E (custody):** quintuplet batches + SQN state stores (UA-4); prepared-replay windows bounded by freshness design.
- **Defender assumptions:** USIM application selected (not GSM SIM) for mutual episodes; token enforcement conformant per device class; SQN/resync handling per specification with refusal discipline; fallback paths inventoried; quintuplet custody minimal/audited.

## 11. Documented Vulnerabilities and Research

- **Specification record:** mutual verification, SQN freshness, CK/IK separation, resync semantics — standardised (TS 33.102 architecture; TS 33.105 algorithm requirements). Grade: standardised.
- **Cryptanalysis/analysis literature:** AKA protocol analyses (freshness, privacy of resync signalling, serving-network impersonation resistance) in peer-reviewed venues through the 2000s–2010s, informing EPS/5G refinements (concealment improvements, home confirmation). Grade: experimentally/analytically demonstrated properties and limits; constructions not reproduced here.
- **Deployment findings:** interworking/fallback composition as the persistent practical surface (UA-5), repeatedly confirmed in downgrade-composition research (Module 05 record).
- **Implementation findings:** device/USIM conformance variance in verification enforcement reported per class in device-security research. Grade: implementation-dependent.
- **Negative record:** no consensus unanchored-(iv) demonstration against conformant UMTS AKA — the wall claim is specification-backed and research-corroborated.

## 12. Offensive Security Research Perspective

Analytical method (no constructions/procedures):

1. **Gate tracing:** from TS 33.102-family texts, state exactly which checks precede response computation (token, freshness) and which failures suppress disclosure.
2. **Phase honesty:** never credit AKA with P3 protection (presentation precedes verification); pair every mutual-AKA claim with its P3 row.
3. **Resync scrutiny:** evaluate resync signalling for oracle/linkage potential at property level (concealment existence, rate discipline, refusal options — Lesson 05).
4. **Composition audits:** enumerate interworking paths that exit mutual regime; grade per path (UA-5), including EPS-era CSFB lineage awareness.

## 13. Defensive Security Analysis

- **UA-1:** P3-condition minimisation (temporary validity, serving request restraint) + fallback-path closure; SUCI is the eventual specification fix (5G), interim configuration discipline until then.
- **UA-2:** device/USIM conformance procurement and update discipline; token-enforcement spot-verification artefacts in acceptance testing (vendor/lab executed, auditor-reviewed summaries).
- **UA-3:** resync-rate monitoring, desync-storm alerting distinct from fault baselines, serving refusal thresholds (Lesson 05), SQN-window hygiene at home.
- **UA-4:** quintuplet batch minimisation/expiry, delivery governance (TB-4/TB-5), consumption auditing.
- **UA-5:** interworking/admission inventory with per-episode regime labelling in telemetry; sunset progression for GSM columns.
- **Wall assurance:** configuration review confirming no interworking option weakens token enforcement or integrity activation where mutual regime is claimed.

## 14. Detection and Mitigation

- **Signals:** token-verification failure clusters (P4 terminations — also fault/provisioning-confounded, Lesson 05 attribution), resync-rate anomalies, quintuplet-exhaustion patterns, fallback-traversal volumes per population.
- **Limits:** conformant USIMs disclose no possession proof to false cells — absence of responses is expected behaviour, not telemetry failure. Detection value lies in *clustering* (many UEs, proximal cells, temporal bursts) correlated per Lesson 05 workflow.
- **Mitigation order:** fallback/path closure → P3 discipline → resync/custody assurance → device-conformance scope → corroborated detection.

## 15. Research Exercise

Using TS 33.102/TS 33.105 property statements and §8 matrix:

1. Complete a GSM→UMTS delta table (directionality, freshness basis, integrity, vector contents by role-name, custody notes) with citation families; flag the unchanged P3 row explicitly.
2. Failure-handling taxonomy (property level): token mismatch / SQN desync / response mismatch × USIM action × serving options × telemetry signature. No message detail.
3. Rewrite three claims graded: (a) "UMTS AKA prevents IMSI catchers"; (b) "mutual authentication encrypts identity presentation"; (c) "resync failures prove attack". Each: phase, row, missing condition.
4. Draft UA-5 path-audit questions for fictional Operator Fictional-01 (admission, steering, continuity mechanisms, per-episode labelling artefacts).

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic SUPI/IMSI `000000000000000`, illustrative only). No cryptographic values appear.

### Scenario A — Wall holds (fictional, compliant)

An unanchored false cell camps S-1001's device (P1). P3 conditions present temporary-incompatible bootstrap involvement *in the model*, then P4 presents unverifiable material: USIM token verification fails, no response computed, walk terminates; genuine network later serves the UE normally. **Report:** (i) observed premise; (ii) conditional-class evaluated per P3 audit; (iv) blocked by specification. **Lesson:** termination is success of the mechanism, not its absence.

### Scenario B — Desync storm differential (fictional)

Resync-rate spike in one fictional area: benign explanation found in serving-node quintuplet-batch ageing after maintenance (fictional); attack hypothesis stood down after batch-audit correlation. **Lesson:** UA-3 telemetry requires custody/operations correlation before security attribution (Lesson 05 handling).

### Scenario C — Fallback reversion (fictional estate)

Fictional fleet device falls back to GSM for a legacy service episode: mutual guarantees suspend for that episode; identity/session protections evaluated under Lesson 01 rows. Finding filed UA-5 with admission-policy owner. **Lesson:** AKA assurance is episodic per path.

### Scenario D — Claim repair (fictional review)

Draft: "Mutual AKA encrypts the IMSI, so false cells learn nothing." Correction: AKA protects the *exchange after* presentation; P3 conditions unchanged (SUCI arrives in 5G). Rewritten per §8 matrix. **Lesson:** phase ordering again.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| AKA (UMTS) | Authentication and Key Agreement: mutual verification + key derivation |
| AUTN-class token | Network authentication token bundle (challenge-bound, home-generated; role name only) |
| CK / IK | Cipher-key / integrity-key material classes derived per successful run |
| Quintuplet | Home-generated AKA bundle (challenge, token, expected response, CK/IK material roles) |
| Resynchronisation | SQN-realignment procedure on freshness failure (concealed-state signalling) |
| SQN | Sequence number state for replay/freshness enforcement |
| Verification gate | USIM-side check preceding any response computation (P4 wall) |

## 18. Technical Interview Questions

1. Walk the verification gate: what is checked, where, and what is withheld on failure?
2. CK vs. IK: which properties does each buy, and which GSM absence does IK repair?
3. SQN: freshness role, desync consequences, resync privacy design concern (one line each).
4. "Mutual AKA prevents IMSI catchers": decompose by phase — which achievement dies, which survives conditionally?
5. Quintuplet custody vs. triplet custody: what improves, what cost remains?
6. Fallback episode analysis: which §8 rows revert to Lesson 01 values, for how long, owned by whom?
7. Why does home confirmation (5G) still add value beyond UMTS serving-side verification?

## 19. Knowledge Assessment

**Short answers:**

1. Which TS specifies UMTS security architecture and algorithm requirements?
2. What precedes response computation inside the USIM in UMTS AKA?
3. Name the two derived key classes and their properties.
4. Which P-phase does mutual AKA fail to protect, and which reform later addresses it?

**Applied:**

5. Grade claims: (a) conformant UMTS false-cell (iv) attempt terminates at gate; (b) P3 bootstrap involvement still possible conditionally; (c) GSM fallback episode reverts to one-way properties.
6. Draft the UA-3 resync-telemetry paragraph for fictional Operator Fictional-01 (signals, confounders, correlation artefacts).

**Answer-key outline:** (1) TS 33.102; TS 33.105. (2) Token verification + SQN freshness. (3) CK confidentiality; IK integrity (RRC). (4) P3 presentation; SUCI (5G SA). (5) (a) Standardised wall; (b) standardised condition, deployment-graded frequency; (c) correct episodic reversion (Lesson 01 rows). (6) Rate/cluster signals + batch/maintenance correlation + refusal-policy artefacts, graded per Lesson 05.

## 20. Summary

UMTS AKA installs reciprocity: home-generated tokens verified inside the USIM before any possession proof is computed, SQN freshness against replay, and separated cipher/integrity keys ending GSM's manipulation blindness. Quintuplet custody improves on triplets without abolishing batch-governance duties. The reform's boundary is equally clear: pre-AKA presentation conditions persist, and fallback episodes suspend mutual guarantees — the two threads LTE inherited and 5G finally addressed (concealment + home confirmation). Lesson 03 now examines EPS-AKA's context split (NAS vs. AS) and refined vector handling.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 33.102, *3G security; Security architecture* (UMTS AKA architecture) — https://www.3gpp.org/ftp/Specs/html-info/33102.htm
2. 3GPP TS 33.105, *3G Security; Cryptographic algorithm requirements* (Release 1999 onward) — https://www.3gpp.org/ftp/Specs/html-info/33105.htm
3. 3GPP TS 31.102, *Characteristics of the USIM application* (in-module verification locus) — https://www.3gpp.org/ftp/Specs/html-info/31102.htm
4. 3GPP TS 24.008, *Mobile radio interface Layer 3 specification; Stage 3* (procedure placement) — https://www.3gpp.org/ftp/Specs/html-info/24008.htm

**Research context**

5. AKA protocol analyses (freshness, resync privacy, impersonation resistance), downgrade-composition studies, and device-conformance records are reviewed with full, verified citations in Modules 05, 08, and 15. This lesson asserts properties and classes only — no constructions or parameters.

---
