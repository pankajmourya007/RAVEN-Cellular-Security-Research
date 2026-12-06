# Lesson 01: Telecom Evidence Sources and Data Handling

## 1. Learning Objectives

Learners will identify common telecom evidence sources and their limitations, document authorization and provenance, apply basic integrity and chain-of-custody practices, and handle sensitive records with minimization and access controls using a synthetic offline exercise.

## 2. Introduction

Telecom investigations may involve records from network functions, signaling systems, packet captures, identity and access systems, device diagnostics, configuration management, and customer-support workflows. Each source answers different questions and has limits. Records can contain subscriber identifiers, location context, communications metadata, credentials, or commercially sensitive network details. Collection and analysis must be authorized, necessary, proportionate, secure, and consistent with applicable law and organizational policy. This lesson provides general forensic handling principles, not legal advice or authority to access any system.

## 3. Technical Explanation

Evidence sources include configuration and change records; security and management audit logs; aggregate service and performance telemetry; signaling records; call detail records (CDRs) and IP detail records (IPDRs); packet captures; endpoint or device diagnostics; identity and access events; and incident tickets or operator reports. Content, granularity, retention, clock basis, and reliability differ by source. A record may show that an event was logged, but not necessarily that the underlying event was complete, correctly attributed, or independently verified.

For each item, document source/system, authorized collector, scope and purpose, collection time and time zone, acquisition method, original/working-copy distinction, format, known transformations, integrity checks, access history, and limitations. Preserve originals according to approved procedure; calculate cryptographic hashes where appropriate and record the algorithm and result. A hash supports integrity comparison after acquisition but does not prove that the source was accurate or the collection was authorized.

Chain of custody is a contemporaneous record of evidence possession and handling. It should identify transfers, timestamps, purpose, responsible parties, storage location, and any access or transformation. Time normalization should preserve original timestamps and record offsets and uncertainty. Analysts distinguish observations from inferences and avoid unsupported identity, location, or intent conclusions.

## 4. Internal Working

An authorized case owner defines a question, scope, permitted sources, retention requirements, and approval path before collection. A trained collector obtains only necessary records using documented procedures. Evidence is labeled with a non-sensitive case identifier, checked for integrity, stored in an access-controlled repository, and tracked through each transfer. Analysts work from controlled copies, preserve the original, record tools and transformations, and report findings with limitations. Legal, privacy, security, and operational stakeholders are engaged as required. At case closure, evidence is retained, returned, or securely disposed of according to policy and applicable preservation obligations.

## 5. Architecture Diagram

```mermaid
flowchart LR
  AUTH[Approved authority, scope, purpose] --> COL[Authorized collection]
  SRC[Logs / signaling / CDR-IPDR / captures / config] --> COL
  COL --> META[Provenance and chain-of-custody record]
  COL --> INT[Integrity check and protected original]
  INT --> STORE[Access-controlled evidence store]
  META --> STORE
  STORE --> COPY[Controlled analysis copy]
  COPY --> ANALYST[Authorized analysis and documented limits]
  ANALYST --> REPORT[Minimized findings and retention decision]
  REPORT --> REVIEW[Policy, privacy, and case-owner review]
```

## 6. Protocols Involved

Forensic sources may represent NAS, NGAP, SBA/HTTP/2, PFCP, GTP-U, IMS, DNS, transport, or management events. A capture point sees only traffic available at that point; encryption, sampling, truncation, clock skew, and vendor-specific logging affect interpretation. Standards such as 3GPP TS 23.501, TS 23.502, TS 33.501, and interface-specific specifications provide protocol context but do not replace evidence provenance or legal authority. CDR/IPDR fields and availability vary by provider, service, and jurisdiction.

## 7. Hardware Involved

Evidence may originate from RAN and core network functions, routers, firewalls, lawful and operational mediation systems, servers, storage platforms, diagnostic devices, or security appliances. Collection and storage systems must be protected against unauthorized access, alteration, loss, and environmental failure. No telecom hardware or live-system access is required for this lesson.

## 8. Software and Tools

Common supporting tools include approved log export and case-management systems, cryptographic hash utilities, read-only storage, secure transfer, and format-specific viewers. Use organization-approved versions and record relevant tool details. Avoid uploading evidence to public services or using unapproved cloud storage. A hash utility verifies bytes only; it does not validate semantic correctness, provenance, or authority. Lab work uses a worksheet and invented records, not operational tools or datasets.

## 9. Real-World Applications

Disciplined evidence handling supports security incident response, service outage analysis, fraud investigations, regulatory inquiries, litigation holds, internal audit, and privacy incident response. Consistent provenance and custody records allow reviewers to understand how information was obtained and transformed. Data minimization reduces both exposure risk and the burden of protecting irrelevant sensitive records.

## 10. Security Risks

Risks include unauthorized or overbroad collection, exposure of subscriber identity or location metadata, evidence alteration or loss, weak custody documentation, clock misalignment, duplicate or incomplete records, uncontrolled exports, malware in submitted files, and retention beyond purpose. Correlation may wrongly identify a person or device, especially when identifiers are shared, temporary, recycled, or context-dependent. Investigators may overstate what a record proves or overlook transformations and sampling.

## 11. Detection and Defense

Require documented authorization, purpose, scope, and collector identity before acquisition. Prefer the least sensitive source that can answer the question; minimize fields, time range, and population. Use unique case labels, encryption, role-based access, audit logging, secure transfer, integrity checks, and documented chain of custody. Preserve originals and work from copies under policy. Record source clock, time zone, drift or uncertainty, filters, transformations, and tool versions. Separate direct observations from inferences and corroborate material conclusions with independent sources where possible. Apply approved retention, legal-hold, return, and deletion procedures; escalate suspected evidence compromise promptly.

## 12. Practical Lab

**Objective:** Build a provenance and handling record for fictional telecom evidence items while identifying sensitivity and interpretation limits.

- **Required hardware:** Computer or paper worksheet; no telecom equipment.
- **Required software:** Spreadsheet or document editor; no evidence-analysis software required.
- **Architecture:** Follow the authorized collection, integrity, storage, and analysis flow in Section 5.
- **Setup requirements:** Use only the invented items below, with fictional case ID `CASE-DEMO-01`. Do not use real subscriber records, captures, credentials, or provider data.
- **Safe instructions:** Review three fabricated items: (A) an aggregate service-health summary with a stated UTC collection time; (B) a mock configuration-change record with a fictional operator role; (C) a synthetic signaling-event table using labels `UE-DEMO-1` and `NF-DEMO-A`. For each, record source, scope, authority field (marked “training exercise only”), collection time and zone, sensitivity, integrity method, custodian, storage/access rule, known limitation, and whether it is necessary to answer a stated question. Preserve an “original” label and make a notional working-copy entry. Do not query or contact any real system, seek identifiers, or attempt to infer a real subscriber or location.
- **Expected output:** A synthetic evidence register, a short custody-transfer log, and a note explaining what each item can and cannot establish.
- **Analysis questions:** Why does a hash not prove source accuracy? What is lost if timezone or clock uncertainty is omitted? Which fields are unnecessary? When is independent corroboration warranted?
- **Troubleshooting:** If any material appears to contain real identifiers, credentials, addresses, or provider topology, stop using it and replace it with explicit placeholders; do not copy it into the worksheet.
- **Security lessons learned:** Authority, minimization, provenance, integrity, custody, access control, and careful interpretation are all necessary for trustworthy evidence handling.

## 13. Example Scenarios

An authorized response team receives a fictional service-outage question. The case owner specifies a narrow time range and requests an aggregate health summary and approved change records rather than raw subscriber traces. The collector records source, scope, UTC offset, hash, and custody transfer, then gives the analyst a controlled copy. The report notes that the records show correlation with a change window but do not by themselves prove causation or identify affected individuals.

## 14. Important Terminology

Evidence source, provenance, chain of custody, acquisition, original, working copy, hash, integrity, authorization, scope, minimization, retention, CDR, IPDR, packet capture, timestamp, clock skew, observation, inference, and limitation.

## 15. Research References

- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*: https://csrc.nist.gov/pubs/sp/800/86/final
- NIST SP 800-61 Rev. 2, *Computer Security Incident Handling Guide*: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- Applicable privacy, evidence, retention, and telecom regulations and organizational policies for the relevant jurisdiction (consult current official sources and qualified counsel).

## 16. Interview Questions

1. What information should be recorded to establish provenance and custody?
2. What does a cryptographic hash establish, and what does it not establish?
3. How can timestamp uncertainty affect correlation across telecom sources?
4. How do authorization and data minimization influence evidence collection?

## 17. Knowledge Check

1. Does a matching hash prove that a log is accurate and was lawfully collected? **Answer:** No; it supports byte-integrity comparison, not accuracy or authority.
2. Should an analyst preserve the original and document transformations? **Answer:** Yes, according to approved procedures, with controlled working copies.
3. Does a network record necessarily identify a person or establish their intent? **Answer:** No; source, context, identifier lifecycle, and corroboration matter.
4. May learners use real subscriber data in this lab? **Answer:** No; the exercise is synthetic and offline.

## 18. Summary

Telecom evidence can come from many systems, each with distinct sensitivity, reliability, and interpretive limits. Trustworthy handling begins with documented authority and scope, then applies minimization, provenance, integrity checks, controlled access, custody tracking, and careful analysis. The exercise uses fabricated records only and does not authorize or require live-network collection.