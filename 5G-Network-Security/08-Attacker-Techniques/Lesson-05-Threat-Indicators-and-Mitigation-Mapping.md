# Lesson 05: Threat Indicators and Mitigation Mapping

## 1. Learning Objectives

Learners will distinguish observations from hypotheses, assess indicator confidence and limitations, map synthetic indicators to proportionate defensive controls and owners, and document a privacy-aware escalation using offline case records.

## 2. Introduction

Security monitoring produces observations, not automatic conclusions. An unusual signaling rate, configuration drift, unexpected access, service interruption, or privacy complaint may have benign, accidental, or hostile causes. Effective defense turns indicators into corroborated findings and actionable mitigations while limiting privacy impact. This lesson consolidates themes from the preceding attacker-techniques lessons; it does not teach intrusion, evasion, or live-target reconnaissance.

## 3. Technical Explanation

An indicator is a measurable observation or reported condition that may warrant review. A detection is a rule or analytic that surfaces observations; an alert is a notification for triage; an incident is a managed response classification based on evidence and policy. A single indicator rarely establishes actor, intent, or impact. Context includes baseline, time synchronization, system changes, affected services, data quality, and alternate explanations.

Useful records distinguish: **observed** (directly supported by a source), **inferred** (a reasoned interpretation), and **unknown** (not established). Confidence should reflect source reliability, corroboration, timeliness, and known gaps—not certainty language. Indicators should be specific enough to act upon but should avoid collecting unnecessary subscriber identifiers, precise locations, or payload data.

Mitigation mapping links a validated risk to a control, accountable owner, urgency, validation evidence, and residual risk. Controls may include access restriction, configuration rollback, capacity protection, identity recovery safeguards, privacy minimization, or incident escalation. Selection must account for service continuity, legal authority, operational change processes, and the risk that a defensive action itself disrupts users.

## 4. Internal Working

An authorized monitoring process collects approved telemetry, normalizes time and source context, and flags deviations. An analyst checks provenance and data quality, compares with baselines and change records, and seeks independent corroboration. Triage records facts separately from hypotheses and assigns confidence and impact. The designated incident authority selects a proportionate mitigation and owner, defines safe validation and rollback, and communicates through approved channels. After resolution, the team records lessons, tunes detections to reduce false positives, and deletes or restricts data according to policy.

## 5. Architecture Diagram

```mermaid
flowchart LR
  SRC[Authorized, minimized telemetry] --> DET[Detection and baseline]
  DET --> TRI[Triage: source, context, confidence]
  CHG[Change records / service context] --> TRI
  TRI --> CLASS[Observed / inferred / unknown]
  CLASS --> DEC{Incident authority review}
  DEC -->|No corroboration| MON[Continue bounded monitoring]
  DEC -->|Validated risk| MAP[Map risk to control, owner, validation]
  MAP --> ACT[Proportionate approved mitigation]
  ACT --> REVIEW[Outcome and lessons learned]
  REVIEW --> DET
```

## 6. Protocols Involved

Indicators can span NAS, NGAP, SBI/HTTP/2, PFCP, GTP-U, IMS signaling, management interfaces, and subscriber or service workflows. Signal interpretation depends on protocol, release, network function, capture point, and operator implementation. Apply 3GPP TS 33.501 security context and relevant 23-series architecture/procedure specifications; do not infer a protocol violation solely from a dashboard anomaly. Detailed protocol analysis belongs in authorized, appropriately scoped environments.

## 7. Hardware Involved

Potential sources include RAN and core telemetry, firewalls, load balancers, compute platforms, identity systems, and approved logging infrastructure. Collection and access must be governed; no radio or telecom hardware is required for this lesson. Avoid copying operational datasets to unmanaged devices or third-party analysis services.

## 8. Software and Tools

Use a spreadsheet, incident template, or approved case-management system with synthetic records. In operational settings, use only authorized SIEM, observability, and configuration-management platforms with role-based access, audit, retention controls, and approved data handling. Do not query or scan external networks, attempt access to accounts, collect live radio data, or execute response actions outside established change and incident authority.

## 9. Real-World Applications

Indicator-to-control mapping supports security operations, service assurance, privacy incident review, change governance, fraud response, and tabletop exercises. It helps teams prioritize fixes, explain why an alert was escalated, demonstrate control ownership, and avoid overreacting to noisy or incomplete evidence. Consistent records support post-incident improvement without turning uncertain signals into unsubstantiated public claims.

## 10. Security Risks

Risks include false positives, missed events, stale or spoofable indicators, time-correlation errors, alert fatigue, excessive data collection, re-identification, premature attribution, and response actions that interrupt service. Shared dependencies can cause multiple alerts from one underlying fault. Uncontrolled indicator sharing may disclose network topology, personal data, or sensitive investigation details. Automated blocking based on weak evidence can create disproportionate harm.

## 11. Detection and Defense

Maintain documented baselines, telemetry provenance, clock-quality awareness, and clear alert ownership. Correlate independent evidence while recording limitations and alternative explanations. Use confidence and impact separately; escalate according to defined criteria, not dramatic labels. Map each mitigation to a responsible owner, approval path, validation measure, rollback option, and residual risk. Prefer reversible, least-disruptive actions, protect priority services, minimize identifiers, restrict case access, and use retention/deletion policy. Review false positives and missed detections with service and privacy stakeholders.

## 12. Practical Lab

**Objective:** Triage a fictional set of indicators and produce a prioritized mitigation map with evidence, confidence, owner, and safe validation.

- **Required hardware:** Computer or paper worksheet; no telecom equipment.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Use the triage and decision flow in Section 5.
- **Setup requirements:** Use only the synthetic case summaries below; all names, timestamps, services, and counts are invented. Work offline.
- **Safe instructions:** Review four fictional observations: (A) aggregate registration errors rise shortly after a planned software change; (B) an approved configuration diff shows an unexpectedly broad management permission; (C) a privacy complaint reports repeated service interruption but contains no verified network evidence; (D) aggregate service retries increase while a shared dependency reports degraded health. For each, record observation, source, confidence, alternate explanations, possible impact, missing evidence, privacy sensitivity, mitigation, owner, validation, and rollback. Distinguish facts from hypotheses. Do not access any network, contact real operators, identify people, or attempt to reproduce the events.
- **Expected output:** A one-page triage summary and prioritized indicator-to-mitigation matrix with explicit uncertainties.
- **Analysis questions:** Which observations are independently corroborated? What evidence would change confidence? Which mitigation is least disruptive and reversible? What data can be omitted from the case record?
- **Troubleshooting:** When evidence is incomplete, label the cause unknown, request only authorized and necessary corroboration, and avoid converting a report or anomaly into attribution.
- **Security lessons learned:** Indicators guide investigation but do not prove intent; defensible response is evidence-led, proportionate, owned, reversible where possible, and privacy-aware.

## 13. Example Scenarios

A fictional alert reports an increase in control-plane errors following a scheduled release. The analyst correlates the alert with the approved change window and an independent dependency-health summary, records the observed facts and uncertainty, and routes the configuration review to its owner. The team applies a reviewed rollback only after authorized impact assessment, validates aggregate service recovery, and updates the synthetic detection test. No subscriber trace or actor attribution is required.

## 14. Important Terminology

Indicator, detection, alert, incident, baseline, corroboration, confidence, false positive, observed fact, inference, unknown, mitigation, residual risk, rollback, and data minimization.

## 15. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- NIST SP 800-61 Rev. 2, *Computer Security Incident Handling Guide*: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- NIST SP 800-92, *Guide to Computer Security Log Management*: https://csrc.nist.gov/pubs/sp/800/92/final
- GSMA security resources and current operator guidance: https://www.gsma.com/security/

## 16. Interview Questions

1. How do you distinguish an observed fact from an inference in an incident record?
2. Why should confidence and impact be assessed separately?
3. What makes a mitigation proportionate, reversible, and verifiable?
4. How can privacy minimization improve both incident response and data protection?

## 17. Knowledge Check

1. Does one anomalous metric prove hostile activity? **Answer:** No; corroborate with context and consider alternate causes.
2. Should an analyst record a hypothesis as a confirmed fact? **Answer:** No; label observations, inferences, and unknowns distinctly.
3. What should accompany a mitigation recommendation? **Answer:** An owner, approval path, validation measure, rollback plan where feasible, and residual-risk note.
4. Should a synthetic exercise use real subscriber records? **Answer:** No; use fictional, offline data only.

## 18. Summary

Threat indicators are starting points for disciplined analysis, not proof of intent or attribution. Reliable mitigation mapping combines source quality, corroboration, uncertainty, impact, accountable ownership, safe validation, and privacy safeguards. This lesson completes the Attacker Techniques section with an offline, synthetic workflow for evidence-led defense.