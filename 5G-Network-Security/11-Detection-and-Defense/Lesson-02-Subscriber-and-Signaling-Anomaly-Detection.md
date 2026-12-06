# Lesson 02: Subscriber and Signaling Anomaly Detection

## 1. Learning Objectives

Learners will describe privacy risks in subscriber-related telemetry, identify aggregate signaling patterns that may merit defensive review, distinguish anomaly from maliciousness, design privacy-preserving detection questions, and document uncertainty and benign alternatives using a fictional offline exercise.

## 2. Introduction

Subscriber and signaling telemetry can help authorized operators identify service degradation, configuration problems, or activity that deserves further investigation. It can also reveal sensitive information about individuals, their devices, mobility, and service use. Detection therefore requires both technical discipline and strict purpose limitation. This lesson focuses on aggregate, fictional examples and defensive reasoning; it does not authorize subscriber lookup, live monitoring, traffic generation, or interaction with network systems.

## 3. Technical Explanation

Signaling-related observations may include registration outcomes, repeated failures, procedure timing, session state changes, or aggregate request rates. Their meaning depends on source schema, network-function implementation, procedures, timers, retry behavior, mobility, maintenance, and the collection pipeline. A burst of failures or unusual rate can arise from benign retries, software changes, coverage issues, planned testing, overload, duplicate counting, or missing telemetry. A pattern is an anomaly relative to a stated context, not proof of abuse.

Subscriber-linked analytics have elevated privacy risk. Stable identifiers, pseudonyms, device attributes, fine-grained timestamps, locations, and rare combinations can permit singling out or re-identification. Prefer purpose-limited aggregates and short, justified time windows. Avoid identity-level joins and location analysis unless a separate lawful, authorized, and necessary process explicitly requires them. Use privacy review, access controls, retention limits, and documented handling. If a detection’s purpose can be met without subscriber identity, do not collect or expose it.

Detection hypotheses should be precise and testable: define the population or aggregate scope, observation window, event semantics, expected behavior, threshold or comparison, exclusions, data-quality checks, and response. Use an appropriate approved baseline, with known limitations and minimum aggregation safeguards. Validate duplicates, time synchronization, missing intervals, schema changes, and source health. Evaluate false positives, missed events, and disparate impact across services or operating conditions. Synthetic fixtures can exercise logic boundaries but cannot establish production prevalence or effectiveness. Alerts prompt scoped review, not attribution or automatic action.

## 4. Internal Working

The analyst begins with a documented defensive question and asks whether aggregate data is sufficient. The data owner confirms authorized sources and permitted fields; privacy review checks purpose, minimization, aggregation, access, and retention. The detection owner defines event semantics and a bounded comparison, then tests normal, elevated, missing, duplicate, and benign-change cases using synthetic fixtures. A reviewer challenges assumptions and unintended consequences. Operational deployment, if independently authorized, requires change control, monitoring, and an approved response path. This lesson’s exercise remains paper-only.

## 5. Architecture Diagram

```mermaid
flowchart LR
  PURPOSE[Defensive question and approved purpose] --> MIN[Minimum aggregate fields]
  MIN --> PRIV[Privacy, scope, retention review]
  PRIV --> DATA[Validated schema, time, coverage]
  DATA --> DET[Documented anomaly hypothesis]
  SYN[Synthetic normal / edge fixtures] --> TEST[Offline logic review]
  DET --> TEST
  TEST --> ALERT[Candidate alert, not attribution]
  ALERT --> TRIAGE[Validate source and benign context]
  TRIAGE --> RESP[Document or escalate through approved process]
  ID[Subscriber identities / fine location] -. excluded unless separately justified .-> MIN
  LIVE[Live network activity] -. not accessed in lesson .-> DATA
```

## 6. Protocols Involved

5G signaling procedures involve standardized interfaces and messages described across 3GPP specifications, including TS 23.501 and TS 23.502; NAS and NGAP details are specified in applicable 3GPP protocol documents. Actual event labels, counters, and subscriber-related fields are implementation- and release-dependent. The exercise uses abstract labels, not NAS/NGAP messages, packet traces, or operational schemas. Consult the current applicable standards and approved source documentation for separately authorized defensive analysis; protocol knowledge does not itself justify identity-level data use.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No UE, SIM, RAN, radio, 5G Core, server, or network connection is required. Do not monitor or contact live or simulated systems for this lesson.

## 8. Software and Tools

Use a pencil, document editor, or offline spreadsheet to work through the fictional aggregate table. No SIEM, subscriber database, analytics platform, simulator, packet tool, cloud service, or external upload is needed. Do not query identities, enrich tokens, collect live telemetry, or use production subscriber records. Separate operational analytics require documented authority, necessity, data protection review, access controls, and change management.

## 9. Real-World Applications

Privacy-aware anomaly analysis can help authorized teams distinguish service-health issues from patterns that warrant further review, evaluate procedure reliability, or identify telemetry pipeline faults. Aggregate monitoring can support operational decisions without routinely exposing subscriber-level detail. Production use requires trustworthy event definitions, deployment-specific baselines, operational context, privacy safeguards, and proportionate response. Results must not be used to infer an individual’s intent, location, or behavior beyond a separately approved and lawful purpose.

## 10. Security Risks

Subscriber telemetry may expose identifiers, device associations, location-related information, service usage, or timing patterns. Fine-grained joins and long retention increase re-identification and surveillance risk. Sparse aggregates can still disclose individuals; pseudonymization does not guarantee anonymity. Poorly calibrated rules can disproportionately flag particular services or user groups, cause unjustified account actions, or distract responders with false positives. Data gaps, duplicate events, timer behavior, and schema drift can produce misleading alerts. Sharing detection logic or sensitive results can reveal defensive coverage or personal information.

## 11. Detection and Defense

Require a defined, approved purpose and use the least sensitive data that can meet it. Prefer sufficiently aggregated counts; apply minimum group-size rules where appropriate and assess differencing risk across repeated queries. Avoid stable subscriber identifiers and location fields by default. Document source semantics, time windows, completeness, duplicate handling, baseline limitations, thresholds, exclusions, and expected response. Test synthetic edge cases and review potential bias and false-positive consequences. Restrict access, encrypt and protect approved data, log access where required, set retention limits, and redact findings. Alerts must be validated against source health and benign operational context; no punitive or identity-based action should follow from an anomaly score alone. Stop if scope or authorization is unclear.

## 12. Practical Lab

**Objective:** Evaluate a fictional aggregate signaling anomaly while minimizing privacy exposure and avoiding unsupported subscriber-level conclusions.

- **Required hardware:** Paper worksheet or offline computer only; no telecom or network equipment.
- **Required software:** Text editor or spreadsheet; no analytics or monitoring system.
- **Architecture:** Follow the approved purpose → aggregate and privacy review → data-quality check → synthetic anomaly hypothesis → cautious triage flow in Section 5.
- **Setup requirements:** Use only invented case `SUBSIG-DEMO-01` and aggregate labels: `WINDOW-DEMO-A | 5-minute interval | REG-FAIL-DEMO=2 | source=FIXTURE-A | completeness=stated complete`; `WINDOW-DEMO-B | 5-minute interval | REG-FAIL-DEMO=9 | source=FIXTURE-A | completeness=stated complete`; `WINDOW-DEMO-C | 5-minute interval | REG-FAIL-DEMO=unknown | source=FIXTURE-A | completeness=gap`. Mock metadata says the counts are fabricated, the threshold is not a real baseline, and there are no subscriber-level records, identities, locations, or transaction mappings.
- **Safe instructions:** On paper, write one privacy-preserving defensive question about whether the fictional count change warrants review. Compare the three windows without converting unknown to zero. State at least two benign explanations (for example, a planned test or retry behavior), list source-quality questions (including collection completeness and duplicate handling), and identify the minimum additional authorized aggregate context that could help. Draft a short alert note that labels the result a candidate anomaly and explicitly says no subscriber or cause can be identified. Include a privacy check explaining why you will not seek identifiers or location. Do not query databases, resolve tokens, inspect real subscriber records, generate signaling, or contact any network.
- **Expected output:** A bounded comparison table, a short detection hypothesis with data-quality caveats, and a privacy-aware triage note.
- **Analysis questions:** Why is Window C unknown rather than zero? Does the higher count establish suspicious subscriber behavior? What benign service or telemetry conditions could explain the change? Which aggregate context is necessary, and what sensitive fields can be excluded?
- **Troubleshooting:** If the learner starts attributing the count to a person or device, return to the supplied aggregate-only scope. If a baseline or source meaning is absent, mark it unknown; do not invent one. If real subscriber data is introduced, stop and follow the instructor or data owner’s handling process.
- **Security lessons learned:** Signaling anomalies are context-dependent. Aggregation, minimization, explicit uncertainty, and careful review help protect subscribers and prevent false attribution.

## 13. Example Scenarios

A fictional aggregate window shows more registration-related failures than an earlier window. The analyst notes that the source fixture is labeled complete but supplies no operational baseline, procedure semantics, or cause. A planned test, retry behavior, or a service issue remain plausible. The analyst documents a candidate anomaly and requests only approved aggregate source-health and change-context information; they do not seek subscriber identifiers or claim malicious behavior.

## 14. Important Terminology

Signaling telemetry, subscriber-linked data, aggregate metric, anomaly, baseline, event semantics, false positive, false negative, data minimization, pseudonymization, re-identification, differencing risk, completeness, triage, and purpose limitation.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS)*: https://www.3gpp.org/dynareport/24501.htm
- 3GPP TS 38.413, *NG-RAN; NG Application Protocol (NGAP)*: https://www.3gpp.org/dynareport/38413.htm
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- NIST SP 800-92, *Guide to Computer Security Log Management*: https://csrc.nist.gov/pubs/sp/800/92/final
- Applicable organizational privacy, lawful-use, data minimization, and incident-response policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. Why should aggregate data be preferred over subscriber-level records when it answers the defensive question?
2. How can retry behavior, maintenance, or telemetry gaps resemble a suspicious signaling pattern?
3. What privacy risks remain when identifiers are replaced with pseudonyms?
4. What evidence and approvals are needed before an anomaly can justify more detailed review?

## 17. Knowledge Check

1. Does a signaling anomaly prove that a subscriber acted maliciously? **Answer:** No; it is a contextual observation requiring validation and does not establish identity or intent.
2. Should an unknown interval be treated as zero events? **Answer:** No; missing and zero are different states.
3. Does pseudonymization alone remove privacy risk? **Answer:** No; stable or linkable attributes and rare patterns may permit re-identification.
4. Does this lesson use or authorize live subscriber data? **Answer:** No; the exercise uses fictional aggregate values offline.

## 18. Summary

Subscriber and signaling anomaly detection must balance defensive value with privacy and data-quality limits. Aggregate, purpose-limited telemetry is preferable where sufficient; source semantics, baselines, retries, missing intervals, and schema changes all affect interpretation. An anomaly is a prompt for careful review, not proof of a person’s identity, behavior, or malicious intent. This lesson’s exercise uses fictional aggregate data only and involves no live network access or subscriber records.