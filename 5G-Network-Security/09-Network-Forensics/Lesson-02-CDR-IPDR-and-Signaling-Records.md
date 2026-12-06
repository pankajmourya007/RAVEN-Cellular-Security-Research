# Lesson 02: CDR, IPDR, and Signaling Records

## 1. Learning Objectives

Learners will distinguish CDRs, IPDRs, and signaling records by purpose and typical semantics, identify source and correlation limitations, assess privacy and integrity requirements, and analyze a fictional offline record set without identifying real people or reconstructing real communications.

## 2. Introduction

Telecom providers generate many kinds of records for charging, operations, security, service assurance, and regulatory purposes. A Call Detail Record (CDR), IP Detail Record (IPDR), or signaling event record is not a universal account of a communication. Schemas, definitions, retention, and collection points vary across services and providers. These records may contain sensitive identifiers, timing, routing, service, and location-related metadata. This lesson focuses on cautious interpretation and authorized evidence handling, not access to subscriber records or real-world tracing.

## 3. Technical Explanation

A CDR commonly summarizes selected attributes of a voice or other chargeable service event. Depending on service and implementation, fields may describe event type, start/end or duration, outcome, charging context, and pseudonymous or service identifiers. An IPDR may summarize selected IP-session or data-service attributes, such as a session interval, volume, address or service context, subject to the source system's schema. Signaling records capture selected control events and procedure outcomes from network functions or interfaces. They may reflect attempts, state transitions, or responses, not necessarily user intent or a completed service.

These categories are not interchangeable. Charging records are generated for charging/accounting purposes; signaling logs support operation and protocol procedures; IPDR schemas and usage semantics differ by provider. A missing record may mean no event, a collection gap, sampling, retention expiry, failed export, or a different record-generation rule. A present record may be delayed, duplicated, transformed, truncated, or tied to a temporary identifier whose mapping has changed.

Correlation may use time windows, event types, session references, network-function identifiers, or authorized pseudonymous keys. It must preserve each source's original values and document transformations, clock basis, granularity, and join assumptions. Correlation is a hypothesis-strengthening method, not proof of identity, content, causality, or human action. Analysts should state what the records establish and what remains unknown.

## 4. Internal Working

An authorized case owner defines the question, legal/policy basis, population, time range, and permitted sources. A collector obtains only necessary records and documents source, schema/version, query or export scope, collection time, time zone, known clock conditions, and integrity. Analysts inspect field definitions and provenance before comparing records. They preserve original timestamps, normalize only in a documented working copy, and record join keys and tolerances. Results are reviewed for alternate explanations, data quality, privacy impact, and potential false matches. Reports minimize identifiers and distinguish direct record observations from inferences; raw records remain access-controlled under retention policy.

## 5. Architecture Diagram

```mermaid
flowchart LR
  AUTH[Authorized case scope] --> COL[Minimized approved exports]
  CDR[Charging / CDR source] --> COL
  IPDR[IP session / IPDR source] --> COL
  SIG[Control-plane signaling records] --> COL
  COL --> PROV[Provenance, schema, integrity, clock notes]
  PROV --> NORM[Documented normalization on working copies]
  NORM --> CORR[Scoped correlation with explicit assumptions]
  CORR --> REVIEW[Review: corroboration, alternatives, privacy]
  REVIEW --> REPORT[Minimized findings and limitations]
  REPORT --> STORE[Controlled case storage and retention]
```

## 6. Protocols Involved

Signaling records may reflect NAS, NGAP, SBA/HTTP/2, PFCP, GTP-C, IMS/SIP, or other service procedures, depending on the record source. CDR/IPDR generation can relate to charging and usage collection systems and need not mirror a single protocol message. Relevant context includes 3GPP TS 32-series charging specifications, TS 23.501/23.502 architecture and procedures, TS 33.501 security, and service-specific specifications. Implementations and releases differ; consult the applicable schema and specification rather than inferring field meaning from a label alone.

## 7. Hardware Involved

Records may be generated or stored by core network functions, IMS platforms, charging systems, mediation/export platforms, data platforms, and security or operations infrastructure. The hardware is provider-managed and outside this exercise. Evidence copies should be stored only in approved, access-controlled environments; no production system or telecom equipment is needed for learning.

## 8. Software and Tools

Use a spreadsheet or document editor for the synthetic exercise. In authorized professional work, use approved record viewers, schema documentation, secure export processes, case-management systems, and controlled analytical environments. Record software and transformation versions where relevant. Do not query provider systems, use real customer records, upload records to external tools, or attempt to infer actual identity or location.

## 9. Real-World Applications

CDR, IPDR, and signaling records can support authorized service troubleshooting, charging disputes, outage analysis, fraud investigations, and incident response. Cross-source comparisons may help establish whether records are consistent with a timeline or reveal collection gaps. Their proper value depends on the specific question, documented schema, authorized scope, and careful treatment of ambiguity.

## 10. Security Risks

Risks include unauthorized disclosure, re-identification, overcollection, inaccurate linkage, clock mismatch, stale identifier mappings, duplicate or missing events, misunderstood field semantics, retention mismatch, and overclaiming causality or human action. IP addresses may be shared or reassigned; temporary network identifiers are time- and context-dependent; service records can describe attempts or system activity rather than a person's deliberate behavior. Cross-source joins can amplify privacy risk and create false matches, especially with broad time windows or weak keys.

## 11. Detection and Defense

Apply documented authorization, purpose limitation, minimization, access control, encryption, audit, and retention. Verify schema versions, field definitions, event-generation conditions, export filters, source clocks, and known gaps. Preserve originals and hashes under approved procedures; make transformations reproducible and work on controlled copies. Choose the narrowest justified time range and keys; assess join cardinality, collisions, and clock tolerance before interpreting a match. Seek independent corroboration for consequential conclusions. Report ambiguity, alternative explanations, missing data, and limitations; do not make unsupported identity, location, content, or intent claims.

## 12. Practical Lab

**Objective:** Compare fictional CDR-like, IPDR-like, and signaling-event records to assess consistency and correlation limits.

- **Required hardware:** Computer or paper worksheet; no network equipment.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Use the source-to-provenance-to-correlation workflow in Section 5.
- **Setup requirements:** Work offline with the fabricated rows below. Labels, event references, times, and values are expressly synthetic and do not represent real subscriber or provider data.
- **Safe instructions:** Use this fictional mini-dataset: CDR-like row `EV-A`, 10:00 UTC, service outcome `completed`, duration 120 seconds; IPDR-like row `EV-B`, 10:01–10:03 UTC, usage bucket `U-DEMO`, volume 8 MB; signaling row `EV-C`, 09:59 UTC, procedure `session-setup`, outcome `accepted`, synthetic reference `REF-DEMO-7`; a second signaling row `EV-D`, 10:04 UTC, procedure `session-release`, outcome `normal`, same synthetic reference. Assume the fictional sources have unknown clock offset and no documented common join key between `EV-A` and `EV-B`. Create a source/field table, list plausible and unsupported interpretations, identify what metadata would be needed to justify a join, and recommend a narrower, privacy-aware analysis plan. Do not access any real records or attempt to identify a person, device, call, or location.
- **Expected output:** A synthetic correlation worksheet separating observations, hypotheses, unknowns, data-quality questions, privacy risks, and justified next steps.
- **Analysis questions:** Which rows can be linked based on documented keys? How does unknown clock offset affect apparent overlap? Does a completed CDR-like outcome prove a human conversation or matching IP session? What additional schema/provenance information is necessary?
- **Troubleshooting:** If the scenario seems to support a definitive identity or content claim, revisit the missing join key, clock uncertainty, event semantics, and alternative explanations; mark unsupported conclusions as unknown.
- **Security lessons learned:** Similar timestamps and plausible field labels do not establish common identity or causation; schema, provenance, scope, and corroboration matter.

## 13. Example Scenarios

An authorized fictional outage review compares a service CDR summary with IPDR and control-event exports. One event appears within the same broad time interval, but source clocks are unverified and there is no documented shared key. The analyst reports the overlap as a hypothesis, requests schema and clock documentation through the case owner, and avoids joining person-level records until the purpose and authority justify it. The report does not infer message content or a user's intent.

## 14. Important Terminology

CDR, IPDR, signaling record, charging record, schema, event-generation rule, mediation, session reference, temporary identifier, join key, clock offset, time tolerance, cardinality, false match, provenance, and data minimization.

## 15. Research References

- 3GPP TS 32-series charging specifications: https://www.3gpp.org/dynareport/32-series.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*: https://csrc.nist.gov/pubs/sp/800/86/final
- Applicable provider record schemas, privacy requirements, retention rules, and jurisdictional evidence procedures (consult current official sources and qualified counsel).

## 16. Interview Questions

1. How do CDR, IPDR, and signaling records differ in purpose and semantics?
2. Why does timestamp proximity not necessarily justify joining two records?
3. What can and cannot be concluded from a service-completion field?
4. How would you minimize privacy impact while validating a cross-source hypothesis?

## 17. Knowledge Check

1. Does a CDR schema have the same meaning across all providers and services? **Answer:** No; definitions and generation rules vary.
2. Do two records at similar times prove they concern the same person or session? **Answer:** No; a justified key, time quality, context, and corroboration are needed.
3. Does a signaling event necessarily prove a user intentionally completed an action? **Answer:** No; it records a system-observed procedure or outcome with context-specific semantics.
4. Should a lab use real subscriber records? **Answer:** No; this exercise is synthetic and offline.

## 18. Summary

CDRs, IPDRs, and signaling records serve different purposes and have source-specific schemas, retention, and limitations. Safe forensic use requires authority, provenance, field-semantic validation, clock awareness, cautious correlation, minimization, and explicit uncertainty. The offline exercise demonstrates why temporal overlap and plausible labels do not by themselves establish identity, causation, or communication content.