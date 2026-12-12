# Lesson 05: Legitimate vs. Rogue Base Stations

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Compare legitimate and rogue base stations across anchoring, broadcast identity, initial-access handling, AKA capability, security contexts, mobility, core records, operations/governance, and radio-environment consistency.
2. Explain why radio appearance alone cannot attribute legitimacy, and why core-record correlation is the decisive attribution step.
3. State the legitimate sources of rogue-like observations (temporary/event cells, optimisation, refarming, indoor systems, faults) and the exclusion workflow for each.
4. Apply a structured attribution checklist to synthetic incidents and state confidence with confounders.
5. Distinguish rogue base stations from compromised legitimate base stations (Adversary B vs. C) in evidence and response.

## 2. Introduction

Incident work in this field fails in a characteristic way: an anomalous cell is observed, declared rogue on radio evidence alone, and the declaration collapses under the first benign explanation (a new site, a temporary event cell, a refarming change). Conversely, genuine false cells hide behind the same ambiguity. Both errors stem from attributing legitimacy at the wrong layer.

Lesson 03 established that legitimacy is an *anchoring* property residing in TB-3/TB-4 relationships invisible to radio observation. This lesson turns that insight into an attribution instrument: a side-by-side comparison of legitimate and rogue base stations, the observable evidence each property generates, and the correlation workflow that converts observations into graded findings. Detection methodology proper is Module 10; forensic handling is Module 11. This lesson supplies the comparison those modules presuppose.

## 3. Technical Background

### 3.1 Legitimacy is a relation, not a radio property

A base station is legitimate *for an operator* when it is provisioned in planning data, anchored to the serving core over protected transport, issued security contexts by the core, bound into mobility/handover relations with peers, and operated under change control. None of these properties alters how the cell looks on a spectrum display in any reliable one-to-one way: broadcast claims are cheap to assert (R1), and legitimate broadcasts change frequently under optimisation.

Consequently attribution is asymmetric:

- **Radio observation can raise suspicion** (plan inconsistency, duplicate identity geography, procedural anomalies).
- **Only core-side correlation can confirm or clear** (presence/absence of associations, contexts, registrations, peer relations for the claimed cell identity in the event window).

Professional reports therefore structure every rogue-base-station conclusion as: radio observation → plan corroboration → core correlation → confounder exclusion → graded attribution. Skipping steps produces the folklore detection claims Module 10 exists to retire.

### 3.2 The compromised-legitimate third category

Investigations meet three cases, routinely confused:

1. **Legitimate cell, normal operation** (including rapid legitimate change).
2. **Rogue/false cell (Adversary B):** no anchoring; TB-1 only; core-record absence for claimed identity.
3. **Compromised legitimate cell (Adversary C):** real anchoring and planning identity, malicious control inside RAN/transport/O&M. Core records *exist* and may look superficially normal while signalling is manipulated.

Evidence patterns differ categorically: case 2 shows radio presence without core presence; case 3 shows core presence with behavioural anomalies. Response owners differ (radio-edge investigation vs. infrastructure incident response). Every incident file must state which case is hypothesised and what evidence would falsify it.

## 4. Architecture and Internal Working

### 4.1 Master comparison table (normative)

| Dimension | Legitimate base station | Rogue/false base station | Attribution evidence |
| --- | --- | --- | --- |
| Core anchoring | S1/NG association to MME/AMF over protected transport; redundant links | None (standalone) — relay variants remain unanchored in credential terms | Association/core logs for claimed cell ID in window |
| Planning identity | In operator plan: PLMN/TAC(or LA/RA)/cell ID, coordinates, parameters versioned | Claims asserted without plan entry (may duplicate real identities) | Plan-database diff (authoritative, current) |
| Broadcast content | Operator-configured; changes via change control | Self-asserted; may mimic plan values | Broadcast capture vs. plan expected values |
| Initial-access handling | Relays NAS to core; identity procedures governed by serving policy | Handles pre-AKA opening locally only (R2) | Serving-core request/registration telemetry |
| AKA participation | Receives core-issued contexts; UE↔core AKA completes through it | Cannot complete mutual AKA; no vectors/contexts | AKA success/failure records by cell |
| Security contexts | NAS/AS/RRC contexts issued and enforced | None genuine; legacy GSM compositions excepted | Security-activation records |
| Mobility relations | Xn/X2/Iur handover participation; neighbour relations configured | Isolated; no peer relations (handover into it is UE-reselection only) | Handover/core mobility records |
| Paging/service reachability | Paged normally; services complete | Cannot page via core; sessions die at P4 (mutual regimes) | Paging/service completion records |
| Operations | O&M, alarms, software lifecycle, physical security, audits | None (no operator presence) | O&M inventory; site inspection under authority |
| Timing/synchronisation | Operator timing distribution (often GNSS-disciplined) | Self-generated clocks possible in principle (observation-grade only) | Timing anomalies — weak indicator alone |
| RF footprint | Planned power/pattern, licensed spectrum use | Whatever the device produces; may be anomalous or deliberately unremarkable | Drive/walk measurement vs. plan predictions (corroboration-grade) |
| Lifetime/process | Persistent asset with change history | Ephemeral or concealed presence; no change process | Persistence + change-record absence |

*Table 1 — Legitimate vs. rogue comparison. No single row is decisive alone; anchoring + plan + records rows jointly decide.*

### 4.2 Observable-by-layer matrix

- **Radio layer observes:** claimed PLMN/area/cell identity, broadcast parameters, signal characteristics, camping/reselection behaviour, RAT presented. Evidentiary weight: suspicion-raising only.
- **UE/device layer adds:** modem logs (cell evaluations, registration attempts/failures, RAT transitions). Weight: corroborating behaviour evidence (confounded by device variance; Module 10).
- **RAN/core layer decides:** associations, contexts, registrations, paging, handovers, O&M state for the claimed identity. Weight: attribution-decisive (presence proves anchoring; timed absence across independent logs strongly supports rogue hypothesis — with logging-completeness caveats, Module 11).
- **Governance layer confirms:** planning history, change records, temporary-cell authorisations, site inventories. Weight: confounder exclusion.

### 4.3 Relay variants in comparative terms

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph LEG["Legitimate cell (anchored)"]
        direction TB
        LB["Base station<br/>in plan, broadcast per config"]
        LC["Core association<br/>contexts issued, records exist"]
        LB --> LC
    end
    subgraph ROG["Rogue cell (unanchored)"]
        direction TB
        RB["False cell<br/>broadcast claims asserted"]
        RN["No association<br/>no contexts, no records"]
        RB --> RN
    end
    UE["UE"]
    OBS["Observer (radio)"]
    CORE["Core records / plan"]
    LEG ~~~ ROG
    UE -->|"camps"| LB
    UE -.->|"may camp"| RB
    OBS -->|"sees claims only"| LB
    OBS -->|"sees claims only"| RB
    CORE -->|"decisive correlation"| LC
    CORE -->|"timed absence"| RN
```

*Figure 1 — Attribution asymmetry. Radio observation touches both cell types symmetrically; only core correlation separates them.*

```mermaid
flowchart TD
    ANOM["Radio anomaly observed<br/>(plan mismatch / behaviour)"]
    PLAN{"In authoritative plan<br/>or authorised-temporary list?"}
    LOGS{"Core associations/records<br/>for claimed identity<br/>in event window?"}
    CONF{"Benign confounders<br/>excluded? (optimisation,<br/>faults, device variance)"}
    ROGUE["Graded finding:<br/>rogue-base-station attribution<br/>(confidence stated)"]
    LEGIT["Legitimate explanation<br/>filed with evidence"]
    COMP["Consider Adversary C<br/>(compromised legitimate)<br/>if records exist + behaviour anomalous"]
    ANOM --> PLAN
    PLAN -->|"yes"| LEGIT
    PLAN -->|"no"| LOGS
    LOGS -->|"records exist"| COMP
    LOGS -->|"timed absence"| CONF
    CONF -->|"excluded"| ROGUE
    CONF -->|"unresolved"| ANOM
```

*Figure 2 — Attribution workflow (course standard; methodology depth in Modules 10–11).*

## 6. Cellular Technologies Involved

- **Planning systems:** radio-plan databases (cell identities, parameters, geographic data) as the authoritative comparator — currency is a security property (Module 10).
- **RAN/core interfaces:** S1 (S1AP, TS 36.413), NG/N2 (NGAP, TS 38.413), X2/Xn peer relations — record sources for anchoring evidence (Module 01 Lesson 05).
- **Idle/registration procedures:** TS 36.304/TS 38.304 (camping), TS 24.301/TS 24.501 (registration/identity branches) — behaviour-evidence semantics (Module 03 Lesson 04 phases).
- **Spectrum/licensing regime:** legitimate cells operate under operator licences/assignments; rogue transmissions are regulatory violations in most jurisdictions (legal handling: Module 11/12 boundaries; no enforcement procedures taught).

## 7. Protocols and Interfaces

Comparison-relevant interfaces (research level):

| Interface family | Legitimate presence | Rogue-side artefact class |
| --- | --- | --- |
| S1-MME / N2 (S1AP/NGAP) | Associations, context setup, paging | Absence in event window |
| S1-U / N3 + SGW/UPF paths | Bearer/tunnel records | Absence (standalone); possible relay-shaped artefacts (variant-graded) |
| X2/Xn | Handover preparation records | Absence |
| NAS idle/registration (24.301/24.501) | Completed registrations via serving core | Failed/terminated attempts (UE-side logs; core sees nothing) |
| O&M/management | Alarms, configuration, software inventory | No operator artefacts |

## 8. Authentication and Security Mechanisms

- **Legitimate:** mutual AKA completion through the cell with core-issued contexts; broadcast claims retrospectively validated by anchoring (the network *behind* the cell is proven by records, even though broadcast itself was never authenticated).
- **Rogue:** AKA boundary stops mutual-regime walks (Lesson 04 P4); no contexts; GSM legacy compositions excepted (one-way regime: legitimacy concept itself collapses at UE — every GSM camp is unproven to the UE, which is why path closure dominates GSM-era defence).
- **Attribution consequence:** successful AKA records naming a cell identity prove anchoring *for those episodes*; repeated P4 terminations with radio presence and core absence corroborate rogue hypotheses (subject to fault/provisioning confounders in either direction).

Relay-concept architectures (Lesson 03 §3.3) remain rogue-side rows on anchoring/credentials: no operator-issued contexts of their own, no home material, no genuine AKA completion capability in mutual regimes. Their distinguishing investigative feature is that some user-plane/session artefacts may appear more service-like than standalone terminations. Attribution logic is unchanged: core records show no legitimate association *issued to that cell identity by the operator*, and P3 presentation conditions (regime-determined) govern identity yield regardless of relaying.

## 9. Attack Surface Analysis

Comparison-derived surfaces:

1. **AT-1 Claim-mimicry surface:** rogue assertion of legitimate-looking broadcast identities (including duplication of real cell identities). Countered by plan+records correlation, not by radio inspection.
2. **AT-2 Absence-exploitation ambiguity:** logging gaps, plan staleness, and change backlogs create hiding space for genuine rogues and false suspicion for legitimate change. Countered by data-currency controls with security ownership.
3. **AT-3 Compromised-legitimate masking (Adversary C):** real anchoring used as cover. Countered by behaviour analytics on anchored nodes (Module 10 operator-side lane), disjoint from rogue workflow.
4. **AT-4 Evidence-fragmentation surface:** radio, UE, RAN, and core artefacts held by different parties (researcher, user, operator, regulator). Countered by pre-agreed correlation playbooks (Module 11).

## 10. Threat Model

- **Adversary B (rogue operator):** optimises claim plausibility (AT-1) within campable environments; cannot manufacture anchoring records. Defender advantage: core correlation is authoritative and adversary-invisible (records absence cannot be forged by radio behaviour).
- **Adversary C (compromised legitimate):** inherits anchoring/plan legitimacy; detection shifts to behaviour analytics and platform forensics. Misclassification B↔C misdirects response (radio hunt vs. infrastructure IR) — Figure 2's records-exist branch exists precisely to force the fork.
- **Benign-change confounder class:** authorised temporary cells (events, disaster recovery, testing), optimisation/refarming churn, indoor/small-cell onboarding, neighbour-operator sharing presentations. Managed via Figure 2 plan/authorisation branches with current data.
- **Assumptions under test:** plan database current and complete (including temporary authorisations); core logging complete for associations/contexts in window; timestamps synchronised across evidence holders (Module 11).

## 11. Documented Vulnerabilities and Research

- **Laboratory false-cell studies** demonstrate rogue-side rows (no anchoring possible by construction; P4 termination) under controlled conditions. Grade: experimentally demonstrated (lab).
- **Field detection literature** publishes multi-indicator observation methods with false-positive accounting against legitimate-change confounders — repeatedly finding single-indicator attribution unreliable. Grade: experimentally demonstrated methods; per-incident findings deployment-graded (Module 10/15).
- **Documented incident reporting** (regulator advisories, operator disclosures, court records in various jurisdictions) attests rogue-cell events as a class, with attribution established through the correlation pattern of §4.2 rather than radio evidence alone. Grade: documented class; details per record (Module 15).
- **Compromised-BTS incident class** is separately documented in infrastructure-security reporting (illicit legitimate-cell equipment/operation cases vary by jurisdiction and are not asserted specifically here). Grade: documented class, lane C.

## 12. Offensive Security Research Perspective

Defensive lesson: attribution research attacks the *evidence*, not the device. Research-grade questions:

1. Which rows of Table 1 are observable from the investigator's vantage, and which require operator/regulator artefacts? (Plan the correlation before claiming.)
2. What is the logging-completeness argument for any "absence" claim (which systems, which window, which retention)?
3. Which benign-change processes could produce the full observation set, and what artefacts exclude each?
4. B vs. C fork: what evidence would move the case between branches?

No rogue-operation procedure is described or implied by the comparison.

## 13. Defensive Security Analysis

- **A-1 Authoritative presentment:** planning database + temporary-authorisation register maintained as security-relevant data with change control and currency SLAs.
- **A-2 Log completeness for attribution-critical records:** associations, context setups, AKA outcomes by cell, paging, handovers — retained and time-synchronised for incident windows (Module 11 handling).
- **A-3 Pre-agreed playbooks:** operator/researcher/regulator correlation steps, evidence formats, and confidence language (Figure 2) agreed before incidents.
- **A-4 Behaviour analytics for the C-lane:** anchored-node anomaly detection kept organisationally separate from rogue-cell workflow to prevent fork errors.
- **A-5 Public-claim hygiene:** external communications use decomposed, graded language (Module 03 Lesson 01); single-indicator public accusations avoided.

## 14. Detection and Mitigation

- **Detection (summary):** radio-layer suspicion (Module 10 indicators) → plan diff → core correlation → confounder exclusion → graded attribution (Figure 2). Each arrow is a documented step with artefacts; confidence accrues per completed step.
- **Mitigation (by case):** rogue-confirmed → regulatory/operator response frameworks (Module 11/12 boundaries; site/process actions under authority), plus P3/path remediation so recurrence yields no permanent identity; compromised-legitimate → infrastructure incident response (patch, re-provision, transport/O&M review); legitimate-explained → plan-data fixes so the signal does not recur as noise.
- **False-positive cost accounting:** wrongful rogue declarations waste response capacity and damage credibility for genuine events; workflows record excluded-confounder lists to keep precision auditable.

## 15. Research Exercise

Using Table 1 and Figure 2 (synthetic artefacts only):

1. For six synthetic observations (plan-mismatched broadcast; duplicated cell-ID geography; AKA-failure cluster with core absence; full core records with signalling anomalies; temporary event cell with authorisation; post-refarming parameter churn), walk Figure 2 to a disposition with confidence and owner.
2. Build the evidence-request list for an operator correlation step: associations, contexts, AKA outcomes, paging, handovers, O&M — each with window/retention completeness question attached.
3. Rewrite two overclaims: "strong mystery signal proves rogue cell" and "core records exist, so no rogue activity is possible (therefore C-lane impossible)". State the correct fork logic each time.
4. Draft the one-paragraph attribution statement template (observation → plan → records → confounders → grade → case B/C fork) for fictional Operator Fictional-01 incidents.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI/SUPI `000000000000000`, illustrative only).

### Scenario A — Mystery cell resolved legitimate (fictional)

Observers report a plan-mismatched cell near a stadium district. Figure 2: plan diff shows the identity absent from the macro plan but present in the temporary-authorisation register for a weekend event cell (fictional); core associations exist throughout. Disposition: legitimate (temporary authorisation), confidence high; plan-currency process note filed. **Lesson:** the authorisation branch exists to be used before escalation.

### Scenario B — Attribution to rogue standard (fictional)

A cell claiming a real identity broadcasts from an implausible location (fictional geography), persists for hours, and UE logs show repeated P4 terminations. Plan diff: no such site. Core correlation: zero associations/contexts/AKA successes for the claimed identity in window, across both redundant log sources (completeness verified). Confounders excluded via change records and multi-observer data. Disposition: rogue-base-station attribution, moderate-high confidence, B-lane owner (regulatory/operator response framework; P3 path audit in parallel). **Lesson:** every Figure 2 arrow completed and documented.

### Scenario C — The fork that matters (fictional)

Signalling anomalies are traced to a planned, anchored eNodeB with full records. Initial draft declares "rogue base station". Correction via records-exist branch: Adversary C hypothesis (compromised legitimate node / O&M path); infrastructure IR engaged; radio hunt stood down. **Lesson:** B↔C misclassification is the costliest attribution error; records fork prevents it.

### Scenario D — Absence claim challenged (fictional review)

"No core records, therefore rogue" is returned when the window includes a known logging outage. Refiled as unresolved pending log-completeness restoration and radio-persistence evidence. **Lesson:** absence claims carry their completeness argument or they carry nothing.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Anchoring (decisive row) | Core association issuing contexts/records; separates cases B vs. legitimate |
| Attribution asymmetry | Radio raises suspicion; core correlation decides (§3.1) |
| B/C fork | Records-exist branch separating rogue (B) from compromised-legitimate (C) |
| Confounder exclusion | Documented elimination of benign-change explanations (Figure 2) |
| Logging completeness | Argument that searched records would exist if anchoring were real |
| Plan currency | Authoritative planning/temporary-authorisation data kept current as a security control |
| Timed absence | Verified non-existence of anchoring records in the event window |

## 18. Technical Interview Questions

1. Why can radio observation never, alone, attribute legitimacy? Which layer decides, and what are its failure modes?
2. Walk Figure 2 for a duplicated-cell-ID anomaly. At which branch could the case become Adversary C instead?
3. State the logging-completeness requirements behind any "no records ⇒ rogue" claim.
4. List five benign confounder processes and the artefact excluding each.
5. Relay variant vs. standalone: which Table 1 rows change, which attribution steps do not?
6. Why is plan-database currency a detection control rather than mere documentation hygiene?
7. Draft the one-paragraph attribution statement for Scenario B from memory structure (observation→plan→records→confounders→grade→fork).

## 19. Knowledge Assessment

**Short answers:**

1. Which single property most decisively separates legitimate from rogue cells?
2. In Figure 2, which branch leads to the Adversary C hypothesis?
3. Name two record families proving anchoring for an episode.
4. Why is a strong signal never proof of a rogue cell?

**Applied:**

5. Walk Exercise 1's six observations through Figure 2 (disposition + confidence + owner each).
6. A draft declares rogue status from plan mismatch alone, in a district with a known plan-update backlog. Write the reviewer correction.

**Answer-key outline:** (1) Core anchoring (association + issued contexts/records). (2) Records-exist branch. (3) Any two: S1/NG associations, AKA successes, paging/handover records by cell. (4) Legitimate cells also produce strong signals; strength is environment/plan data, not legitimacy. (5) Event cell→legitimate (authorisation); churn→legitimate (plan); records+anomalies→C-lane; mismatch/duplicate/failure-cluster→progressive Figure 2 steps with stated confidence. (6) Return ungraded: plan branch inconclusive under known staleness; require currency fix + records correlation + confounder list before attribution language.

## 20. Summary

Legitimate and rogue base stations differ decisively where radio cannot see: anchoring, issued contexts, mobility relations, and records. Radio observation raises graded suspicion through plan inconsistency and behaviour anomalies; authoritative plan data and complete core correlation decide attribution, with the records-exist fork separating rogue cells (B) from compromised legitimate infrastructure (C). Currency of plans and completeness of logs are detection prerequisites, not paperwork. Lesson 06 now formalises the adversary's side of this comparison — objectives, abstract prerequisites, and limitations — strictly at threat-model level.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.413, *S1 Application Protocol (S1AP)* (anchoring record semantics) — https://www.3gpp.org/ftp/Specs/html-info/36413.htm
2. 3GPP TS 38.413, *NG Application Protocol (NGAP)* — https://www.3gpp.org/ftp/Specs/html-info/38413.htm
3. 3GPP TS 36.304, *UE procedures in idle mode* — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
4. 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state* — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
5. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24301.htm
6. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

7. Field detection-method literature, laboratory false-cell studies, and documented rogue/compromised-cell incident classes are reviewed with full, verified citations in Modules 10, 11, and 15. Attribution standards here follow that record; no incident is asserted specifically.

---
