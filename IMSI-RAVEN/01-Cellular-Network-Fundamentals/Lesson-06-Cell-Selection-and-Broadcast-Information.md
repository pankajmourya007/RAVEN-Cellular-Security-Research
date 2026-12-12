# Lesson 06: Cell Selection, Reselection, and Broadcast Information

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define acceptable cell, suitable cell, camping, cell selection, and idle-mode reselection at architectural level for GSM, UMTS, LTE, and NR.
2. Explain the roles of broadcast/system information (PLMN identity, mobility-area identity, cell parameters, reselection priorities/offsets) in guiding UE cell choice before any authentication.
3. Describe, per generation, the discovery-to-camping sequence and where subscriber identity first enters the procedure.
4. Analyse why broadcast-guided selection is both operationally necessary and structurally exploitable in threat models, without conflating camping, identity elicitation, connection, and AKA completion.
5. State detection-relevant observations (broadcast-content anomalies, reselection-pattern anomalies) with their false-positive causes and confidence limits.

## 2. Introduction

A switched-off UE knows nothing. It wakes, scans spectrum, synchronises to candidate cells, reads their broadcast information, decides where to camp, and only then begins the registration procedures of Modules 02 and 04. That decision — made on unauthenticated broadcast data and radio measurements, before AKA can vouch for any network element — is the front door through which every false-cell threat model must pass.

Lesson 05 placed the air interface at trust boundary TB-1. This lesson examines the UE behaviour at TB-1: how cells are found, how broadcast information steers choice, and what a defender can and cannot infer from observing selection behaviour.

## 3. Technical Background

### 3.1 Discovery before identity

Cell discovery is a physical-layer and broadcast-layer process. The UE searches carriers, acquires synchronisation, and reads system information. At this stage:

- No subscriber identity has been transmitted.
- No AKA has run; the UE has no cryptographic basis to trust the cell's claimed operator identity.
- The UE applies standardised *selection* rules (suitable-cell criteria, priorities, measurements) that assume a benign radio environment populated by operator-configured cells.

The rules are deterministic given inputs. Research interest attaches to the inputs: broadcast parameters are operator-configured values, and in a threat model a false cell is precisely a source of attacker-chosen broadcast inputs. This lesson analyses that structure; it does not describe how to generate such inputs.

### 3.2 Key concepts

- **Acceptable cell:** a cell meeting minimum criteria (for example allowed PLMN and sufficient signal quality under specification rules) on which limited services may be possible. Election of an acceptable-but-not-suitable cell has emergency-service implications and must not be conflated with normal camping.
- **Suitable cell:** an acceptable cell that additionally satisfies normal-service criteria (including PLMN selection state and cell-barred/reserved conditions). Normal camping targets a suitable cell.
- **Camping:** the UE's idle-state attachment to a cell for monitoring (paging, system-information updates) without an RRC connection.
- **Cell selection:** the procedure by which the UE finds and camps on a suitable cell (initially, after switch-on, after coverage loss, or after reselection failure).
- **Cell reselection (idle mode):** while camped, the UE periodically measures and may re-decide its camping cell under handover-like rules executed autonomously by the UE — no network command is required for idle reselection. In NR, the RRC_INACTIVE state adds a light-weight suspended-connection variant with its own notify/resume area concepts (TS 38.304).
- **Priorities and offsets:** broadcast redistribution across frequencies/RATs (RAT = radio access technology). Neighbouring-frequency/RAT priorities and cell-specific offsets (hysteresis-style biases in the criteria) shape which cell wins comparisons. These parameters are legitimate network steering tools — and, in threat models, part of the broadcast input set an analyst must understand to grade claims.

## 4. Architecture and Internal Working

### 4.1 GSM (2G): BCCH-driven selection and LA-based reselection

**Discovery.** The UE searches for BCCH carriers, synchronises, and reads BCCH system information: PLMN identity, Location Area Code (LAC), cell identity and parameters, neighbour-cell lists, and control-channel organisation. C1/C2-style criteria combine received level/quality with reselection offsets and penalties; the detailed idle-mode procedures are specified in the GSM/GERAN idle-mode specifications (see Section 22 note on specification families).

**Camping and reselection.** The UE camps on the best cell per criteria within its Location Area handling; crossing into a new LA while camped triggers location updating at next contact — the procedure during which TMSI validity determines whether the IMSI may be requested. No network authentication has occurred at any point in selection.

**Security reading.** Selection depends entirely on broadcast claims plus measurements. In the GSM threat model, achievement (i) camping is therefore governed by broadcast plausibility and radio conditions; achievement (ii) elicitation additionally requires the specified identity-request conditions (Module 02). The steps remain distinct.

### 4.2 UMTS (3G): Uu broadcast, camping, and idle reselection

**Discovery.** The UE finds cells via synchronisation and reads broadcast information on the broadcast channel, obtaining PLMN identity, routing/location-area context, UTRAN mobility parameters, and inter-RAT neighbour information. Suitable-cell definition follows the UMTS idle-mode framework (acceptable PLMN, cell not barred, signal-quality criteria).

**Camping/reselection.** Idle reselection evaluates serving and neighbour cells (intra-frequency, inter-frequency, inter-RAT) under broadcast-configured priorities/offsets. Soft handover is a connected-mode concept and does not apply to idle camping decisions.

**Security reading.** Mutual AKA later authenticates the *exchange*, not the *selection*. A UE can therefore camp on a false UMTS cell (achievement i) while (ii)/(iv) remain separately conditioned on identity-request circumstances and AKA material the false cell does not possess.

### 4.3 LTE (4G): MIB/SIB1, S-criteria, and prioritised reselection

**Discovery.** The UE acquires the Master Information Block (MIB) and System Information Block type 1 (SIB1), which carry PLMN identity (including shared/operator-split configurations), Tracking Area Code (TAC), cell identity, and access barring-related configuration. Further SIBs provide neighbour/frequency priorities and reselection parameters. Idle procedures are specified in 3GPP TS 36.304, *UE procedures in idle mode*; RRC message structures in TS 36.331, *Radio Resource Control (RRC) protocol specification*.

**Suitable-cell logic (conceptual).** A cell must first be acceptable (meets minimum signal-quality reception conditions and is a permissible PLMN/cell), and suitable for normal service. Reselection compares serving-cell quality against neighbours under broadcast priorities across frequencies and RATs (with inter-RAT redirection/reselection toward 2G/3G where configured — the architectural root of fallback considerations in Lesson 07).

**Security reading.** LTE's published false-cell identity effects occur *after* camping, at the attach/identity-request step (Lessons 01/04). Reselection priority machinery is the steering mechanism a threat model must assume can be influenced by broadcast inputs; the *consequence* strength depends on generation-specific pre-AKA identity conditions, not on reselection alone.

### 4.4 NR (5G): SSB discovery, SIB1, idle/inactive reselection

**Discovery.** The UE detects Synchronisation Signal Blocks (SSB), reads the NR Master Information Block content and SIB1 (PLMN, TAC, cell identity in the NR Cell Identity (NCI) system, barring and reselection-configuration elements). Idle-mode and RRC_INACTIVE procedures are specified in 3GPP TS 38.304, *UE procedures in Idle mode and in RRC Inactive state*; message structures in TS 38.331.

**Camping/reselection.** The UE camps on a suitable NR cell or reselects under broadcast priorities (intra-NR and inter-RAT toward LTE and legacy RATs as configured). RRC_INACTIVE keeps a suspended context anchored at a last-serving gNodeB and a Registration Area (RA) notify area; resumption signalling differs from full registration and is treated in Module 06.

**Security reading.** In SA, post-camping registration identity is SUCI-concealed; camping achievement (i) therefore does not yield permanent-identity disclosure. In NSA, camping/anchoring follows LTE procedures over the EPC and LTE identity conditions apply. Inter-RAT reselection/redirection configuration (which RATs the UE will fall back to, under what priorities) is a first-class policy surface: it decides whether SA protections can be routed around by RAT transition (Lesson 07).

### 4.5 Broadcast/system information as an interface

Broadcast information is a one-way, unauthenticated (for selection-trust purposes), operator-configured data set:

- Identity layer: PLMN (MCC/MNC), TAC/LAC/RA context, cell identity.
- Steering layer: frequency/RAT lists, priorities, offsets/hysteresis values, measurement configuration.
- Access layer: barring indicators, emergency/access-control information, system-information schedules.

Its trustworthiness for *operation* is established (networks run on it); its trustworthiness for *adversary resistance* is not claimed by the specifications. Detection research therefore treats broadcast content as observable claims to be corroborated against operator planning data, not as ground truth (Module 10).

## 5. Architecture Diagram

```mermaid
flowchart TD
    ON["UE power-on / coverage loss"]
    SCAN["Scan carriers;<br/>synchronise to candidate cells"]
    READ["Read broadcast / system information<br/>PLMN, TAC/LAC/RA, cell ID, priorities"]
    ACC{"Acceptable cell?<br/>(quality + allowed PLMN)"}
    SUIT{"Suitable cell?<br/>(normal-service criteria)"}
    CAMP["Camp on cell<br/>(idle monitoring, paging)"]
    MEAS["Periodic idle measurements<br/>serving + neighbour cells"]
    RESEL{"Reselection criteria met?<br/>(priorities / offsets)"}
    REG["Registration / attach procedure<br/>identity handling per generation"]
    ON --> SCAN --> READ --> ACC
    ACC -->|"no"| SCAN
    ACC -->|"yes"| SUIT
    SUIT -->|"no: limited-service rules"| CAMP
    SUIT -->|"yes"| CAMP
    CAMP --> MEAS --> RESEL
    RESEL -->|"stay"| CAMP
    RESEL -->|"move"| CAMP
    CAMP -->|"service / mobility event"| REG
```

*Figure 1 — Discovery-to-camping logic (conceptual, all generations). Authentication appears only after camping, at registration; selection inputs are broadcast claims plus measurements.*

```mermaid
flowchart LR
    subgraph BC["Broadcast content (claims)"]
        ID["Identity: PLMN,<br/>TAC/LAC/RA, cell ID"]
        ST["Steering: frequencies/RATs,<br/>priorities, offsets"]
        AC["Access: barring,<br/>emergency info"]
    end
    subgraph UE["UE decision"],
        direction TB
        SEL["Suitable-cell evaluation"]
        CAMP2["Camping cell"]
    end
    BC --> SEL --> CAMP2
    MEASX["Radio measurements<br/>(environment)"] --> SEL
    CAMP2 -->|"next procedures"| REGX["Registration / AKA<br/>(generation-specific)"]
```

*Figure 2 — Selection inputs. The analyst's detection problem is corroborating BC claims against operator truth; the threat-model problem is that achievement (i) needs only these inputs.*

## 6. Cellular Technologies Involved

- **GSM:** BCCH carriers; C1/C2 selection/reselection criteria; LA granularity; neighbour lists on BCCH.
- **UMTS:** broadcast channel system information; idle reselection intra/inter-frequency and inter-RAT; RA/LA contexts by domain.
- **LTE:** MIB/SIB1 discovery; SIB-configured neighbour frequencies/RATs, priorities, offsets; TA granularity; idle reselection in TS 36.304.
- **NR:** SSB discovery; SIB1 with NCI/TAC; idle and RRC_INACTIVE reselection (TS 38.304); Registration Area; inter-RAT (LTE/E-UTRA, legacy) fall-back steering as configured.
- **Cross-RAT:** multi-mode UE re-evaluate RATs under PLMN selection rules (TS 23.122 family, Module 01 Lesson 07 next). Selection is therefore a *policy-shaped* process: which RATs/frequencies the UE will consider, in what priority, with what thresholds, is jointly determined by specifications, broadcast configuration, USIM/operator policy, and modem implementation.

## 7. Protocols and Interfaces

- **Air interface (Um/Uu, TB-1):** synchronisation + broadcast channels carrying MIB/SIBs (LTE/NR), BCCH information (GSM), broadcast-channel information (UMTS). One-way, pre-authentication.
- **RRC (TS 36.331 LTE; TS 38.331 NR):** specifies broadcast message structures (system-information blocks) whose *contents* an analyst can validate for internal consistency against operator planning data.
- **Idle-mode specifications (TS 36.304 LTE; TS 38.304 NR):** normative selection/reselection procedures, suitable/acceptable criteria, and priority evaluation — the primary citation for any claim about UE camping behaviour.
- **NAS boundary:** selection ends where registration begins. NAS specifications (for LTE, TS 24.301 family; for 5GS, TS 24.501 verified in Lesson 04) govern what identity is presented once camped. Module 02/06 treat that boundary.

No protocol in this section authenticates broadcast content to the UE for selection purposes. Integrity protections in later RRC/NAS procedures protect *connected/registered* signalling, not the discovery premise.

## 8. Authentication and Security Mechanisms

- **Pre-selection authentication:** none, by design. The UE cannot authenticate a cell before AKA exists, and AKA authenticates home-derived material, not broadcast claims.
- **Post-camping authentication:** generation-specific (Lesson 04). GSM: one-way. UMTS/LTE: mutual AKA. 5G SA: mutual 5G AKA plus SUCI concealment of the presented identity.
- **Consequence for analysis:** "The UE camped on cell X" never implies "the network proved it was X's operator" and never implies "identity was disclosed". Each requires its own generation- and condition-specific evidence (achievements i–iv, Lesson 03).
- **Emergency/limited service:** acceptable-cell camping for emergency calls intentionally permits service attempts without normal suitability/subscription checks. Detection and threat analysis must not misread emergency-camping behaviour as normal-service compromise (and vice versa).

## 9. Attack Surface Analysis

TB-1 selection surface, decomposed:

1. **Broadcast-claim influence (threat-model level):** priorities, offsets, PLMN presentation, and neighbour steering are configuration inputs. A false cell, in the threat model, supplies attacker-chosen values of these inputs. This lesson states the structural fact only; no parameter values, thresholds, or inducement methods are given.
2. **Measurement influence:** radio conditions are part of selection input. Analysts must therefore expect environment-dependence: the same broadcast claim has different effect in different radio environments, and benign events (new sites, temporary cells, indoor systems, optimisation changes) produce overlapping observations.
3. **Inter-RAT steering:** configured priorities can move UEs between generations with radically different identity procedures (for example SA→LTE or LTE→GSM fallback paths). This is the selection-layer half of downgrade threat models (Lesson 07; Module 05).
4. **Passive harvesting without camping:** in generations/procedures where identities are transmitted in cleartext during pre-AKA exchanges, a passive observer needs no camping achievement at all. Selection analysis must never be used to dismiss the passive class (Lesson 01).

Defensive reading: the surface is *managed* by legitimate configuration (correct priorities, minimal unnecessary fallback steering, consistent operator planning data for corroboration) and *monitored* by broadcast-content auditing — not eliminated at the selection layer itself, because discovery must precede authentication.

## 10. Threat Model

Selection-layer instantiation of the course model:

- **Asset:** control over the UE's camping decision, insofar as it enables subsequent pre-AKA interactions; secondarily, the integrity of operator planning data used for detection corroboration.
- **Adversary B (false cell):** must first achieve camping (i). The course grants, for threat-model purposes, that suitable-cell criteria evaluate claims plus measurements; it does not specify how any actor influences either. Whether (i) yields (ii) elicitation depends entirely on generation/procedure (GSM: specified conditions + no network authentication; LTE: initial-attach conditions despite mutual AKA; 5G SA: SUCI blocks cleartext permanent identity).
- **Adversary A (passive):** needs no (i); relevant where cleartext procedures exist and defeated at the identity layer (SUCI/temporary-identity discipline), not the selection layer.
- **Benign confounders (mandatory in every model):** authorised temporary/event cells, new-site turn-up, indoor/small-cell systems, network optimisation and refarming, emergency cells, roaming PLMN presentation, measurement variation. A selection anomaly without confounder exclusion is an observation, not a finding.
- **Assumptions under test:** broadcast configuration matches operator plan; UE modem implements selection/conformance correctly; fallback steering matches admission policy; planning data available to defenders is current.

## 11. Documented Vulnerabilities and Research

- **Selection on unauthenticated broadcast:** standardised behaviour in all generations studied. Grade: standardised. It is a *design premise* (discovery precedes authentication), exploitable only in composition with generation-specific pre-AKA conditions — the composition is the research finding, not the premise alone.
- **GSM composition:** one-way authentication + cleartext IMSI conditions + optional ciphering → camping and elicitation achievements demonstrated in published research. Grade: standardised + experimentally demonstrated.
- **LTE composition:** prioritised reselection + initial-attach identity conditions → false-cell elicitation demonstrated under laboratory conditions (Module 15, Lesson 03). Grade: standardised conditions + experimentally demonstrated (lab); prevalence implementation-dependent.
- **5G SA composition:** SUCI breaks the elicitation step as specified. Residual research: fallback steering to LTE/GSM (selection-layer policy), provisioning defects, temporary-identity linkability (Modules 08/14). Grade: standardised capability; residuals implementation-dependent.
- **Detection research:** broadcast-parameter and reselection-pattern observation methods are published with explicit false-positive analyses (Module 10). No single selection observation is accepted in this course as proof of a rogue base station.

## 12. Offensive Security Research Perspective

Analytical only. The selection-layer research method:

1. From TS 36.304 / TS 38.304 (and GSM/UMTS idle-mode specifications), extract the exact suitable-cell and reselection criteria, then list every broadcast-supplied input those criteria consume.
2. For each input, ask: who configures it legitimately, what corroborating operator data exists, and what is the defensive audit that would detect inconsistency? (This framing produces controls, not procedures.)
3. Decompose outcomes into achievements (i)–(iv) and refuse to let (i) subsidise (ii) or (iv) claims.
4. Model inter-RAT steering explicitly: which RAT transitions does configuration permit, and which identity regime applies after each transition? Grade the resulting exposure per generation path (Lesson 07).

## 13. Defensive Security Analysis

- **Configuration hygiene:** broadcast priorities/offsets and neighbour configurations reviewed against radio-plan intent; unnecessary legacy-RAT steering removed where admission policy so decides; PLMN presentation (including shared-RAN configurations) documented for detector corroboration.
- **Planning-data integrity:** a current, authoritative cell/broadcast database is a security control — it converts broadcast observation into corroborated detection (Module 10). Stale planning data manufactures false positives and hides true anomalies.
- **Serving-core identity restraint:** minimise the value of achieving (i) by ensuring that, post-camping, permanent identity is requested only under the narrowest specified conditions and temporary identities are disciplined (Modules 02/04).
- **Generational policy:** selection steering is where admission policy becomes physical. Restricting which RATs a network/UE population will camp or fall back to is often the decisive TB-1 mitigation (subject to service/emergency obligations).
- **Device policy:** where platforms support it, modem configuration restricting weaker RAT acceptance reduces (i)-to-(ii) conversion for legacy paths; capability varies and must be assessed per device class.

## 14. Detection and Mitigation

Selection-layer observations and their limits (full module: 10):

| Observation | Rogue-cell relevance | Common benign causes | Required corroboration |
| --- | --- | --- | --- |
| Broadcast parameters inconsistent with operator plan | Possible false-cell claim set | Plan updates pending; temporary/event cells; shared-RAN presentation | Authoritative plan diff; temporal persistence; site corroboration |
| Duplicated cell identity in implausible geography | Possible imitation | Legitimate PCI/identity reuse at distance; planning error | Geographic + timing analysis; operator confirmation |
| Sudden best-server reselection without site events | Possible steering influence | Optimisation, load balancing, refarming, temporary cells | Change-record review; multi-observer UE reports; core registration correlation |
| Unexpected RAT downgrade clustering | Possible fallback steering | Coverage holes, policy configuration, device mix | Core mobility records; configuration audit |
| Signal-strength anomaly alone | Weak alone | Propagation, new sites, antenna work | Never sufficient alone; combine with broadcast/procedural evidence |

Mitigation priority: (1) identity-layer closure (SUCI/request restraint), (2) generational-admission/steering policy, (3) planning-data currency, (4) corroborated multi-indicator detection with stated confidence. Detection claims must report confounder exclusion explicitly.

## 15. Research Exercise

Using only published specifications and Section 22 references:

1. From TS 36.304 and TS 38.304, list the inputs to suitable-cell evaluation and idle reselection, marking each input as broadcast-supplied, measurement-derived, USIM/operator-policy, or specification-constant.
2. For GSM, LTE, and 5G SA, state what achievement a successful camping decision represents and what additional conditions would be required for identity elicitation (achievements ii/iv). Cite the governing specification family for each condition.
3. Draft a detection observation log schema (fields: time, location granularity, RAT, PLMN claim, cell identity claim, broadcast-parameter hash/diff vs plan, reselection context, corroborating sources, confounders checked, confidence). Justify each field by the false-positive it controls.
4. Analyse a synthetic case (Section 16, Scenario B) and write the analyst conclusion at the correct confidence level, listing the confounders that remain open.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; fictional subscriber **S-1001** (synthetic IMSI `000000000000000`, illustrative only); fictional device **D-2001**. No real cell parameters are used.

### Scenario A — Normal selection and reselection (fictional)

D-2001 powers on, discovers Operator Fictional-01 cells, reads PLMN/TAC/priority broadcast information, camps on the suitable cell per TS 36.304-family rules, and later reselects idle-mode to a stronger neighbour after broadcast-configured priorities are satisfied. Registration follows with GUTI handling; no identity anomaly occurs. **Lesson:** selection working as specified is indistinguishable, observation-by-observation, from selection working under adversarial broadcast claims — hence corroboration requirements (Section 14).

### Scenario B — Synthetic anomaly requiring corroboration (fictional)

Observers report a short-lived cell broadcasting Operator Fictional-01's PLMN with parameters absent from the current plan, attracting idle reselections nearby. Analysis: planning-data diff is stale by one release; an authorised temporary event cell (fictional) partially explains it; one sub-area's parameters still do not match. Correct conclusion: *unresolved anomaly, moderate concern, confounders partially excluded*; escalation requires operator confirmation, persistence data, and core registration correlation. **Lesson:** confidence is earned by exclusion work, not asserted from the observation.

### Scenario C — SA camping without elicitation (conceptual)

Under a hypothetical false-cell threat model, D-2001 camps (achievement i) on a false NR cell presenting Operator Fictional-01 claims. In 5G SA registration it presents SUCI; the permanent identity is not disclosed; AKA cannot complete without home material. **Lesson:** in SA the selection layer can be "won" while the identity objective fails — decompose achievements or misreport the incident.

### Scenario D — Fallback steering as policy outcome (fictional)

Operator Fictional-01 retains configured inter-RAT steering that permits idle UEs to reselect to GSM in fringe coverage (fictional configuration). Identity exposure for those UEs reverts to GSM conditions. The review finding is addressed to *steering/admission policy*, not to any individual cell. **Lesson:** Lesson 07 formalises this as an architectural fact; the fix owner is configuration policy under service obligations.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Acceptable cell | Cell meeting minimum criteria; may support limited (e.g., emergency) service |
| BCCH | GSM Broadcast Control Channel (system-information broadcast) |
| Camping | Idle-state residence on a cell for paging/system-information monitoring |
| Cell reselection | Autonomous idle-mode move to a better cell under broadcast-configured rules |
| Cell selection | Procedure to find and camp on a suitable cell |
| LAC / TAC / RA | Location Area Code / Tracking Area Code / Registration Area (mobility granularity) |
| MIB / SIB1 | Master Information Block / System Information Block 1 (LTE/NR discovery data) |
| NCI | NR Cell Identity |
| Offset / priority | Broadcast-configured reselection biases and frequency/RAT preference ordering |
| PLMN | Public Land Mobile Network identity (MCC+MNC) claimed in broadcast |
| RAT | Radio Access Technology (GSM/UMTS/LTE/NR) |
| Registration Area | 5G mobility-management area (successor concept to TA for idle/inactive handling) |
| RRC_IDLE / RRC_INACTIVE | NR idle camping state / suspended-connection state (TS 38.304) |
| SSB | NR Synchronisation Signal Block (discovery) |
| Suitable cell | Acceptable cell also satisfying normal-service criteria; normal camping target |

## 18. Technical Interview Questions

1. Distinguish acceptable cell, suitable cell, camping, selection, and reselection. Which of these involve the network? Which are UE-autonomous?
2. Why is broadcast information trusted for operation but not proof of legitimacy? What eventually authenticates what, post-camping, per generation?
3. Decompose a false-cell claim across achievements (i)–(iv) for GSM, LTE, and 5G SA. Where does each generation first block the chain?
4. What role do priorities/offsets and inter-RAT steering play in downgrade threat models, and who owns that configuration?
5. List five benign causes of reselection-pattern anomalies. What corroboration converts an anomaly into a finding?
6. How does RRC_INACTIVE reselection/notify-area handling differ from classic idle camping, and why does it matter for observation analysis?
7. Why does passive identity collection (Adversary A) bypass selection-layer defences entirely in generations with cleartext procedures?

## 19. Knowledge Assessment

**Short answers:**

1. Which specifications normatively govern LTE and NR idle-mode procedures?
2. What does the UE learn from SIB1/BCCH before any authentication?
3. Define achievement (i) in Lesson 03's decomposition.
4. Name two broadcast-supplied steering inputs to reselection.

**Applied:**

5. Given Scenario B, write the analyst's conclusion in three sentences with a calibrated confidence statement and the next two corroboration steps.
6. A vendor claims "our SA network is selection-proof because SUCI is deployed." Identify the category error (selection layer vs. identity layer) and restate the defensible claim with its conditions (provisioning, fallback steering, temporary identity).

**Answer-key outline:** (1) TS 36.304 (LTE); TS 38.304 (NR idle/inactive). (2) PLMN, mobility-area and cell identity, steering/access parameters — claims, not proofs. (3) Attracting camping on a false cell presented under broadcast claims/measurements. (4) Frequency/RAT priorities; reselection offsets/hysteresis values. (5) Unresolved anomaly, partial confounder exclusion, moderate concern; steps: operator plan/site confirmation and persistence + core-registration correlation. (6) SUCI protects identity presentation post-camping; selection remains broadcast-guided by design; claim holds only with correct provisioning, controlled inter-RAT fallback steering, and temporary-identity discipline.

## 20. Summary

Cell selection and idle reselection are UE-autonomous procedures driven by unauthenticated broadcast claims (identity, mobility-area, steering, access parameters) plus radio measurements, executed before any authentication can occur. GSM, UMTS, LTE, and NR differ in discovery mechanics (BCCH/BCH, MIB/SIB1, SSB/SIB1) and in post-camping identity regimes, but share the structural premise: camping precedes proof. Consequently, camping achievement must never be conflated with identity elicitation or AKA completion — GSM's specified composition historically allowed the chain to proceed, LTE research demonstrated elicitation without AKA completion under laboratory conditions, and 5G SA SUCI breaks the elicitation link as specified while leaving fallback steering and provisioning as policy/implementation surfaces. Defensively, the selection layer is managed by configuration hygiene, current planning data, admission/steering policy, and corroborated detection with explicit confounder exclusion. With the radio edge now mapped, Lesson 07 treats roaming, interworking, and legacy fallback as the architectural facts that connect these mechanisms across operators and generations.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 36.304, *Evolved Universal Terrestrial Radio Access (E-UTRA); User Equipment (UE) procedures in idle mode* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36304.htm
2. 3GPP TS 38.304, *NR; User Equipment (UE) procedures in Idle mode and in RRC Inactive state* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38304.htm
3. 3GPP TS 36.331, *Evolved Universal Terrestrial Radio Access (E-UTRA); Radio Resource Control (RRC); Protocol specification* (Release 8 onward) — https://www.3gpp.org/ftp/Specs/html-info/36331.htm
4. 3GPP TS 38.331, *NR; Radio Resource Control (RRC); Protocol specification* (Release 15 onward) — https://www.3gpp.org/ftp/Specs/html-info/38331.htm
5. 3GPP TS 36.413, *E-UTRAN; S1 Application Protocol (S1AP)* — https://www.3gpp.org/ftp/Specs/html-info/36413.htm
6. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* — https://www.3gpp.org/ftp/Specs/html-info/38413.htm
7. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — https://www.3gpp.org/ftp/Specs/html-info/23501.htm
8. 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS); Stage 3* — https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Specification-family note.** GSM (GERAN) and UMTS idle-mode procedures are specified in their respective 3GPP specification families (45.xxx / 25.xxx series). This lesson states their behaviour at architectural level consistent with Lessons 01–05 and does not cite individual GERAN/UTRAN idle-mode TS numbers; clause-level work for those generations is assigned to Modules 02/04 reference practice.

**Research context**

9. LTE false-base-station selection/elicitation research and 5G fallback/linkability research are reviewed with full, verified citations in Modules 05, 08, 14, and 15. No prevalence claim about any commercial network is made in this lesson.

---
