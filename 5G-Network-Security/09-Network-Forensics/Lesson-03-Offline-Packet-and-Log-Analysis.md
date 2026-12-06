# Lesson 03: Offline Packet and Log Analysis

## 1. Learning Objectives

Learners will prepare packet and log evidence for offline review, assess provenance and completeness, compare records without overclaiming correlation, document transformations and uncertainty, and produce a concise findings report using synthetic data.

## 2. Introduction

Packet captures and event logs can provide complementary views of network activity. Captures contain packets visible at a particular point; logs record selected events according to source-specific rules. Neither is necessarily complete, synchronized, or authoritative by itself. This lesson emphasizes forensic workflow and cross-source reasoning. Protocol dissection fundamentals are covered elsewhere in the course. All exercises here use fabricated offline records; live collection and unauthorized system access are out of scope.

## 3. Technical Explanation

A PCAP/PCAPNG may be affected by capture point, interface selection, filters, sampling, buffer loss, truncation, encryption, tunneling, and asymmetric routing. A log may omit events by design, aggregate them, delay finalization, rotate before collection, or use a different clock. File timestamps may reflect export or copy time rather than event time. Formats can be transformed by collection or ingestion pipelines, and duplicate records may arise from retries or repeated exports.

Before interpreting, record provenance, authorization/scope, source, format, size, hash, collection method, tool versions, and known filtering or transformations. Preserve the source and conduct analysis on a controlled working copy. Inspect file integrity, time coverage, packet counts or log row counts, truncation/loss indicators, schema, timestamp precision, timezone, and clock quality. Maintain original timestamp values alongside any normalized values.

Cross-source analysis should use a stated question and bounded time range. Compare only documented fields, account for clock uncertainty and capture coverage, and record the basis and confidence of each association. An IP address, port, tunnel identifier, timestamp, or event label alone rarely proves common identity or causation. Reports should distinguish direct observations, interpretations, alternative explanations, and unknowns.

## 4. Internal Working

An authorized case owner defines scope and permitted sources. The collector transfers synthetic or authorized originals through approved channels and documents receipt. The analyst verifies hashes where applicable, creates a working copy, reviews metadata and completeness, and records the analysis environment and tools. The analyst builds a source table, aligns time only with documented assumptions, compares selected events, and notes gaps and conflicts. A reviewer checks the reasoning, privacy exposure, and claims before a minimized report is stored under policy. Originals, working products, and derived exports remain distinguishable throughout.

## 5. Architecture Diagram

```mermaid
flowchart LR
  AUTH[Authorized scope and question] --> SRC[Offline PCAP and log originals]
  SRC --> PROV[Provenance, hashes, source metadata]
  PROV --> COPY[Controlled working copies]
  COPY --> QC[Completeness, clocks, schemas, transformations]
  QC --> OBS[Protocol/log observations]
  OBS --> CORR[Bounded cross-source comparison]
  CORR --> LIMIT[Alternatives, confidence, unknowns]
  LIMIT --> REPORT[Reviewed minimized findings]
  REPORT --> STORE[Access-controlled retention]
```

## 6. Protocols Involved

Depending on the synthetic or authorized dataset, packet evidence may represent Ethernet, IP, TCP/UDP, HTTP/2, NAS, NGAP, PFCP, GTP-U, SIP/IMS, or DNS. Logs may originate from network functions, firewalls, operating systems, or observability pipelines. Interpret protocol fields using applicable 3GPP and IETF specifications and the relevant release, but remember that protocol understanding does not validate capture provenance, completeness, or identity mapping. A log schema and its event-generation semantics are essential context.

## 7. Hardware Involved

Offline review requires a computer with sufficient storage and access controls; encrypted storage is appropriate for sensitive authorized evidence. A segregated or virtual analysis environment can reduce risk when handling untrusted files. No radio, capture appliance, or live telecom equipment is needed. Avoid copying evidence to unmanaged devices or removable media without explicit policy approval.

## 8. Software and Tools

For synthetic PCAP files, Wireshark or `tshark` can inspect packets offline; a text or spreadsheet tool can inspect fabricated logs. Approved hash utilities and case-management tools can record integrity and custody. Use trusted, current software, document versions and settings, and avoid public upload or online analysis services. Do not start live capture, connect to production networks, run active probes, or process real subscriber data for this lesson.

## 9. Real-World Applications

Offline packet and log review supports authorized incident response, outage investigation, protocol troubleshooting, and validation of telemetry pipelines. Combining records can reveal whether observations are consistent across sources, expose blind spots, and guide additional authorized collection. Clear limits and reproducible steps help engineering, security, privacy, and legal reviewers assess the result.

## 10. Security Risks

Risks include privacy exposure, evidence alteration, malicious or malformed files targeting analysis tools, incomplete capture mistaken for absence of activity, timestamp mismatch, duplicate or reordered events, biased filters, incorrect protocol classification, and false correlation. Logs and captures may contain credentials, subscriber identifiers, network topology, addresses, or location-related metadata. Normalization can conceal meaningful differences if originals are not retained, and reports can overstate conclusions from weak matches.

## 11. Detection and Defense

Obtain only authorized, scoped, necessary evidence. Record provenance, hashes, transfer history, source clocks, collection points, filters, schemas, and tool versions. Preserve originals and analyze copies in a controlled environment. Check capture truncation, packet loss, time bounds, log gaps, duplicate rows, sampling, and schema changes. Keep raw and normalized timestamps side by side and state the clock uncertainty. Bound correlations by documented keys and justified tolerance; consider alternative causes and missing evidence. Restrict access, redact reports, minimize retention, and obtain peer review for consequential conclusions.

## 12. Practical Lab

**Objective:** Review a fabricated offline packet summary and event log to evaluate provenance, time alignment, and the strength of a proposed correlation.

- **Required hardware:** Computer or paper worksheet; no network hardware.
- **Required software:** Spreadsheet or document editor; optional Wireshark only if a separately supplied synthetic PCAP is available.
- **Architecture:** Follow the evidence-quality and cross-source workflow in Section 5.
- **Setup requirements:** Use the invented summary below; no live capture, network connection, or real-world data is needed. Treat all labels and times as fictional.
- **Safe instructions:** Case `CASE-OFFLINE-DEMO` includes a synthetic packet-summary record `PKT-A` with event time `12:00:02Z`, capture-point label `LAB-EDGE-DEMO`, and note `capture started 12:00:00Z; dropped-packet count unavailable`; a fictional log record `LOG-B` with event time `12:00:04Z`, source `NF-DEMO`, and outcome `accepted`; and a mock export note that the log clock may differ by up to 5 seconds. Record source/provenance, coverage, known gaps, raw timestamps, permissible comparison, uncertainty, alternative explanation, and what cannot be concluded. Prepare a short findings paragraph without naming any person or real service. Do not capture or query a network.
- **Expected output:** An evidence-quality worksheet and a concise statement separating observation, possible correlation, and unknowns.
- **Analysis questions:** Is the two-second offset meaningful given the stated clock uncertainty? Does an accepted log event prove the packet and log describe the same transaction? What does the missing drop count prevent you from claiming? What additional authorized metadata would improve confidence?
- **Troubleshooting:** If the record times appear to align exactly after normalization, retain the original values and reconsider the stated clock uncertainty; do not silently infer causation from a time match.
- **Security lessons learned:** Offline review still requires authority, provenance, completeness checks, controlled transformations, privacy protection, and cautious correlation.

## 13. Example Scenarios

A fictional outage review finds a packet summary and a service log within seconds of each other. The capture has no documented drop count, and the log clock is known only within a broad tolerance. The analyst reports that both sources show activity in a similar interval but cannot establish a shared transaction. The case owner requests clock documentation and an approved aggregate health record rather than a broader subscriber-level export.

## 14. Important Terminology

PCAP, PCAPNG, event log, provenance, hash, capture point, completeness, truncation, packet loss, schema, source clock, time normalization, correlation, observation, inference, uncertainty, and working copy.

## 15. Research References

- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*: https://csrc.nist.gov/pubs/sp/800/86/final
- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/
- Wireshark Display Filter Reference: https://www.wireshark.org/docs/dfref/
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 29.244, *Interface between the Control Plane and the User Plane nodes*: https://www.3gpp.org/dynareport/29244.htm
- IETF RFC 9113, *HTTP/2*: https://www.rfc-editor.org/rfc/rfc9113
- Applicable organizational evidence-handling, privacy, and retention policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. What checks should be completed before interpreting a packet capture and log together?
2. How do capture-point and clock limitations affect a correlation claim?
3. Why should original timestamps and transformed timestamps both be preserved?
4. How would you report a plausible but unconfirmed relationship between two records?

## 17. Knowledge Check

1. Does a matching time window prove two records describe the same event? **Answer:** No; clock quality, source semantics, and a documented correlation key matter.
2. Does the absence of packets in a capture prove that no traffic occurred? **Answer:** No; capture coverage, filters, loss, and collection point may explain absence.
3. Should analysis transformations be documented and reproducible? **Answer:** Yes; preserve originals and record steps, settings, and tools.
4. Is live capture required for this exercise? **Answer:** No; it is synthetic and offline.

## 18. Summary

Offline packet and log analysis combines disciplined evidence handling with cautious technical comparison. Provenance, completeness, schema, timestamps, capture point, and transformation history constrain what can be concluded. Analysts should preserve originals, minimize sensitive data, document uncertainty, and avoid treating temporal proximity as proof of identity or causation.