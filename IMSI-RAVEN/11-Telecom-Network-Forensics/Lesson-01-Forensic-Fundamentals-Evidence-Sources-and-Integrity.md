# Lesson 01: Forensic Fundamentals - Evidence Sources and Integrity

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define digital forensics for telecom contexts: identification, collection, preservation, analysis, and reporting of evidence with integrity throughout.
2. Enumerate cellular evidence source classes (network element records, signalling logs, charging records, device artefacts, SDR sample files, planning/configuration data) with per-source reach and limitation.
3. State the properties evidence must satisfy (authenticity, integrity, completeness, relevance, reproducibility) and the mechanisms preserving them (hashing, custody records, minimisation, retention, peer review).
4. Distinguish metadata from content and subscriber identity from device identity from network identity (Module 02 Lesson 05 register) as evidence classes with different legal and privacy handling.
5. Explain the boundary between lawful-interception frameworks and security-investigation evidence at concept level (Module 11 Lesson 05 treats governance).
6. Produce a synthetic evidence register for a fictional incident with source, class, hash placeholder, custodian, and limitation per item.

## 2. Introduction

Forensics is the discipline that turns observations into defensible records. The course has already needed it repeatedly: attribution cases, absence arguments, privacy assessments, and detection case records all stand or fall on evidence integrity. This module makes the discipline explicit - sources, integrity, records analysis, timeline reconstruction, and lawful boundaries - before Module 12's assessment methodology and Module 15's case studies use it.

Everything here is method. No collection from real networks is described; the course's practical boundary (Module 07 Lesson 03) applies unchanged.

## 3. Technical Background

### 3.1 The forensic lifecycle (concept level)

Identification (what may be evidence) → Collection (authorised acquisition with provenance) → Preservation (integrity and custody) → Analysis (reconstruction and inference, reproducible) → Reporting (findings with limitations). Unlike incident response triage, forensic work optimises for *defensibility*: every conclusion traceable to preserved artefacts and documented method.

### 3.2 Cellular evidence source classes

- **Network element records:** registration, authentication, session, paging, context stores (serving/home functions) - the anchoring truth family (Modules 01/04).
- **Signalling and transport logs:** S1AP/NGAP/Diameter/SBI/MAP message records and transport logs (Module 06 surfaces).
- **Charging and usage records:** CDR/IPDR-class artefacts (Lesson 03).
- **Device artefacts:** UE logs, modem traces, application data (device lane, T-7 variance).
- **RF observation records:** saved I/Q sample files with provenance (Module 07 Lesson 02B standard).
- **Planning and configuration data:** plan registers, authorisation lists, change records - needed to interpret the above and to make absence arguments.

Each has a reach (what it can witness) and a limitation (retention, completeness, privacy scope). No single source makes a case.

### 3.2 Integrity properties

- **Authenticity:** from the claimed source, unaltered.
- **Integrity:** unchanged since collection - cryptographic hashes (file-level), signed custody log entries.
- **Completeness:** the query/window returns all relevant records that would exist - argued (source coverage, retention, filter correctness), not assumed.
- **Relevance & proportionality:** minimisation of collected personal data, purpose limitation.
- **Reproducibility:** analysis rerunnable from preserved artefacts by another analyst.

Failing completeness while succeeding integrity is the most common defect: a hash-verified subset argument mistaken for a whole.

### 3.3 Identity classes in evidence

Use the Module 02 Lesson 05 table verbatim: subscription (IMSI/SUPI), equipment (IMEI-class), network (PLMN/cell), temporary (TMSI/GUTI/5G-GUTI), concealed (SUCI presentation). Evidence records must label each value; joins between classes are findings, not background.

### 3.4 Metadata vs. content

Metadata (records of events, identities, times, locations) is the normal subject of network forensics. Content (communications payload) is reached only through lawful-interception frameworks - deliberately outside this course's technical scope. Lesson 05 states the boundary; this lesson only fixes the distinction so registers are honest about what they hold.

## 4. Architecture and Internal Working

### 4.1 Evidence flow (defensive)

Authorised collection → immediate hashing/provenance record → custody-controlled storage (access-logged) → working copies for analysis (originals untouched) → analysis with documented method and version → findings linked to artefacts → peer review → report with limitations. Chain of custody = chronological, signed record of who held what, when, under which access.

### 4.2 The evidence register (course template)

Item | Source class | Identity classes present | Collection basis (authorisation reference) | Integrity (hash placeholder) | Custodian | Retention | Limitation note | Linked findings.

The register is to forensics what the technique record is to Module 08 and the indicator record to Module 10: a fixed structure that forces every claim to cite an artefact.

### 4.3 Completeness arguments

For any absence claim used in analysis: state sources searched, retention window, filter logic, and a control query that would have found a known-present record. Practical example pattern (synthetic): "no S1 associations for cell X in window W across MME-1 and MME-2 logs, both retained ≥ W, control cell Y present" - the argument's form, not any real data.

### 4.4 Failure modes

Missing acquisition authority; unlogged storage access; working-copy contamination; undocumented method drift; selective retention; unsynchronised clocks (Lesson 04); class-mislabelled values; absence without completeness; report adjectives beyond artefacts.

## 5. Architecture Diagram

```mermaid
flowchart LR
    COL["Authorised collection"] --> HASH["Hash + provenance record"]
    HASH --> STORE["Custody-controlled storage<br/>(access logged)"]
    STORE --> COPY["Working copies"]
    COPY --> ANA["Analysis (documented method/version)"]
    ANA --> FIND["Findings linked to artefacts"]
    FIND --> PEER["Peer review"]
    PEER --> REP["Report + limitations"]
```

*Figure 1 - Evidence lifecycle; originals remain untouched from the custody store.*

```mermaid
flowchart TB
    subgraph PROPS["Evidence properties"]
        direction TB
        P1["Authenticity"]
        P2["Integrity"]
        P3["Completeness (argued)"]
        P4["Relevance/proportionality"]
        P5["Reproducibility"]
    end
    subgraph MECH["Preserving mechanisms"]
        direction TB
        M1["Hashing, signed custody log"]
        M2["Source/retention/control arguments"]
        M3["Minimisation, purpose limits"]
        M4["Documented method, peer review"]
    end
    M1 --> P1
    M1 --> P2
    M2 --> P3
    M3 --> P4
    M4 --> P5
```

*Figure 2 - Properties and their preserving mechanisms.*

## 6. Cellular Technologies Involved

Record technologies across generations: HLR/MME/HSS/AMF/UDM records (anchoring), MAP/Diameter/SBI signalling logs, S1AP/NGAP records, charging systems, device logs, SDR sample files, plan registers. Each is a source class of §3.2 in a specific trust boundary (Module 01 Lesson 05 map).

## 7. Protocols and Interfaces

The evidence sources are records *of* the interfaces mapped earlier: Um/Uu procedures (NAS/RRC), S1-MME/N2 (S1AP/NGAP), S6a/Nudm (Diameter/SBI), MAP (2G/3G), and user-plane charging paths. Protocol semantics are Module 06 subjects; forensics treats their records as evidence classes with stated completeness.

## 8. Authentication and Security Mechanisms

Evidence integrity mechanisms (hashes, signed logs) are this lesson's "cryptography"; note they authenticate *records*, not subscribers - and must not be confused with AKA. The identity classes in evidence are the Module 02 register values; the forensic question is always "which class is this value, and how was it obtained?" Relationship to law: authorisation defines collection basis (Lesson 05 governance; jurisdiction specifics with counsel).

## 9. Attack Surface Analysis

- FA-1 Acquisition-authority surface.
- FA-2 Integrity/custody surface.
- FA-3 Completeness surface.
- FA-4 Class-labelling surface.
- FA-5 Minimisation/retention surface.
- FA-6 Method/reproducibility surface.
- FA-7 Clock/time surface (Lesson 04).
- FA-8 Reporting surface (adjectives beyond artefacts).
Each with an artefact control in §13.

## 10. Threat Model

- **Evidence adversaries:** tampering/contamination (FA-2), selective retention or filtering (FA-3/FA-5), mislabelling (FA-4), irreproducible method (FA-6), clock ambiguity (FA-7), overstatement (FA-8), unauthorised acquisition (FA-1).
- **Actor classes:** custodial insiders, external intruders into evidence stores, well-meaning analysts, and the original network adversaries whose actions are being examined (they shape evidence but do not control custody in the model).
- **Assumptions under test:** authority exists; storage access logged; originals preserved; arguments for absence documented; class labels applied; report claims bound to artefacts.
- **Privacy subjects:** subscribers and bystanders whose data appear in records - their rights are part of evidence governance, not an afterthought (Module 09 Lesson 04 PIA applies to the investigative activity).

## 11. Documented Vulnerabilities and Research

- **Established:** digital-forensic principles (authenticity/integrity/custody) are well-developed standards practice; telecom-specific sources map onto the course's verified interface families.
- **Documented class:** records and interconnection exposure incidents (TB-4/TB-5) whose investigation requires exactly these disciplines.
- **Demonstrated limits:** absence arguments fail without completeness; unsynchronised clocks corrupt timelines (Lesson 04).
- **Implementation-dependent:** every real custody chain and record retention scheme.
- **Negative:** no evidence class in this course reaches content or protected signalling phases; claims otherwise are lane errors.

## 12. Offensive Security Research Perspective

The adversarial skill is to attack one's own case: for every conclusion, ask which artefact supports it, which source would refute it, and what the absence argument's weakest link is. Records that survive artefact-first attack are reportable. No collection, interception, or tampering procedure is taught or implied.

## 13. Defensive Security Analysis

Controls per surface: authority register (FA-1); hash+custody logging (FA-2); completeness templates (FA-3); mandatory class labels (FA-4); retention/minimisation schedules (FA-5); frozen method descriptions + peer review (FA-6); time-synchronisation records (FA-7); report templates limiting adjectives (FA-8). Each is administrative-technical and auditable; none alters the underlying network security.

## 14. Detection and Mitigation

Detection of forensic-process failures: custody-log gaps, hash mismatches, completeness-template omissions, class-label audits, reproducibility replays. Mitigation: re-acquire under authority or exclude the affected analysis; never "repair" evidence after the fact. Reports state exclusions.

## 15. Research Exercise

1. Build the evidence register (§4.2) for a fictional incident: plan mismatch cell, P4 terminations, MME logs, one device log, one SDR sample file, charging record. Include limitation notes per item.
2. Write the completeness argument form for "no core associations for cell X in window W", including the control-query line.
3. Classify five values by identity class (subscription/equipment/network/temporary/concealed) from fictional labels.
4. List four controls that would have caught each of: unhashed sample file; unlabelled GUTI; retention shorter than the window; analysis without method record.

## 16. Example Scenarios

Fictional operator **Operator Fictional-01**; synthetic values only.

### Scenario A - Complete register

Six items registered with hashes (placeholders), basis references, custodian, retention, and limitation notes. Analysis findings each cite an item ID. **Lesson:** the register is the case skeleton.

### Scenario B - Integrity without completeness

A hash-verified subset of MME logs is offered as "no associations existed". Returned: integrity proven (hash), completeness unargued (retention window, second MME absent), absence claim withdrawn until argued. **Lesson:** the two properties are independent.

### Scenario C - Class mislabel

An equipment value is filed as a subscriber identity; the join claim built on it is withdrawn and refiled (Module 02 Lesson 05). **Lesson:** labels are evidence.

### Scenario D - Privacy handling

Incidental third-party data in a device log is identified, minimised under the PIA, retained under schedule, and access-listed. **Lesson:** forensic quality includes privacy governance.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Chain of custody | Signed chronological record of evidence control |
| Charging records | CDR/IPDR-class usage artefacts (Lesson 03) |
| Completeness argument | Source/retention/filter/control justification for absence claims |
| Evidence class | Source category (records, logs, device, RF, plan) |
| Identity class | Subscription/equipment/network/temporary/concealed label per value |
| Integrity hash | Cryptographic digest preserving file-state authenticity |
| Working copy | Analysis duplicate; originals untouched |

## 18. Technical Interview Questions

1. Define the five lifecycle stages and the property each protects.
2. Why are completeness and integrity independent? Give a failure example.
3. Which source class is decisive for anchoring, and why?
4. How do identity classes change the meaning of a join in records?
5. What is a control query and where does it belong?
6. Which evidence classes never reach content, and what does that imply for claims?
7. How does PIA logic apply to an investigation itself?

## 19. Knowledge Assessment

**Short answers:**

1. Name three evidence properties.
2. What does chain of custody record?
3. Which class is a GUTI?
4. What is the difference between metadata and content in this course's scope?

**Applied:**

5. Grade: (a) hash-recorded sample file with provenance; (b) "logs show nothing" without retention statement; (c) device log retained 90 days under PIA; (d) CDR joined to cell plan for timeline.
6. Write the custody log entry format (fictional) for transfer from storage to analyst workspace.

**Answer-key outline:** (1) Authenticity/integrity/completeness (with relevance/reproducibility). (2) Who held evidence, when, and under what access. (3) Temporary. (4) Metadata = event records; content = payload, outside course scope. (5) (a) valid with hash; (b) returned incomplete; (c) governed retention; (d) valid join with method note. (6) Date/time, item IDs, from/to custodian, reason, hash check result, signature fields.

## 20. Summary

Forensic fundamentals are evidence discipline: source classes with reach and limits, properties (authenticity, integrity, argued completeness, relevance, reproducibility), mechanisms preserving them (hashing, custody, minimisation, method records, review), identity-class labelling, and the metadata/content boundary. The evidence register template and failure register (FA-1..FA-8) carry the discipline forward into Lesson 02's records analysis and Lesson 04's timelines. No collection or interception procedure is part of this course.

## 21. Research References

**Standards and technical specifications (index pages verified against the official 3GPP specification archive)**

1. 3GPP TS 23.003, *Numbering, addressing and identification* (identity classes in records) - https://www.3gpp.org/ftp/Specs/html-info/23003.htm
2. 3GPP TS 36.413, *E-UTRAN; S1 Application Protocol (S1AP)* (record source semantics) - https://www.3gpp.org/ftp/Specs/html-info/36413.htm
3. 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)* - https://www.3gpp.org/ftp/Specs/html-info/38413.htm
4. 3GPP TS 24.301, *NAS protocol for EPS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24301.htm
5. 3GPP TS 24.501, *NAS protocol for 5GS; Stage 3* - https://www.3gpp.org/ftp/Specs/html-info/24501.htm

**Research context**

6. Digital-forensic principles and telecom evidence practice are general professional standards; cellular-specific incident records are reviewed with full, verified citations in Module 15. Legal frameworks for records access and interception are jurisdiction-specific (Module 11 Lesson 05 boundaries; counsel decides). No real record is reproduced in this course.

---
