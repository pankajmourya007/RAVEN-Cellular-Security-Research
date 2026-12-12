# Lesson 03: CDR, IPDR, and Cell-Identity Records with Synthetic Data

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define CDR (call/connection detail records), IPDR (IP-address usage records), and cell-identity records, and state what each witnesses - and what it does not.
2. Read synthetic record rows professionally: identify event type, identity classes, time fields, and network context; propose cautious inferences only where fields support them.
3. Explain the join keys among families (time, temporary identity, address/port, cell context) and the error classes in each join (time skew, NAT sharing, reused identities, missing rows).
4. State privacy and legal handling at governance level: minimisation, purpose limitation, retention, access control, jurisdiction.
5. Grade investigative claims from record tables: supported, unsupported, or unresolved, with the artefact that would decide.
6. Distinguish records-based evidence (metadata) from content (outside this course's technical scope).

## 2. Introduction

CDR, IPDR, and cell-identity records are the classic telecom metadata families. They answer questions like when a connection occurred, which network context served it, which addresses were used, and which cell area hosted it - never what was said. Their forensic power comes from joins; their forensic danger comes from the same joins, because each key has an error class (clock skew, address sharing, identity reuse). This lesson trains the tabular reading with fully synthetic datasets.

## 3. Technical Background

### 3.1 Record family definitions (metadata only)

- **CDR (voice/data connection records):** per-event rows documenting connection setup/completion metadata - identity classes (temporary, sometimes permanent at bootstrap), serving network context, cell/area context where recorded, timestamps, duration/volume fields, cause fields. Witnesses: event existence and context. Does not witness content, location beyond area-level context, or user identity beyond the classes present.
- **IPDR (IP usage records):** rows binding an IP address/port range to a subscriber-context identifier for a time window (address assignment logs via core gateways). Witnesses: address-usage interval per context. Does not witness application identity or content; NAT/shared-address deployments make address alone non-unique.
- **Cell-identity records:** rows binding a subscriber context (or UE event) to a cell/area identity at a time (serving records, handover history, paging). Witnesses: context-cell-time relations. Does not witness radio legitimacy of the cell itself (anchoring question is separate - Module 11 Lesson 02).

### 3.2 Synthetic dataset (fabricated for training)

Fictional operator FICT-OP, fictional identities as labels only.

| Family | Row (fabricated) | Fields (labels) |
| --- | --- | --- |
| CDR | C-1 | temp=T-500; cell=X-10; t_start=10:00:00; t_end=10:04:12; cause=normal |
| CDR | C-2 | temp=T-500; cell=X-11; t_start=10:20:00; cause=normal |
| IPDR | I-1 | temp=T-500; addr=A-1; port range=PR-1; t_start=10:00:11; t_end=10:44:59 |
| IPDR | I-2 | temp=T-501; addr=A-1; port range=PR-2; t_start=10:05:00; t_end=10:50:00 |
| Cell | X-1 | temp=T-500; cell=X-10; t=10:00:00-10:04:12 (serving) |
| Cell | X-2 | temp=T-500; cell=X-11; t=10:20:00-10:21:05 (handover) |

Classify before inferring: T-500 is temporary; A-1 is shared between two contexts over overlapping time (NAT-like); X-10/X-11 are network identities. The table supports: "context T-500 used A-1 during [window] and was served by X-10 then X-11." It does not support: who T-500 is, what was sent, which person used A-1 at any moment.

### 3.3 Join keys and error classes

- **Temporary identity joins** across CDR/IPDR/cell: exact match within scope; errors = reuse across scopes, missing rows, reallocation mid-window.
- **Address/port joins:** errors = shared addresses (NAT), dynamic reassignment, port-range overlap - the classic misattribution source.
- **Time joins:** errors = clock skew/quantisation between sources (Lesson 04), timezone/source conventions.
- **Cell-context joins:** errors = identity reuse geography, missing handover rows, plan lag in interpretation.

A join is a claim; every claim carries its error class (Lesson 01 RA register applies).

### 3.4 Legal and privacy governance (concept level)

Records access occurs through legally regulated channels; data protection principles (purpose limitation, minimisation, retention, access control, accountability) apply to the investigation's own handling; jurisdiction specifics remain with counsel (Lesson 05 boundaries). This course analyses record *structure and method*, never acquisition.

## 4. Architecture and Internal Working

### 4.1 Tabular analysis method

1. Type every column (identity class, network identity, time, address, cause, measure).
2. Normalise time conventions (source, timezone, precision) BEFORE joins - record the conversion.
3. State each join's hypothesis and error class.
4. Compute results as counts/intervals (no invented rates).
5. Write supported statement / unsupported statement / decisive artefact.

### 4.2 Worked analysis on §3.2 data

- Interval arithmetic: T-500 context spans ~10:00-10:21; A-1 usage overlapping T-501 (10:05-10:44) blocks address-only attribution in the overlap.
- Cell sequence: X-10 (10:00-10:04) then X-11 (10:20) - a gap, not a handover chain: missing rows possible; state unresolved.
- Supported: context-cell-address relations as above.
- Unresolved: presence between 10:04 and 10:20; whether A-1 usage belonged to T-500 during the overlap; the person behind T-500.

### 4.3 Correlation preparation

Outputs of this lesson feed Lesson 04: normalised events (time, source, identity classes, context), join register (key, error class, resolution), and unresolved list. Timeline construction without this prep repeats errors at scale.

### 4.4 Privacy handling of the synthetic datasets

Even synthetic tables are handled as if sensitive: stored with labels not real values, access-controlled, retained per PIA (Module 09 Lesson 04) - modelling the discipline real data requires. Retention and minimisation statements accompany each exercise.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph FAM["Record families"]
        direction TB
        CDR["CDR: connection metadata"]
        IPDR["IPDR: address-usage intervals"]
        CELL["Cell-identity: context-cell-time"]
    end
    subgraph KEYS["Join keys + error classes"]
        direction TB
        K1["Temporary identity (scope/reuse)"]
        K2["Address/port (NAT/sharing)"]
        K3["Time (skew/quantisation)"]
        K4["Cell context (reuse/missing rows)"]
    end
    subgraph OUT["Outputs"]
        direction TB
        SUP["Supported statements"]
        UNS["Unresolved items"]
        DEC["Decisive artefact requests"]
    end
    FAM --> KEYS --> OUT
```

*Figure 1 - Records → joins (with error classes) → graded outputs.*

```mermaid
flowchart TB
    subgraph META["Metadata (this course)"]
        direction TB
        M1["Who/which context at which time/place (class-labelled)"]
    end
    subgraph CONTENT["Content (outside scope)"]
        direction TB
        C1["What was communicated"]
    end
    META -.->|"never inferred from"| CONTENT
```

*Figure 2 - Metadata/content boundary restated for record families.*

## 6. Cellular Technologies Involved

Generational record shapes: 2G/3G MSC/SGSN CDR heritage and cell context; LTE MME/SGW/PGW records, GUTI-based contexts, IP assignment at PGW; 5G AMF/SMF/UPF records, 5G-GUTI, PDU-session address management; roaming splits; interworking translation rows. Identity classes per Module 02 Lesson 05.

## 7. Protocols and Interfaces

Records derive from interfaces already mapped: NAS procedures (TS 24.008/24.301/24.501), S1AP/NGAP (TS 36.413/38.413), core user-plane/charging paths (GTP/charging families, Module 06 Lesson 04 context), and address management at gateways. This lesson reads record semantics only; no message detail.

## 8. Authentication and Security Mechanisms

CDR/IPDR/cell records are *post-authentication artefacts*: they presuppose AKA succeeded for genuine service and thus witness anchored contexts, not identity presentation at the edge. Address records inherit no authentication of application identity. Cell records inherit no proof of cell legitimacy. This is why records questions and radio questions are answered separately (Module 11 Lesson 02 ceilings restated).

## 9. Attack Surface Analysis

- RD-1 Join misattribution (NAT/shared address, reused temporary).
- RD-2 Time-convention error.
- RD-3 Missing-row blindness (gap read as continuity).
- RD-4 Class mislabel (address or equipment read as subscriber).
- RD-5 Retention/access overreach of the record set.
- RD-6 Interpretation overreach (metadata read as content/person).
Each has a control in §13.

## 10. Threat Model

- **Data subjects:** subscribers and bystanders represented in records (privacy governed).
- **Investigated adversary:** its actions generate records of anchored service; it does not control records in this model (custody lane separate).
- **Custody adversary:** insiders/intruders at record stores (D/E lanes).
- **Analytical adversary:** join and interpretation errors (RD register) - the lesson's main subject.
- **Assumptions under test:** correct typing; synchronised time; complete rows; scoped joins; governed retention/access.

## 11. Documented Vulnerabilities and Research

- **Established:** CDR/IPDR metadata as standard investigative data with known limitations (NAT, skew, missing rows) documented in telecom-forensic literature.
- **Standardised structure:** the underlying procedures (Modules 04/06 TS families) define what records can exist.
- **Documented class:** records/interconnection exposure incidents (TB-4/TB-5).
- **Implementation-dependent:** every retention/join/precision property per estate.
- **Negative:** no metadata record establishes content or person identity alone; address joins without port/time disambiguation are non-unique by construction.

## 12. Offensive Security Research Perspective

Adversarial self-review questions per row: what error class could invert this conclusion (NAT overlap, skew, reuse)? What row would I need to see to change my mind (decisive artefact)? Could this conclusion identify a person when it should only describe a context? The method is artefact-first, privacy-conservative - the professional opposite of narrative fitting.

## 13. Defensive Security Analysis

- RD-1: port/time disambiguation before address joins; shared-address flags.
- RD-2: recorded time-normalisation metadata per source.
- RD-3: missing-row statements for every gap (completeness template).
- RD-4: identity-class labels mandatory.
- RD-5: retention/access per PIA and law (Module 09 Lesson 04; Lesson 05 boundary).
- RD-6: metadata-language templates; non-conclusions required.

## 14. Detection and Mitigation

Detection of analysis errors: cross-source re-computation, interval checks, peer review against the join register. Mitigation: correct or exclude the affected join, request the decisive artefact, or downgrade the claim. The record set's own security (retention, access, integrity) is Lesson 01's custody discipline applied.

## 15. Research Exercise

1. Extend the §3.2 table with three fabricated rows (one paging row, one handover row, one address reassignment) and re-run the §4.2 analysis, listing new unresolved items.
2. Compute the T-500 context interval and the A-1 overlap window; state the strongest supported address-attribution sentence and the reason the stronger one fails.
3. Classify five RD defects from invented examples, one each.
4. Write the three-line governance statement (retention, access, purpose) for the synthetic dataset's handling in a fictional lab.

## 16. Example Scenarios

### Scenario A - Supported join

Cell X-10 rows and CDR C-1 agree on context and interval (after normalisation): supported statement "T-500 served by X-10 during 10:00-10:04:12". **Lesson:** agreement across sources with stated method.

### Scenario B - Address misattribution

Draft "A-1 belongs to T-500 at 10:30" fails: T-501 also uses A-1 then, port ranges unresolved. Downgraded to unresolved; decisive artefact = port-level mapping.

### Scenario C - Gap read as continuity

Rows at 10:04 and 10:20 are not a handover chain. Report states gap and missing-row possibility.

### Scenario D - Metadata overreach

"T-500 called person P" is unsupported: records show a context; person mapping is outside metadata (custody/identity records, governed). Corrected to context-level statement.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| CDR | Connection/detail metadata record |
| Cell-identity record | Context-cell-time relation |
| IPDR | Address-usage interval per context |
| Join register | Key + hypothesis + error class + resolution |
| NAT/shared address | Non-unique address usage across contexts |
| Port disambiguation | Using port ranges to separate shared-address users |
| Supported statement | Claim entailed by rows under stated method |
| Decisive artefact | Record whose presence would settle an unresolved item |

## 18. Technical Interview Questions

1. What does each family witness, and what does each never witness?
2. Why must time normalisation precede joins, and what evidence records it?
3. Walk the NAT overlap example and its decisive artefact.
4. How are missing rows handled in interval reasoning?
5. Which identity classes may appear in CDRs, and which may never be inferred?
6. How does PIA logic apply to record sets?
7. Which errors are join-level vs. interpretation-level?

## 19. Knowledge Assessment

**Short answers:**

1. Which family binds addresses to contexts?
2. Which family binds contexts to cells?
3. What is the decisive artefact for shared-address conflicts?
4. Which claim type is outside metadata entirely?

**Applied:**

5. Given §3.2 (plus your three rows), state two supported and two unresolved items with reasons.
6. Grade: (a) "T-500 used A-1 in overlap"; (b) "A-1 identifies one person"; (c) "X-10→X-11 handover at 10:20".

**Answer-key outline:** (1) IPDR. (2) Cell-identity. (3) Port-level mapping/time separation. (4) Content/person identity. (5) Per your table, with reasons per RD class. (6) (a) Partially: T-500 did use A-1, overlap blocks exclusivity; (b) rejected: NAT/shared; (c) rejected unless handover row present - gap only.

## 20. Summary

CDR, IPDR, and cell-identity records are metadata families with exact witness ceilings: connection context, address intervals, cell-context-time - never content or person. Their joins are claims with error classes (NAT, skew, reuse, missing rows) that must be registered and resolved before conclusions. Synthetic table practice trains the typing, interval arithmetic, and artefact-first grading that Lesson 04 now extends into full timeline reconstruction, correlation, and reporting.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* (context records) - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
2. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm
3. 3GPP TS 24.008, *Mobile radio interface Layer 3 specification; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24008.htm
4. 3GPP TS 23.003, *Numbering, addressing and identification* - https://www.3gpp.org/ftp/Specs/html-info/23003.htm
5. 3GPP TS 36.413, *E-UTRAN; S1AP* - https://www.3gpp.org/ftp/Specs/html-info/36413.htm
6. 3GPP TS 38.413, *NG-RAN; NGAP* - https://www.3gpp.org/ftp/Specs/html-info/38413.htm

**Research context**

7. Records-analysis methodology, NAT/linkability measurement literature, and records-exposure incident records are reviewed with full, verified citations in Module 15. All datasets in this lesson are fabricated; no real record is reproduced.

---
