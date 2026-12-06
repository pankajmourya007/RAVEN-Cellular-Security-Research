# Lesson 04: Identity Privacy Threats and Defenses

## 1. Learning Objectives

Learners will identify common sources of subscriber-identity privacy risk, explain how permanent and temporary identifiers can be exposed or correlated, evaluate privacy controls across protocol and operational layers, and produce a defensive mitigation plan using synthetic scenarios.

## 2. Introduction

Subscriber privacy depends on more than concealing one identifier over the air. Identity can appear in signaling, logs, service APIs, support workflows, analytics, device inventories, and retained records. A temporary identifier or encrypted payload may still be linkable through repeated observations or auxiliary data. Privacy engineering therefore combines protocol protections, secure operations, data minimization, access control, and careful retention.

## 3. Technical Explanation

Permanent subscription identity (SUPI) is sensitive. SUCI reduces exposure in applicable procedures through standardized concealment mechanisms, but the protection depends on correct configuration, key management, supported procedure, and implementation. Temporary identifiers such as 5G-GUTI reduce routine use of a permanent identity, but continuity, repeated observations, timing, location-area context, and network records can support correlation. Device identifiers, IP addresses, timestamps, and service metadata can also contribute to re-identification.

Threats include accidental identity exposure, misconfigured or unsupported protection, excessive retention, unauthorized internal access, insecure third-party processing, compromised endpoints, and inference from metadata. Encryption protects specified data in transit or at rest under defined conditions; it does not prevent an authorized but over-privileged service from accessing data, eliminate metadata, or fix poor retention practices. Privacy risk is contextual and must be assessed against data flows and realistic adversaries.

Privacy impact assessments should identify data elements, purpose, collection point, recipients, retention period, access controls, and deletion process. Correlation risk rises when multiple datasets share stable identifiers or precise timestamps. Pseudonymization can reduce direct exposure but is not equivalent to anonymization when a mapping or auxiliary dataset remains available.

## 4. Internal Working

A defensive review maps an identity lifecycle: provisioning, registration/authentication, service delivery, logging and analytics, customer support, sharing, and deletion. At each stage, teams identify the minimum data needed and protect it with purpose limitation, access controls, encryption, key separation, redaction, and retention limits. Incident response should preserve necessary evidence under authorization while limiting unnecessary exposure. Risk reduction is measured through design review, configuration checks, audit findings, and controlled synthetic tests—not by collecting real subscribers' identifiers.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE / USIM identity context] -->|Minimized, protected signaling| RAN[Access network]
  RAN --> CORE[5G Core identity and authentication functions]
  CORE --> SVC[Authorized service functions]
  CORE --> LOG[Operational logs and telemetry]
  SVC --> LOG
  LOG -->|Redaction, access control, retention limits| SAFE[Protected analytics / audit]
  SAFE -->|Aggregated or approved output| REPORT[Privacy-preserving reporting]
  RISK[Excessive identifiers, broad access, long retention] -. creates .-> EXP[Linkage and disclosure risk]
  CORE -. controlled access only .-> EXP
  LOG -. minimize and protect .-> EXP
```

## 6. Protocols Involved

Identity privacy intersects with 3GPP TS 33.501 security procedures, TS 23.003 identity formats, TS 24.501 NAS signaling, and TS 23.501/23.502 architecture and procedures. Transport security and API controls may involve TLS and SBI specifications. Privacy also depends on operational systems outside standardized air-interface procedures, including telemetry, billing, support, and data warehouse pipelines. Standards compliance does not replace privacy law or organizational policy.

## 7. Hardware Involved

UE/USIM, radio access equipment, core functions, secure key-management infrastructure, and logging/analytics platforms can all process or expose identity-related data. Hardware-backed key protection and platform security may mitigate credential theft but cannot independently prevent excessive logging or misuse by authorized accounts. The lab requires no radio equipment or real subscriber devices.

## 8. Software and Tools

Use a privacy-impact worksheet, synthetic data-flow diagram, local spreadsheet, and configuration review templates. Test logs with fabricated identifiers and validate redaction before release. Security monitoring tools should be configured to avoid unnecessary payload capture. Do not use identity harvesters, fake base stations, public-network scans, subscriber lookup services, or real subscriber traces in this exercise.

## 9. Real-World Applications

Privacy defenses support regulatory compliance, customer trust, secure roaming, incident response, and safe analytics. Operators can use rotating or temporary identifiers where specified, restrict SUPI access to functions that require it, aggregate operational metrics, and provide controlled access to records for approved purposes. Suppliers and processors should receive only the fields needed for a defined task.

## 10. Security Risks

Key risks include permanent-identity exposure, linkage of temporary identities, metadata-based re-identification, over-collection, insecure logs or backups, unauthorized insider access, weak retention/deletion, and vendor or support-channel leakage. Small datasets can be sensitive when timestamps and locations are precise. Anonymization claims can fail if stable pseudonyms or external data permit re-linkage. False attribution can cause harm even when the underlying identifier was captured accurately.

## 11. Detection and Defense

Apply data minimization and purpose limitation at collection; use supported SUCI protections and securely manage home-network keys; limit permanent-identity access to authorized functions; rotate temporary identities according to standard procedures; redact identifiers in logs and tickets; use role-based access, strong authentication, and tamper-evident audit trails; encrypt protected stores; and set enforceable retention and deletion schedules. Review third-party data flows, monitor unusual access and export patterns, test privacy controls with synthetic data, and document residual risks and legal basis.

## 12. Practical Lab

**Objective:** Conduct a privacy threat review of a fictional 5G identity data flow and prioritize mitigations without using real subscriber data.

- **Required hardware:** Computer or paper worksheet.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Use the data-flow diagram in Section 5.
- **Setup requirements:** Use fictional systems and placeholders such as `SUPI-DEMO`, `GUTI-DEMO`, and `EVENT-DEMO`; no real identifiers, capture files, or external services.
- **Safe instructions:** Create a data-flow table listing fictional identity fields, purpose, systems, recipients, retention, and safeguards. Mark each field as necessary, optional, or unjustified for the stated purpose. Identify at least three risks (for example, log exposure, overbroad access, or linkage) and propose controls. Score residual risk qualitatively and state assumptions. Do not collect radio traffic, attempt tracking, or identify any person.
- **Expected output:** A one-page privacy risk register with data minimization actions, owners, and validation evidence.
- **Analysis questions:** How could a temporary identifier become linkable? Why is pseudonymization not necessarily anonymization? Which identifiers should be redacted from routine logs? How do retention limits reduce breach impact?
- **Troubleshooting:** If an exercise dataset contains a real or realistic identifier, stop, remove it from the lab materials, and replace it with an obvious placeholder.
- **Security lessons learned:** Identity privacy requires layered technical and operational controls; lawful access, purpose, and retention must be explicit.

## 13. Example Scenarios

A fictional operations dashboard logs full permanent identifiers for routine performance metrics even though aggregate counts would meet the purpose. The privacy review recommends replacing them with short-lived event tokens, limiting access to the mapping service, redacting support exports, and deleting raw diagnostic data after an approved period. A synthetic test verifies that reports contain no permanent identifiers.

## 14. Important Terminology

Identity privacy, data minimization, purpose limitation, SUPI, SUCI, 5G-GUTI, pseudonymization, anonymization, linkage, re-identification, metadata, retention, access control, privacy impact assessment, and residual risk.

## 15. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 23.003, *Numbering, addressing and identification*: https://www.3gpp.org/dynareport/23003.htm
- 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS)*: https://www.3gpp.org/dynareport/24501.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- NIST SP 800-122, *Guide to Protecting the Confidentiality of Personally Identifiable Information (PII)*: https://csrc.nist.gov/pubs/sp/800/122/final
- NIST Privacy Framework: https://www.nist.gov/privacy-framework

## 16. Interview Questions

1. What privacy protection does SUCI provide, and what are its operational dependencies?
2. Why can a temporary identifier still support correlation?
3. How do pseudonymization and anonymization differ?
4. Which controls reduce the impact of identity data appearing in logs?

## 17. Knowledge Check

1. Does encryption alone prevent all identity privacy risks? **Answer:** No; metadata, authorized access, retention, and endpoint handling remain relevant.
2. Is pseudonymized data always anonymous? **Answer:** No; it may be linkable with a mapping or auxiliary data.
3. Should permanent identifiers be included in routine metrics if aggregate values suffice? **Answer:** No; minimize data to what the purpose requires.

## 18. Summary

Subscriber identity privacy is a lifecycle concern spanning signaling, core services, logs, analytics, vendors, and support systems. SUCI and temporary identifiers reduce particular exposures but do not eliminate correlation or operational risk. Strong defenses combine minimization, protected credentials, scoped access, redaction, retention limits, auditing, and synthetic privacy testing.