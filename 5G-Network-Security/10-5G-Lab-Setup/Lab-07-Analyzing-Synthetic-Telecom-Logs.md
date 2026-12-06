# Lab 07: Analyzing Synthetic Telecom Logs

## 1. Learning Objectives

Learners will inspect fabricated telecom-style event records, describe source and schema limitations, compare timestamps using stated clock uncertainty, distinguish direct observations from inferences, and write a minimized findings note that avoids unsupported identity or causation claims.

## 2. Introduction

Telecom functions and supporting systems emit logs for different operational purposes. A record is shaped by the source's schema, event-generation logic, clock, retention, filtering, and export pipeline. This lab uses a small fictional table for offline reasoning only. It is not a real subscriber dataset, network log export, or protocol trace; no system is queried and no traffic is captured.

## 3. Technical Explanation

Log fields should be interpreted according to their source schema and event semantics. Similar field names across systems do not guarantee equivalent meaning. A timestamp can denote event time, ingestion time, or export time; timezone, precision, synchronization, and known clock drift affect comparisons. Missing or duplicate entries may result from filtering, aggregation, retries, rotation, delayed export, or pipeline behavior. A record's presence supports only a claim about that record unless source integrity and semantics establish more.

Correlation begins with a defined question and authorized scope. Compare documented fields and bounded time ranges while retaining original timestamps and stating any normalization. Temporal proximity, a shared synthetic label, or an event outcome alone does not establish a common transaction, device, subscriber, or cause. Record alternative explanations, missing evidence, confidence, and unknowns. Minimize sensitive fields in any report; never infer a person's identity, location, or behavior from the exercise.

## 4. Internal Working

The analyst labels the worksheet synthetic, records the supplied source descriptions and time caveats, and checks whether each row contains the fields needed for the bounded question. The analyst then makes a small timeline while preserving raw time labels, documents the clock uncertainty, and compares only explicitly permitted fictional keys. Observations and interpretations are written separately. A reviewer checks that the conclusion does not claim more than the provided schema and fictional records support. No log collection, system access, identity lookup, or external enrichment occurs.

## 5. Architecture Diagram

```mermaid
flowchart LR
  SRC1[AMF-LOG-DEMO<br/>Synthetic event rows] --> META[Schema, source meaning, time caveats]
  SRC2[SMF-LOG-DEMO<br/>Synthetic event rows] --> META
  META --> QC[Completeness and uncertainty review]
  QC --> TL[Bounded fictional timeline]
  TL --> OBS[Direct observations]
  OBS --> INF[Limited interpretation and alternatives]
  INF --> REPORT[Minimized findings note]
  REAL[Production systems / subscriber data] -. not accessed .-> SRC1
```

## 6. Protocols Involved

The fictional source-role labels refer conceptually to 5G Core functions such as AMF and SMF, but the dataset contains no actual 3GPP protocol messages or implementation-specific event schema. Real analysis may require the applicable 3GPP release, vendor documentation, source-generation semantics, and approved evidence-handling procedures. This worksheet is about log reasoning, not protocol decoding, live monitoring, or network access.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No telecom hardware, server, UE, SIM, network connection, or capture appliance is needed. Do not query or connect to any live or simulated network for this lab.

## 8. Software and Tools

Use a pencil, document editor, or offline spreadsheet to arrange the fictional rows and record findings. No log collector, SIEM, database, packet analyzer, cloud service, or external analysis service is required. Do not upload course data or use production exports. If separately authorized evidence analysis is performed in another context, follow that activity's scope, provenance, access controls, and handling policy; this lab does not authorize it.

## 9. Real-World Applications

Authorized log analysis supports service troubleshooting, operational health review, incident response, and validation of telemetry pipelines. Understanding schema and clock limitations helps teams avoid false alarms and misleading cross-source correlations. Production conclusions require authorized sources, correct event semantics, completeness context, privacy review, and often corroborating evidence. A training worksheet cannot establish the state of a real network or subscriber.

## 10. Security Risks

Operational logs can expose subscriber identifiers, credentials, topology, addresses, timing, location-related data, and communication patterns. Risks include unauthorized access or retention, re-identification through combinations of fields, altered or incomplete evidence, clock misalignment, schema drift, mistaken correlation, and overclaiming causation. Synthetic examples can also be mistaken for real records if their fictional status is not clear. This exercise avoids identifiers, routable values, and production-derived data.

## 11. Detection and Defense

Collect only authorized, necessary records; document provenance, schemas, time sources, transformations, completeness, and retention. Restrict access, protect storage, redact reports, and preserve originals where policy requires. Validate parsers and schemas using reviewed tools in controlled environments. Keep raw and normalized times distinguishable and state clock uncertainty. Compare only documented keys within a justified time window, consider alternative explanations, and seek review for consequential conclusions. Treat real records encountered outside scope as a stop condition and follow the data owner's handling process.

## 12. Practical Lab

**Objective:** Analyze a tiny fictional log table for schema limitations, time uncertainty, and the strength of a proposed event association.

- **Required hardware:** Paper worksheet or offline computer; no network hardware.
- **Required software:** Text editor or spreadsheet; no live collection or analysis platform.
- **Architecture:** Follow the source metadata → quality review → bounded comparison → minimized report workflow in Section 5.
- **Setup requirements:** Use only the invented case `LOG-REVIEW-DEMO`, source labels `AMF-LOG-DEMO` and `SMF-LOG-DEMO`, and the rows below. The labels are fictional worksheet tokens, not actual function logs, subscriber IDs, addresses, or events. Do not supplement them with real or production-derived information.
- **Safe instructions:** Review this fictional table: `ROW-DEMO-01 | AMF-LOG-DEMO | event_time=10:00:00Z | event_label=registration-context-established | correlation_token=FLOW-DEMO-A`; `ROW-DEMO-02 | SMF-LOG-DEMO | event_time=10:00:03Z | event_label=session-request-recorded | correlation_token=FLOW-DEMO-A`; `ROW-DEMO-03 | AMF-LOG-DEMO | event_time=10:00:05Z | event_label=exported-health-summary | correlation_token=not-provided`. The mock metadata states that AMF and SMF clocks may each differ by up to 4 seconds; source schemas are illustrative only; row completeness and event-generation rules are unknown. Record provenance (fictional worksheet), field meanings known/unknown, raw timestamps, stated clock uncertainty, possible relationship, at least one alternative explanation, confidence, and claims that cannot be made. Write a three-sentence findings note using no person or real service names. Do not collect logs, access systems, resolve tokens, correlate external datasets, or contact any network.
- **Expected output:** An annotated source/field table, a timeline retaining the supplied time values and uncertainty, and a concise note separating observation, possible interpretation, and unknowns.
- **Analysis questions:** Is the three-second difference meaningful when each source may drift by up to four seconds? Does a shared fictional token prove the rows describe the same underlying transaction? What do unknown completeness and event-generation rules prevent you from claiming? Which additional authorized schema or clock documentation would help in a real investigation?
- **Troubleshooting:** If the timeline appears exact, restate the clock caveat and avoid treating ordering as certain. If a field's semantics are unspecified, mark it unknown rather than inventing a definition. If real log data appears, stop and follow the responsible instructor or data owner's handling process; do not copy, enrich, or redistribute it.
- **Security lessons learned:** Logs are source-specific and potentially sensitive. Provenance, schema, completeness, clocks, minimization, and cautious correlation are essential even in offline analysis.

## 13. Example Scenarios

A learner notices two fictional rows share `FLOW-DEMO-A` and occur three seconds apart, then writes that one subscriber completed a session. Review identifies that the token is only a worksheet label, each source clock may drift by four seconds, the schema is illustrative, and completeness is unknown. The learner revises the finding to state only that the supplied fictional rows contain those labels and times; whether they describe one transaction remains undetermined.

## 14. Important Terminology

Event log, source schema, event semantics, provenance, completeness, event time, ingestion time, clock uncertainty, time normalization, correlation token, observation, inference, alternative explanation, confidence, and data minimization.

## 15. Research References

- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*: https://csrc.nist.gov/pubs/sp/800/86/final
- NIST SP 800-92, *Guide to Computer Security Log Management*: https://csrc.nist.gov/pubs/sp/800/92/final
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- Applicable organizational evidence-handling, privacy, logging, and retention policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. Why must log fields be interpreted according to their source schema?
2. How do clock uncertainty and event-time semantics affect cross-source comparisons?
3. Why is a shared correlation token not automatically proof of a shared real-world event?
4. How would you present a plausible relationship without overstating confidence?

## 17. Knowledge Check

1. Does a three-second timestamp difference prove event ordering when each clock may drift by four seconds? **Answer:** No; the uncertainty exceeds the observed offset.
2. Does a matching label alone prove two log rows describe one real transaction? **Answer:** No; source semantics and a validated correlation basis are required.
3. Should raw times be discarded after normalization? **Answer:** No; preserve raw values and document transformations and uncertainty.
4. Does this lab use production logs or access a network? **Answer:** No; the records are fictional and analysis is offline.

## 18. Summary

Telecom logs reflect source-specific schemas, clocks, collection choices, and completeness limitations. Sound analysis preserves raw values, documents uncertainty, compares only justified fields, and separates observation from inference. This lab uses clearly fictional rows offline and makes no claims about real subscribers, systems, or events.