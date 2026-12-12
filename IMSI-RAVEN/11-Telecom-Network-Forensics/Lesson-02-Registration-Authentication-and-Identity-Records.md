# Lesson 02: Registration, Authentication, and Identity Records

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Enumerate the record families produced by registration, authentication, security-mode, and identity procedures across 2G-5G, and state what each can and cannot witness.
2. Map each record family to its interface/trust boundary (Module 01 Lesson 05) and to the identity classes it contains (Module 02 Lesson 05).
3. Construct a synthetic registration trace (attach/registration with AKA and GUTI allocation) from record descriptions only, and read it for: permanent vs. temporary presentation, protection state, anchoring presence/absence, and failure class.
4. Explain what AKA outcome records do and do not prove (success at a peer ≠ cell legitimacy; failure ≠ rogue).
5. Apply completeness/integrity discipline (Lesson 01) to registration records, including the cross-node and roaming cases.
6. Grade investigator claims about registration records for artefact support and class correctness.

## 2. Introduction

Registration and authentication records are the forensic backbone of anchoring questions: they witness whether a claimed cell was ever real, which identity forms appeared, and how interactions ended. They are also routinely over-read - a success record credited with proving the cell, a failure cluster credited with proving an attack. This lesson builds the record-family map and the reading discipline that keeps those errors apart.

## 3. Technical Background

### 3.1 Record families (conceptual, generation-spanning)

- **Registration/mobility records:** attach, registration, tracking/routing/location area updates, periodic updates (serving node; identity classes: temporary, sometimes permanent at bootstrap, network context).
- **Authentication records:** AKA invocations and outcomes (success/failure classes: MAC/token failure, sequence failure with resync, response mismatch, confirmation mismatch in 5G) (home and serving).
- **Security-mode records:** NAS/AS context activation (algorithm classes at property level; per-context).
- **Identity procedure records:** identity request/response events (which identity class, at which protection state).
- **Context/allocation records:** GUTI/TMSI/5G-GUTI issuance and mapping custody (serving), SUPI resolution events (home, 5G).
- **Paging and service records:** paging identity type; service request outcomes.

### 3.2 What each family witnesses - and what it does not

Registration records witness *the serving core's acceptance of a context*; they do not witness radio legitimacy of the cell. Authentication outcome records witness *a peer exchange's result*; they do not witness the cell's operator. Identity procedure records witness *a request/response with identity class*; they do not witness who was listening (that is the false-cell question, answered by the radio+plan side, Module 10). Allocation records witness *the serving pseudonym lifecycle*; the home record witnesses permanence. No family alone answers attribution.

### 3.3 Reading a synthetic trace

Constructed example (all values fictional; no real encoding):

1. Attach request (temporary `G-301` presented) at cell claim `X-01`.
2. No identity request (context accepted).
3. AKA invocation (success) via `MME-A`.
4. NAS SMC (context activated).
5. AS SMC.
6. Attach accept with fresh `G-302`.

Reading: routine context-based operation; anchoring present at `MME-A`; no permanent presentation; the record set says nothing about whether a radio observer also heard the exchange, nor about `X-01`'s physical legitimacy beyond anchoring. Contrast a bootstrap trace (identity request with IMSI at P3) - the presentation event is record-visible at the core as a request/response *the serving core initiated*; a false cell imitating the core is visible only as the UE-side event and radio/plan anomaly (Module 10), because the genuine core never saw it.

This last point is the module-critical distinction: records witness *genuine* procedures; false-cell procedures leave gaps whose argument is Module 03 Lesson 05's workflow applied to these families.

### 3.4 Failure classes

MAC/token failure (USIM rejected network material), sequence failure/resync (freshness), response mismatch (wrong subscriber material or corruption), confirmation mismatch (5G home-side verdict). Attribution of any class to attack vs. fault vs. provisioning requires correlation (Module 04 Lesson 05 registers; Module 10 attribution flow). Records support each class exactly and nothing more.

## 4. Architecture and Internal Working

### 4.1 Source-to-boundary map

| Record family | Primary source | Boundary | Identity classes present |
| --- | --- | --- | --- |
| Registration/mobility | Serving core (VLR/SGSN/MME/AMF) | TB-3/TB-4 | Temporary; permanent at bootstrap; network context |
| Authentication outcomes | Serving + home (HSS/UDM/AUSF) | TB-1 relayed via TB-3; TB-4 | None directly (keys implicit); outcome class only |
| Security mode | Serving peer + RAN | TB-3/TB-1 | Context labels |
| Identity procedures | Serving core (request side), UE (response side) | TB-1 | IMSI/SUCI/temporary/equipment as applicable |
| Allocation/mapping | Serving node; home UDM resolution | TB-4 | Temporary; concealed presentation; permanent (home) |
| Charging/usage | Core charging (Lesson 03) | TB-4 | Temporary+network context |

### 4.2 Reading discipline: four questions per record set

1. **Which class is each value?** (label)
2. **Which protection state?** (pre/post security activation)
3. **Which anchoring?** (association present/absent - with completeness)
4. **Which alternatives?** (fault, maintenance, provisioning, benign config)

Answers become the finding's fields; unanswered questions become stated pendings.

### 4.3 Synthetic analysis pattern: attribution by absence

Given: radio observation of cell claim `X-02` persistent for a window (plan mismatch, temp register excluded); then records search for `X-02` associations/contexts/AKA outcomes in the window across serving nodes with verified retention, control query for a known cell present. Result: none found. Conclusion ceiling: attribution-capable candidate (Module 03 Lesson 05; Module 10 Lesson 05 case record) - not "confirmed", with non-conclusions listed (no content, no purpose, no operator).

### 4.4 Roaming and cross-node caveats

Roaming records split across home/visited custodies (TB-5): completeness claims enumerate both; translation functions' logs are separate sources (custody governance, Module 02 Lesson 06). Cross-node context transfer failures produce *legitimate* bootstrap events - a FP cause for absence-based reasoning that must be excluded from change records before attribution language.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph RECS["Record families"]
        direction TB
        R1["Registration/mobility"]
        R2["Authentication outcomes"]
        R3["Security mode"]
        R4["Identity procedures"]
        R5["Allocation/mapping"]
    end
    subgraph WIT["Witness ceiling"]
        direction TB
        W1["Serving acceptance"]
        W2["Peer exchange result"]
        W3["Context state"]
        W4["Request/response class"]
        W5["Pseudonym lifecycle"]
    end
    R1 --> W1
    R2 --> W2
    R3 --> W3
    R4 --> W4
    R5 --> W5
    LIM["Not witnessed by any family:<br/>cell radio legitimacy, observer presence,<br/>content, intent"]
    W5 ~~~ LIM
```

*Figure 1 - What records can witness (and the explicit remainder).*

```mermaid
sequenceDiagram
    participant UE
    participant S as Serving core
    participant H as Home
    UE->>S: Attach/registration (temporary or permanent)
    S->>H: Vector/confirmation interaction
    H-->>S: Material / verdict
    S->>UE: AKA challenge
    UE-->>S: Response (or reject/resync)
    S->>UE: Security mode(s)
    S->>UE: Accept + fresh temporary identity
    Note over UE,H: Records witness THIS genuine exchange.<br/>A false cell imitating S leaves no core records;<br/>its footprint is UE-side + radio/plan.
```

*Figure 2 - The genuine-exchange record set and its false-cell complement.*

## 6. Cellular Technologies Involved

2G/3G: VLR/SGSN registration and MM identity/auth records (TS 24.008). LTE: MME attach/TAU, NAS security mode, GUTI (TS 24.301; TS 33.401 contexts). 5G: AMF registration, AUSF/UDM confirmation, SUCI/5G-GUTI (TS 24.501; TS 33.501; TS 23.502 procedures). Roaming: home-visited split per Module 01 Lesson 07. Interworking: N26-class context translation records.

## 7. Protocols and Interfaces

Anchors: TS 24.008/24.301/24.501 (NAS procedures), TS 33.401/33.501 (security context semantics), TS 36.413/38.413 (S1AP/NGAP record placement), TS 23.003 (identity classes). The lesson reads these record families conceptually; message contents are Module 06 subjects.

## 8. Authentication and Security Mechanisms

Authentication records are outcome classes of the AKA mechanisms (Module 04). Their forensic value is bounded: success witnesses a peer exchange (not cell legitimacy); failure witnesses an outcome class (not cause); 5G confirmation mismatch witnesses home-side disagreement (a distinct, higher-authority class than local mismatch). Temporary-identity records witness pseudonym operations whose privacy depends on lifecycle policy (Module 02 Lesson 03). Equipment-identity procedures are a separate plane (Module 02 Lesson 02).

## 9. Attack Surface Analysis

Record-analysis surfaces: RA-1 record over-read (success as legitimacy; failure as attack); RA-2 class mislabel; RA-3 incompleteness (nodes/retention/roaming halves); RA-4 clock skew (Lesson 04); RA-5 mapping-retention overreach; RA-6 translation-custody omission; RA-7 policy-triggered re-identification read as adversary action. Each has a control in §13.

## 10. Threat Model

- **Investigated adversary (B or C):** records witness the anchored case fully (C) or leave absence to be argued (B) - the fork of Module 03 Lesson 05.
- **Analytical adversary:** over-read, mislabel, incomplete scope (RA register) - the dominant failure mode in this lesson.
- **Custody adversary:** mapping/log exposure at TB-4 (D/E lanes) - separate finding family.
- **Assumptions under test:** log completeness across nodes and roaming halves; correct class labels; change records for context-transfer events; retention windows.

## 11. Documented Vulnerabilities and Research

- **Standardised:** the procedures producing these families (TS families cited).
- **Demonstrated records-workflow pattern:** attribution via plan+register+records combination (Module 03/05/10 records; Module 15 case reviews).
- **Documented incident class:** records/interconnection exposures at TB-4/TB-5.
- **Implementation-dependent:** every retention/join/completeness property.
- **Negative:** no record family alone establishes rogue-cell attribution; no failure class alone establishes attack.

## 12. Offensive Security Research Perspective

Artefact-first questioning per record: what does this line literally witness (from §3.2), what would an adversary need to do to have caused it, and what benign process could also cause it? Only where the benign set is excluded by artefacts does the finding advance. No procedure for producing or manipulating records is taught.

## 13. Defensive Security Analysis

- RA-1: claim templates binding verbs to witnessed facts.
- RA-2: mandatory class labels (Module 02 Lesson 05).
- RA-3: completeness templates incl. roaming halves and translation logs.
- RA-4: time-synchronisation records (Lesson 04).
- RA-5/RA-6: retention and custody inventories.
- RA-7: serving-policy records attached to any re-identification event.
- All: peer review against §4.2's four questions.

## 14. Detection and Mitigation

Detection of record-reading errors: control traces, cross-source checks, and review gates. Mitigation: correct the record set, restate claims, or return. For the records themselves: retention/minimisation/access controls (Module 02 Lesson 06 governance). This lesson changes no network security control; it disciplines the investigation that follows.

## 15. Research Exercise

1. Build the §4.1 source-to-boundary map for one fictional incident and label every value's identity class.
2. Read a synthetic trace you construct (six lines: bootstrap identity request, AKA success, SMC pair, accept+GUTI) with the four questions; list three pendings you cannot close from records alone.
3. Write the attribution-by-absence paragraph for §4.3 with conclusion ceiling and three non-conclusions.
4. Grade five claims: (a) "attach success proves the cell was legitimate"; (b) "MAC failure cluster proves false cell"; (c) "no records for claimed cell in verified window across nodes"; (d) "confirmation mismatch at home indicates provisioning drift"; (e) "GUTI change proves tracking".

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; synthetic values.

### Scenario A - Anchored case read

Claimed cell exists in plan; records show associations, contexts, AKA successes. Finding: anchoring present; any radio anomaly attributed to conduct (C) if behaviour anomalous, else legitimate. **Lesson:** records decide the fork.

### Scenario B - Absence case argued

As §4.3: plan mismatch + temp excluded + timed absence with control → candidate. **Lesson:** ceiling language.

### Scenario C - Failure class misattributed

Resync storm after maintenance; initial draft "attack"; corrected by batch record correlation to provisioning fault. **Lesson:** failure-class attribution needs custody/ops evidence.

### Scenario D - Mapping-retention finding

Translation logs retained 18 months beyond need: TB-4 governance finding (retention), separate from any radio question. **Lesson:** lanes stay separate even in one investigation.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Anchoring records | Associations/contexts proving a cell was issued by the core |
| Confirmation mismatch | 5G home-side verdict disagreement class |
| Context translation record | EPS↔5GS mapping artefact (custody item) |
| Resync event | Sequence-realignment record after freshness failure |
| Timed absence | Verified non-existence of records for a claimed identity in a window |

## 18. Technical Interview Questions

1. Which record families witness anchoring, and what is the completeness argument for each?
2. Why does an AKA success not prove cell legitimacy? Which additional record set does the claim need?
3. What does a 5G confirmation mismatch witness that an LTE local mismatch cannot?
4. How do roaming halves change the search?
5. Which failure classes map to provisioning vs. attack, and what evidence decides?
6. Why are allocation records privacy-relevant beyond the radio question?
7. State the ceiling for an absence-based finding and its non-conclusions.

## 19. Knowledge Assessment

**Short answers:**

1. Which family carries identity-procedure events?
2. Which boundary holds home resolution records in 5G?
3. What class is a 5G-GUTI?
4. Which two properties must a timeline have before absence arguments hold? (Lessons 01/04)

**Applied:**

5. Classify: (a) IMSI request at bootstrap in a trace from serving core; (b) SUCI resolution event at UDM; (c) paging by 5G-GUTI; (d) context translation EPS→5GS log.
6. Write the two-line finding for Scenario B with grade and owner.

**Answer-key outline:** (1) Identity procedure records. (2) TB-4 (home). (3) Temporary. (4) Integrity and completeness (with synchronised time). (5) (a) P3 branch, legitimate request; (b) concealed resolution, home-only; (c) routine pseudonym paging; (d) TB-4 translation custody. (6) "Candidate attribution: plan-mismatched persistent cell with verified record absence and temporary-cell exclusion; grade: attribution-capable; owner: B-lane/regulatory process; non-conclusions: purpose, operator, content."

## 20. Summary

Registration/authentication/identity records witness genuine procedures and their outcome classes - not cell legitimacy, observer presence, content, or intent. Their careful use requires class labels, protection-state reading, completeness arguments across nodes and roaming halves, failure-class attribution with custody evidence, and lane separation for mapping-retention findings. The synthetic trace methods and the four-question reading discipline are the reusable outcome. Lesson 03 now extends the record set to CDR/IPDR and cell-identity records with synthetic data, and Lesson 04 assembles timelines from all of them.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.008, *Mobile radio interface Layer 3 specification; Core network protocols; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24008.htm
2. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
3. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
4. 3GPP TS 33.401, *SAE Security architecture* - https://www.3gpp.org/ftp/Specs/html-info/33401.htm
5. 3GPP TS 33.501, *Security architecture and procedures for 5G System* - https://www.3gpp.org/ftp/Specs/html-info/33501.htm
6. 3GPP TS 23.003, *Numbering, addressing and identification* - https://www.3gpp.org/ftp/Specs/html-info/23003.htm
7. 3GPP TS 23.502, *Procedures for the 5G System (5GS)* - https://www.3gpp.org/ftp/Specs/html-info/23502.htm

**Research context**

8. Cellular records-analysis practice and documented incident records are reviewed with full, verified citations in Module 15. No prevalence claim is made; no real record is reproduced.

---
