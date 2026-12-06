# Lesson 04: Misconfiguration, Metadata Leakage, and Slicing Risks

## 1. Learning Objectives

Learners will identify how configuration errors expose services or metadata, explain privacy risks in operational telemetry, evaluate end-to-end slice isolation, and build a defensive review checklist from synthetic configuration records.

## 2. Introduction

Telecom security failures often result from drift between intended and deployed configuration: an overly broad route, exposed management interface, permissive API policy, verbose log, or mistaken assumption about slice separation. Metadata can be sensitive even when payloads are encrypted. Network slicing can share compute, transport, radio, and management resources; a slice identifier alone does not ensure isolation. This lesson focuses on configuration assurance and defensive governance, building on the course's earlier network-slicing architecture lesson.

## 3. Technical Explanation

Misconfiguration can occur in identity and authorization policies, SBI exposure, interconnect allowlists, firewall rules, storage, certificates, logging, orchestration, and resource limits. Small changes may propagate through templates or automation. Configuration should have an owner, purpose, approved baseline, version history, peer review, deployment scope, and rollback plan.

Metadata includes identifiers, timestamps, location or cell context, service relationships, network topology, request outcomes, and traffic patterns. Metadata may reveal behavior or enable linkage even when application payloads are protected. Data minimization, aggregation, access controls, retention limits, redaction, and careful export reduce exposure. Pseudonymized records can remain re-identifiable when mappings or auxiliary data exist.

Slicing offers logical service differentiation over shared infrastructure. Isolation must be assessed across identity, control plane, user plane, compute, storage, transport, orchestration, observability, and operations. Shared dependencies and administrators can create cross-slice risk. Assurance should verify policy and resource boundaries end-to-end, including failure and recovery behavior, rather than relying solely on labels or identifiers.

## 4. Internal Working

Teams maintain an approved configuration baseline and compare deployed state against it. Deviations are classified by exposure, affected service, data sensitivity, and blast radius. A privacy review maps metadata collection, purpose, recipients, retention, and deletion. Slice assurance maps shared and dedicated components and verifies access and resource policies at each boundary. Remediation is staged, reviewed, and validated with synthetic or authorized test evidence. Audit records capture the change and outcome without embedding secrets or unnecessary subscriber data.

## 5. Architecture Diagram

```mermaid
flowchart LR
  BASE[Approved configuration baseline] --> DRIFT[Change and drift review]
  DRIFT --> CTRL[API, firewall, identity, routing controls]
  CTRL --> S1[Service slice A]
  CTRL --> S2[Service slice B]
  S1 --> SHARED[Shared compute / transport / operations]
  S2 --> SHARED
  META[Minimized metadata and telemetry] --> PRIV[Privacy, access, retention controls]
  SHARED --> PRIV
  PRIV --> SOC[Authorized audit and assurance]
  MIS[Overbroad policy or exposed metadata] -. review and correct .-> DRIFT
```

## 6. Protocols Involved

Configuration and isolation affect 5G SBA, NAS, NGAP, PFCP, GTP-U, management APIs, and telemetry interfaces. 3GPP TS 23.501 and TS 23.502 describe 5GS architecture and procedures; TS 33.501 covers security architecture; TS 28-series specifications address management and orchestration aspects. Slice identifiers such as S-NSSAI support selection and policy but do not alone prove resource isolation. Consult applicable releases, profiles, and operator requirements.

## 7. Hardware Involved

Shared or dedicated RAN, transport, compute, storage, accelerators, switches, firewalls, and management appliances may participate in slices. Hardware partitioning can contribute to isolation but does not replace identity, configuration, orchestration, and operational controls. Secure management access, platform updates, and inventory are important across shared infrastructure.

## 8. Software and Tools

Use approved configuration-as-code review, policy diff tools, inventory systems, privacy worksheets, and synthetic logs. Validate configurations in isolated staging environments; do not enumerate exposed systems or test policies on production without explicit authorization. Scrub exports for credentials, subscriber identifiers, topology, and personal metadata. Treat dashboards, templates, backups, and CI/CD artifacts as potential sensitive-data stores.

## 9. Real-World Applications

Configuration assurance supports release management, cloud-native deployment, slice onboarding, partner interconnect, observability governance, and privacy compliance. Drift detection helps identify accidental exposure before exploitation. Slice security reviews help operators demonstrate that service-specific requirements are met across shared infrastructure and operational processes.

## 10. Security Risks

Risks include public or overly broad management/API access, stale credentials, permissive inter-slice routes, shared-resource exhaustion, cross-tenant logging, metadata re-identification, insecure backups, automation errors, and inadequate rollback. Hidden dependencies can undermine apparent isolation. Excessive logging and long retention increase breach impact, while insufficient telemetry can impair detection and troubleshooting.

## 11. Detection and Defense

Define secure baselines and owners; use version-controlled, peer-reviewed changes; restrict management and service exposure; apply least-privilege identity and network policy; scan configuration for drift within authorized environments; and test rollback. Map slice dependencies and shared failure domains, validate segmentation and resource governance, and review operator access across slices. Minimize metadata at collection, aggregate when possible, redact exports, control access, and enforce retention/deletion. Monitor unexpected policy changes, broad access, cross-slice events, and unusual data exports with privacy-preserving alerts.

## 12. Practical Lab

**Objective:** Review a fictional configuration and telemetry bundle for misconfiguration, metadata leakage, and slice-isolation gaps.

- **Required hardware:** Computer or paper worksheet; no network equipment required.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Use the shared-resource and review flow in Section 5.
- **Setup requirements:** Use fictitious slices `SLICE-A-DEMO` and `SLICE-B-DEMO`, invented service names, and fabricated records only.
- **Safe instructions:** Assess four synthetic findings: (A) a management policy permits a wider peer group than the approved baseline; (B) a dashboard exports a stable pseudonymous subscriber token with precise timestamps; (C) two slices share an operations role without documented scope; (D) a logging bucket retains detailed events beyond the fictional policy period. For each, record impact, evidence needed, owner, safe remediation, privacy concern, and validation method. Do not connect to, scan, or change any network.
- **Expected output:** A prioritized findings register and end-to-end slice/privacy assurance checklist.
- **Analysis questions:** Why can pseudonymous metadata remain identifying? Which shared dependencies affect slice isolation? How should a broad rule be corrected safely? What trade-off exists between diagnostic detail and privacy?
- **Troubleshooting:** If sample records resemble real subscriber data or reveal live topology, replace them with generic placeholders and keep analysis offline.
- **Security lessons learned:** Isolation and privacy are end-to-end properties requiring configuration ownership, least privilege, data minimization, and verifiable change control.

## 13. Example Scenarios

A fictional deployment review discovers that a shared analytics role can view detailed events from both service slices, and that exports retain a stable token. The team scopes role access, aggregates routine metrics, shortens retention under policy, and adds a synthetic regression check. The review does not infer a real subscriber's identity.

## 14. Important Terminology

Configuration drift, secure baseline, metadata, data minimization, pseudonymization, re-identification, network slice, S-NSSAI, shared dependency, isolation boundary, orchestration, and change control.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 28-series management and orchestration specifications: https://www.3gpp.org/dynareport/28-series.htm
- NIST SP 800-128, *Guide for Security-Focused Configuration Management of Information Systems*: https://csrc.nist.gov/pubs/sp/800/128/upd1/final
- NIST Privacy Framework: https://www.nist.gov/privacy-framework

## 16. Interview Questions

1. Why is a slice identifier not proof of end-to-end isolation?
2. How can pseudonymous operational metadata still disclose sensitive information?
3. Which processes reduce configuration drift and unsafe changes?
4. How would you balance telemetry utility against privacy and retention risk?

## 17. Knowledge Check

1. Does encrypting payloads eliminate metadata privacy risk? **Answer:** No; identifiers, timing, topology, and traffic patterns may remain exposed.
2. Does logical slice separation guarantee isolation of shared management and operations? **Answer:** No; those shared planes must be assessed explicitly.
3. Should configuration changes be deployed without an owner, review, or rollback plan? **Answer:** No.

## 18. Summary

Misconfiguration, metadata leakage, and weak slice isolation often arise from shared dependencies and operational drift. Defenses combine secure baselines, least privilege, end-to-end isolation review, minimized telemetry, retention controls, and auditable changes. The practical exercise uses fictional records only and requires no network interaction.