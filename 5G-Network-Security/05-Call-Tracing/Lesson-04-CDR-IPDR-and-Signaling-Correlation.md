# Lesson 04: CDR, IPDR, and Signaling Correlation

## 1. Learning Objectives

Learners will distinguish CDRs, IPDRs, and signaling traces; describe common correlation keys and their limitations; build a synthetic event timeline with timestamp uncertainty; and document authorized, privacy-preserving findings without treating records as conclusive proof of human activity.

## 2. Introduction

Telecom investigations and service assurance often consult multiple record types. A Call Detail Record (CDR) summarizes selected call or charging attributes; an IP Detail Record (IPDR) summarizes selected IP service or flow attributes; signaling traces capture protocol events at a particular observation point. These are not interchangeable, and field names, semantics, precision, and retention differ by operator and system. Correlation is a method for testing a scoped hypothesis, not a license to access unrelated subscriber data.

## 3. Technical Explanation

A CDR may describe a communication session with selected timestamps, service identifiers, duration, direction, result, or charging attributes. An IPDR may describe a data session or flow using network-specific fields such as address, byte counts, or interval. Neither record format is universally identical. Signaling records may show registration, call setup, release, or mobility messages, but visibility depends on capture point, encryption, filters, and retention.

Correlation may use pseudonymous subscriber/session keys, SIP Call-ID or dialog context, charging identifiers, network session identifiers, IP/port tuples, and time windows. Each key has scope and lifecycle limits: identifiers may be reused, translated, truncated, or available only within one domain. NAT, proxies, roaming, clock drift, time-zone conversion, delayed record finalization, and partial captures can break naive joins. A matching timestamp alone is weak evidence, especially with coarse precision or busy systems.

Sound analysis documents provenance, authorization, schema meaning, time source, precision, and known gaps for every source. It normalizes timestamps transparently, preserves original values, uses the minimum necessary fields, and records alternative explanations. Findings should separate directly observed facts, correlation results, and conclusions. A record does not alone prove who used a device, what was said, exact location, or intent.

## 4. Internal Working

An analyst starts with an authorized question and defines the smallest relevant population and time interval. Each record source is validated for origin, integrity, schema, retention, and clock basis. A synthetic or authorized join is performed using stable, documented keys where available, supplemented by bounded time windows and contextual fields. The analyst checks for duplicates, missing intervals, delayed events, timezone offsets, and identifier scope. Results are reviewed for false matches and privacy impact before being summarized and retained under policy.

## 5. Architecture Diagram

```mermaid
flowchart LR
  SIP[SIP / IMS signaling events] --> NORM[Document schemas, clocks, provenance]
  CDR[CDR records] --> NORM
  IPDR[IPDR / data-session records] --> NORM
  NORM --> JOIN[Scoped correlation using approved keys and time bounds]
  JOIN --> QA[Validate gaps, duplicates, ambiguity, alternate explanations]
  QA --> FIND[Findings: facts, inferences, limitations]
  FIND --> REPORT[Access-controlled, minimized report]
  AUTH[Authorization and purpose] --> JOIN
  AUTH --> REPORT
```

## 6. Protocols Involved

Call records may reflect IMS/SIP and charging procedures described in 3GPP TS 32-series specifications; IMS call control is covered by TS 24.229 and TS 23.228. IP sessions and 5G system context are described in TS 23.501/23.502. IETF SIP (RFC 3261) and IP transport protocols can provide fields visible in traces. CDR/IPDR schemas are operator- and application-specific; consult the data dictionary and applicable charging specifications rather than assuming universal field meanings.

## 7. Hardware Involved

Record generation and storage may involve IMS nodes, charging systems, packet-core functions, mediation platforms, data warehouses, and secure analyst workstations. Systems require access controls, protected storage, accurate time synchronization, audit trails, and backup/deletion controls. The lab uses only local synthetic CSV/text records and requires no network hardware.

## 8. Software and Tools

Use a local spreadsheet or script to join synthetic tables; use offline protocol analyzers only for synthetic or explicitly authorized traces. Preserve source files, hash them when evidence handling requires, and restrict copies. Do not query production subscriber databases, use public lookup services, upload records to external tools, or correlate real people for an unapproved purpose.

## 9. Real-World Applications

Authorized record correlation supports billing disputes, service-quality investigation, fraud detection, incident response, and lawful investigations subject to policy and legal authority. CDR/IPDR analytics can also support aggregate capacity planning when identifiers are minimized. Results inform operational decisions but should be reviewed in light of each system's record-generation rules and limitations.

## 10. Security Risks

Risks include unauthorized access to communication metadata, overbroad queries, data exfiltration, record tampering, false matches, inaccurate time conversion, and retention beyond purpose. Joins can re-identify pseudonymous records or expose relationships and usage patterns. Incomplete datasets can create misleading narratives; precise-looking timestamps do not guarantee accurate clocks or synchronized sources.

## 11. Detection and Defense

Require documented authorization and case scope before access; apply least privilege and query auditing; encrypt records; minimize fields and retention; protect data dictionaries and join mappings; and segregate identity resolution from routine analytics. Validate time synchronization, schema versions, and record completeness. Monitor bulk exports and unusual query patterns. Peer-review high-impact conclusions and explicitly report uncertainty, alternative explanations, and gaps.

## 12. Practical Lab

**Objective:** Correlate three tiny synthetic datasets (CDR, IPDR, and signaling events) while documenting ambiguity and limits.

- **Required hardware:** Computer only.
- **Required software:** Spreadsheet or local script/editor; optional offline viewer for a synthetic trace.
- **Architecture:** Use the correlation workflow in Section 5.
- **Setup requirements:** Create fictitious records using labels such as `CASE-DEMO`, `SESSION-A`, and `USER-X`; use timestamps explicitly marked UTC and no real addresses, phone numbers, or subscriber IDs.
- **Safe instructions:** Join a mock CDR, mock IPDR, and synthetic SIP event list using a documented fictional session key and a bounded time window. Preserve original timestamps alongside normalized values. Mark unmatched and ambiguous rows. Write a finding separating observed fields, correlated events, and unknowns. Do not access production systems, identify people, or infer physical location.
- **Expected output:** A reproducible correlation table, join rationale, discrepancy notes, and a short privacy-minimized finding with confidence limitations.
- **Analysis questions:** Which keys are scoped to one system? How do clock drift and delayed records affect matching? What alternate explanation could produce the same join? Which fields can be omitted from the report?
- **Troubleshooting:** If a join produces multiple matches, do not force a unique answer; report ambiguity and seek authorized context. If timestamps disagree, retain source values and state the conversion method.
- **Security lessons learned:** Authorization, data minimization, schema validation, clock quality, and cautious inference are essential to defensible correlation.

## 13. Example Scenarios

A fictional SIP event and CDR share a session reference, while an IPDR has a matching interval but only a coarse timestamp. The analyst treats the CDR/signaling match as stronger within the documented schema, notes that the IPDR association is plausible but not unique, and excludes unnecessary fields from the report. No claim is made about a human participant or exact location.

## 14. Important Terminology

CDR, IPDR, signaling trace, mediation, schema, data dictionary, correlation key, join, timestamp precision, clock drift, time zone, NAT, provenance, completeness, false match, and confidence limitation.

## 15. Research References

- 3GPP TS 32.240, *Charging architecture and principles*: https://www.3gpp.org/dynareport/32240.htm
- 3GPP TS 32.298, *Charging; Charging Data Record (CDR) parameter description*: https://www.3gpp.org/dynareport/32298.htm
- 3GPP TS 24.229, *IP multimedia call control protocol based on SIP and SDP; Stage 3*: https://www.3gpp.org/dynareport/24229.htm
- 3GPP TS 23.228, *IP Multimedia Subsystem (IMS); Stage 2*: https://www.3gpp.org/dynareport/23228.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- IETF RFC 3261, *SIP: Session Initiation Protocol*: https://www.rfc-editor.org/rfc/rfc3261

## 16. Interview Questions

1. How do CDRs, IPDRs, and signaling traces differ?
2. What makes a correlation key reliable or unreliable across systems?
3. How can timestamp precision and clock drift cause false correlations?
4. What must a defensible report say about uncertainty and alternative explanations?

## 17. Knowledge Check

1. Do all operators use identical CDR/IPDR schemas? **Answer:** No; field definitions and formats vary by system and deployment.
2. Is a timestamp match by itself conclusive? **Answer:** No; clock quality, precision, volume, and other context matter.
3. Does a correlated record set prove who spoke or what was said? **Answer:** No; it supports only conclusions warranted by the records and their limitations.

## 18. Summary

CDRs, IPDRs, and signaling traces describe different aspects of network activity and require schema-aware, authorized correlation. Time quality, identifier scope, missing data, and privacy impact must be considered. Defensible findings minimize data and distinguish observations from inferences and unresolved ambiguity.