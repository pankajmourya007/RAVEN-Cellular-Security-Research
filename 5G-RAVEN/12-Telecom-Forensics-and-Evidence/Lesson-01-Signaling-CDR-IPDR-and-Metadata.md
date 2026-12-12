# Lesson 01: Signaling, CDR, IPDR, and Metadata

## 1. Learning Objectives

Distinguish signaling records, Call Detail Records (CDRs), IP Detail Records (IPDRs), and metadata. State what each can prove.

## 2. Introduction

A fictional investigation receives a signaling record, a CDR, an IPDR, and a metadata export. Each artifact answers a different question. None proves call content by itself.

## 3. Technical Background

Signaling records procedure events. CDRs summarize chargeable communication sessions according to generation rules. IPDRs summarize IP service usage. Metadata describes contextual attributes such as time, endpoints, duration, and procedure type. Content requires a separate authorized source and is outside this lesson.

## 4. Architecture and Internal Working

Network functions generate procedure records. Charging systems create CDR or IPDR records from session events. Metadata is extracted under minimization rules. Correlation requires stated keys, provenance, timestamps, and completeness.

## 5. Architecture Diagram

```mermaid
flowchart LR
  NF[Network functions] --> SIG[Signaling records]
  NF --> CHG[Charging systems]
  CHG --> CDR[CDR records]
  CHG --> IPDR[IPDR records]
  SIG --> META[Minimized metadata]
  CDR --> META
  IPDR --> META
```

## 6. Protocols and Interfaces Involved

NAS, NGAP, PFCP, GTP-U, SIP/IMS, Diameter, and charging interfaces may generate records. The source function and generation rule must be recorded.

## 7. Security Mechanisms

Authorized access, minimization, redaction, retention limits, integrity checks, and audit logging protect records. A CDR or IPDR is not call content.

## 8. Attack Surface Analysis

| Artifact | Can support | Cannot prove alone |
| --- | --- | --- |
| Signaling record | Procedure stage and outcome | Call content |
| CDR | Chargeable session summary | Subscriber intent |
| IPDR | IP service usage summary | Identity of a person |
| Metadata | Timing and context correlation | Content or exact location |

## 9. Threat Model

Unauthorized access to telecom records can expose subscriber privacy. Prerequisites include system or log access. Impact depends on data class and retention. Investigators must remain within lawful authorization.

## 10. Documented Vulnerabilities and Research

Record-generation rules are deployment- and vendor-specific. Basin et al. does not validate CDR, IPDR, or metadata interpretation.

## 11. Red Team Research Perspective

Use synthetic records only. Record source, generation rule, timestamp basis, correlation keys, gaps, and limitations. Do not request content.

## 12. Detection and Defensive Controls

Operators audit record access, enforce retention, protect exports, and monitor bulk queries or unusual access patterns.

## 13. Research Exercise

**Objective.** Classify three synthetic artifacts. Use RESEARCH-METHODOLOGY.md.

| Artifact | Supported conclusion |
| --- | --- |
| NAS signaling outcome | Procedure stage |
| CDR session summary | Chargeable session record |
| IPDR usage summary | IP service record |

State why none proves call content.

## 14. Example Scenarios

If a CDR and signaling record correlate by session reference and time, report a scoped session correlation. Do not infer spoken content or intent.

## 15. Important Terminology

*CDR* means Call Detail Record. *IPDR* means IP Detail Record. *Metadata* means contextual data about a record or procedure.

## 16. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*. [Publication record](https://csrc.nist.gov/pubs/sp/800/86/final)

## 17. Technical Interview Questions

1. What does a CDR prove?
2. How does metadata differ from content?
3. What must accompany correlation?

## 18. Knowledge Check

1. CDR proves call content? **No.**
2. IPDR identifies a person? **No.**
3. Metadata requires provenance? **Yes.**

## 19. Summary

Signaling, CDR, IPDR, and metadata are distinct evidence classes. Each supports only its recorded procedure or usage outcome.