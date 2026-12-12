# Lesson 05: Preservation and Chain of Custody

## 1. Learning Objectives

Preserve telecom evidence with provenance, integrity checks, access control, and documented transfers. Distinguish preservation from interpretation.

## 2. Introduction

A fictional investigation receives a log export, a packet capture, and a configuration snapshot. Chain of custody records who held each artifact, when, and in what condition.

## 3. Technical Background

Preservation protects evidence from alteration or loss. Chain of custody documents collection, storage, access, transfer, analysis, and disposition. Hashes can identify unchanged files but do not prove content truth.

## 4. Architecture and Internal Working

The custodian records artifact identifier, source, collection time, collector, storage location, hash where applicable, access events, transfers, and retention status. Analysts work on copies where policy requires it.

## 5. Architecture Diagram

```mermaid
flowchart LR
  COL[Authorized collection] --> ID[Artifact identifier and provenance]
  ID --> STORE[Protected storage]
  STORE --> ACC[Logged access]
  ACC --> ANA[Analysis copy]
  ANA --> RET[Retention or disposition]
```

## 6. Protocols and Interfaces Involved

Artifacts may include signaling logs, CDR/IPDR-class records, packet captures, IMS records, NF logs, and configuration exports. Each names its source function and interface.

## 7. Security Mechanisms

Access control, encryption at rest where applicable, integrity verification, audit logging, retention limits, and minimized subscriber data protect evidence.

## 8. Attack Surface Analysis

| Custody element | Purpose | Evidence |
| --- | --- | --- |
| Collection | Establish origin | Collector and time record |
| Integrity | Detect alteration | Hash or equivalent check |
| Access | Limit exposure | Access log |
| Transfer | Maintain continuity | Transfer record |
| Retention | Lawful disposition | Retention decision |

## 9. Threat Model

Unauthorized access or alteration can compromise privacy and evidentiary value. Prerequisites include weak storage or access control.

## 10. Documented Vulnerabilities and Research

NIST SP 800-86 provides general forensic integration guidance. It does not replace operator legal process or telecom-specific retention rules.

## 11. Red Team Research Perspective

Record every gap in custody. Do not claim integrity from possession alone. Separate preservation facts from investigative conclusions.

## 12. Detection and Defensive Controls

Operators monitor evidence-system access, verify integrity, enforce retention, and audit transfers and exports.

## 13. Research Exercise

**Objective.** Complete a custody log for three synthetic artifacts. Use SP 800-86.

Fields: artifact ID, source, collector, collection time, hash status, storage, access events, transfers, retention, and gaps. Mark missing fields unknown.

## 14. Example Scenarios

If a hash matches but the export interval is missing, integrity of the file can be checked while coverage remains unknown. Report both facts separately.

## 15. Important Terminology

*Chain of custody* means the documented history of evidence handling. *Provenance* means origin and completeness. *Integrity check* means verification that an artifact matches a recorded digest or control.

## 16. Research References

- National Institute of Standards and Technology (NIST), SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*. [Publication record](https://csrc.nist.gov/pubs/sp/800/86/final)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What does chain of custody prove?
2. What does a hash not prove?
3. Why record gaps?

## 18. Knowledge Check

1. Hash proves truth? **No.**
2. Custody proves interpretation? **No.**
3. Access should be logged? **Yes.**

## 19. Summary

Preservation documents origin, integrity, access, transfers, and retention. Interpretation remains separate from custody.