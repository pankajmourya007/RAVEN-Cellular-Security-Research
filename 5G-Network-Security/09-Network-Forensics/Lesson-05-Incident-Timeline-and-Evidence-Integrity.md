# Lesson 05: Incident Timeline and Evidence Integrity

## 1. Learning Objectives

Learners will explain how evidence integrity checks and custody records support a forensic review, build a source-aware incident timeline while preserving original timestamps, distinguish event time from collection and export time, account for clock uncertainty and missing data, and communicate conclusions with appropriate confidence using fabricated offline evidence.

## 2. Introduction

An incident timeline is an analytical aid, not a direct view of everything that happened. It organizes observations from records whose clocks, coverage, semantics, and integrity may differ. Integrity checks can help detect changes to evidence after a known point, while provenance and chain of custody document where evidence came from and how it was handled. None of these alone proves that a source was accurate, complete, or lawfully obtained. This lesson uses invented records only and requires no live system access.

## 3. Technical Explanation

Evidence integrity is supported by preserving originals, recording acquisition details, controlling access, documenting transfers, and using cryptographic hashes where appropriate. A hash can show that a file's bytes match a previously recorded digest under the same algorithm; it does not validate the truth of its contents, the source's clock, or the authority of collection. Hashes should be computed and recorded through approved procedures, with algorithm, tool/version, time, operator, and file identity documented. Any transformation produces a derived item that should be separately identified and, when policy requires, hashed and linked to its source.

A timeline may combine event timestamps from network functions, device or application logs, capture tools, charging systems, and case-management records. These can represent event occurrence, record creation, receipt, export, or file modification time. They may use different time zones, precision, clock synchronization states, and delay. Preserve source values exactly; add normalized timestamps in a separate field and document timezone, conversion, offset, and estimated uncertainty. Do not silently sort by export time as if it were event time.

Represent uncertain event times as intervals or annotate the stated tolerance, rather than inventing precision. Where uncertainty intervals overlap, ordering may be indeterminate. Missing records do not establish that an event did not occur: collection scope, filters, logging policy, packet loss, retention, system outage, and delayed ingestion can explain gaps. Duplicate records can arise from retries or repeated exports. Timeline entries should identify source, provenance, event semantics, time basis, integrity/custody status, observation, uncertainty, and any inference separately.

## 4. Internal Working

The authorized case owner defines a question, scope, permitted sources, and time range. The custodian documents acquisition, source identity, integrity checks, and transfer. The analyst verifies receipt against expected manifests and hashes where available, preserves originals, and works from controlled copies. Source metadata and clock limitations are recorded before normalization. The analyst builds a table retaining raw timestamps alongside normalized values and uncertainty, marks duplicate or conflicting entries, and records the basis for ordering. A reviewer tests alternative explanations, checks transformations and integrity references, and ensures the report distinguishes observed events from inferred sequence. Outputs are minimized, access-controlled, and retained or deleted under policy.

## 5. Architecture Diagram

```mermaid
flowchart LR
  AUTH[Authorized case scope] --> ACQ[Approved evidence acquisition]
  ACQ --> CUST[Provenance and custody record]
  ACQ --> HASH[Integrity digest / manifest]
  CUST --> PRES[Preserved originals, controlled copies]
  HASH --> PRES
  PRES --> META[Source semantics, clock and coverage review]
  META --> TIME[Raw times plus documented normalization / uncertainty]
  TIME --> TL[Source-aware incident timeline]
  TL --> REVIEW[Peer review: gaps, alternatives, confidence]
  REVIEW --> REPORT[Minimized findings and limitations]
  REPORT --> RET[Controlled retention / deletion]
```

## 6. Protocols Involved

Incident timelines may draw on records concerning 5GS registration and mobility, NGAP and NAS signaling, PFCP session management, GTP-U traffic, IMS/SIP events, charging records, IP flows, and operating-system or observability logs. These sources differ in event-generation semantics and visibility. Relevant specifications include 3GPP TS 23.501 and TS 23.502 for 5GS architecture and procedures, TS 33.501 for security, and applicable protocol-specific standards. Protocol familiarity does not establish evidence completeness, integrity, or clock accuracy; use the relevant release and source data dictionary.

## 7. Hardware Involved

Original evidence may be held in provider systems, approved capture storage, or case repositories. Analysis should occur on an access-controlled workstation or isolated environment with protected storage and reliable timekeeping. No live network, telecom device, radio, or acquisition appliance is required for this exercise. All files and events are represented as fictional worksheet entries.

## 8. Software and Tools

Use a spreadsheet or document editor for the synthetic timeline. In authorized professional work, use approved case-management, hash, and forensic tools; record tool versions, settings, and outputs as policy requires. Preserve source files, restrict access, avoid unapproved conversions, and do not upload evidence to public services. This lesson does not require opening packet captures or connecting to any network. Do not run tools against production systems or real subscriber data.

## 9. Real-World Applications

Defensible timelines support incident response, outage analysis, fraud investigations, and regulated inquiries by making chronology, evidence gaps, and confidence visible. Integrity and custody documentation helps reviewers understand whether items remained consistent after acquisition and how analytical products were derived. A carefully qualified timeline can guide additional authorized collection without overstating causation or assigning personal responsibility from ambiguous records.

## 10. Security Risks

Risks include evidence alteration, mistaken source attribution, over-reliance on a matching hash, clock drift, timezone mistakes, confusion between event and export times, hidden transformations, missed duplicates, false ordering, and treating absence of a log entry as proof of absence. Timeline outputs can contain sensitive identifiers and operational details. A polished visualization may imply certainty that the underlying records do not support, and broad retention or sharing increases privacy and breach exposure.

## 11. Detection and Defense

Document authority and scope before acquisition. Preserve originals and record source, collector, method, time, tool/version, hashes, transfers, access, and transformations. Validate hashes against a known manifest and record the precise comparison point; investigate mismatches rather than overwriting evidence. Keep derived files distinct from originals. For timelines, record event semantics, clock source, timezone, precision, known offset, uncertainty, coverage, and export/ingest delay. Retain raw timestamps and explain every normalization. Mark ambiguous ordering, gaps, and duplicates; compare independent sources only with justified keys and bounded windows. Use peer review, minimize report content, and apply access, retention, and deletion controls.

## 12. Practical Lab

**Objective:** Build a miniature incident timeline from fabricated evidence while assessing byte-integrity status, custody notes, and timestamp uncertainty.

- **Required hardware:** Computer or paper worksheet; no network or telecom equipment.
- **Required software:** Spreadsheet or document editor; no hash utility is required because the digest values below are supplied as fictional metadata.
- **Architecture:** Follow the preserve, validate, normalize, timeline, and review flow in Section 5.
- **Setup requirements:** Work offline with invented case `CASE-TIME-DEMO`, source labels `LOG-DEMO-A` and `EVENT-DEMO-B`, and fabricated timestamps only. The supplied integrity status is part of the exercise and is not a real cryptographic digest.
- **Safe instructions:** Review these mock entries: (1) `LOG-DEMO-A`, event time `09:10:00Z`, stated clock uncertainty ±120 seconds, exported at `09:30:00Z`; custody note records collector `ROLE-A`, transfer to `ROLE-B`, and a fictional SHA-256 manifest comparison marked “match at receipt”; (2) `EVENT-DEMO-B`, event time `09:11:00Z`, stated clock uncertainty ±30 seconds, received at `09:20:00Z`, with no independent hash manifest; (3) a mock ingestion note says one source can be delayed by up to 3 minutes and duplicate delivery is possible. Make a table with raw time, event meaning, receipt/export time, uncertainty, integrity/custody status, any normalized time (if used), and observation/inference labels. Decide which orderings are certain, possible, or indeterminate. Do not calculate or claim a real hash, alter files, access any system, or introduce real records.
- **Expected output:** A synthetic evidence-integrity/custody checklist, a timeline table preserving source times, and a concise finding that explicitly states uncertainty and unknowns.
- **Analysis questions:** Does the manifest match establish that the event content is true? Can the nominal one-minute separation establish event order given clock uncertainties? How does possible delivery delay affect the timeline? What does the missing manifest for the second source prevent you from claiming?
- **Troubleshooting:** If a spreadsheet sorts entries into a precise sequence, keep the raw times visible and annotate uncertainty intervals; mark order indeterminate where intervals overlap. Never replace a supplied mismatch or missing status with an assumption.
- **Security lessons learned:** Integrity evidence, provenance, custody, clock quality, and cautious reasoning work together; none alone proves truth or causation.

## 13. Example Scenarios

A fictional outage review compares two synthetic events whose nominal times are one minute apart. One record has a documented hash match at receipt but a broad source-clock tolerance; the second has no independent manifest and may have delayed delivery. The analyst reports that both records are consistent with activity during an overlapping interval but cannot establish their exact order or a causal relationship. The report states the integrity comparison's scope and requests only authorized clock and ingestion documentation if the question requires greater precision.

## 14. Important Terminology

Incident timeline, evidence integrity, cryptographic hash, manifest, provenance, chain of custody, original, working copy, derived item, event time, receipt time, export time, normalization, clock offset, uncertainty interval, completeness, duplicate, observation, inference, and confidence.

## 15. Research References

- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*: https://csrc.nist.gov/pubs/sp/800/86/final
- NIST SP 800-61 Rev. 2, *Computer Security Incident Handling Guide*: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- NIST FIPS 180-4, *Secure Hash Standard (SHS)*: https://csrc.nist.gov/pubs/fips/180-4/upd1/final
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- Applicable organizational evidence-handling, incident response, privacy, and retention policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. What does a matching cryptographic hash establish, and what does it not establish?
2. How should event time, receipt time, and export time be represented in a timeline?
3. What is the correct approach when timestamp uncertainty intervals overlap?
4. How can an analyst report missing records without implying that an event did not occur?

## 17. Knowledge Check

1. Does a matching hash prove that evidence is accurate or complete? **Answer:** No; it supports byte comparison to a known digest, not truth or completeness.
2. Should normalized timestamps replace the original source values? **Answer:** No; preserve originals and document normalization separately.
3. Can records with overlapping clock-uncertainty intervals always be placed in a definite order? **Answer:** No; the ordering may be indeterminate.
4. Does the absence of an event in a log prove it never happened? **Answer:** No; coverage, filters, retention, outages, and source semantics may explain the gap.

## 18. Summary

Reliable incident timelines combine careful evidence integrity and custody practices with source-aware time analysis. Hashes, manifests, and custody records provide bounded assurances, not proof that data is true, complete, or authorized. Preserve original timestamps, document transformations and uncertainty, identify gaps and alternative explanations, and report only the sequence and conclusions the evidence supports. The exercise is fictional and offline.