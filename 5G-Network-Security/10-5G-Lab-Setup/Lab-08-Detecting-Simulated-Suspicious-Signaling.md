# Lab 08: Detecting Simulated Suspicious Signaling

## 1. Learning Objectives

Learners will identify potentially anomalous patterns in a fictional signaling-event table, distinguish an alert from proof of malicious activity, evaluate simple detection criteria and benign alternatives, and recommend a proportionate defensive review using only synthetic offline data.

## 2. Introduction

Detection engineering turns a defined security concern into observable, testable logic and a review process. Telecom signaling patterns can be unusual for benign reasons such as retries, maintenance, mobility, configuration changes, or incomplete telemetry. This paper-based lab uses fabricated event counts and labels to reason about alert quality. It does not generate signaling, scan for systems, test thresholds against a real network, or identify any person or subscriber.

## 3. Technical Explanation

A detection should state its purpose, data sources, field semantics, time window, threshold, exclusions, expected response, and known blind spots. For example, an unusual concentration of failed registration-related events in a short interval may merit review, but a count alone does not establish an attack. Retries, planned tests, clock errors, aggregation, source duplication, or missing records can change counts. The same pattern may have different meanings across deployments and event schemas.

Detection quality includes both coverage and cost: missed events, false positives, alert volume, and analyst effort. Baselines should be authorized, appropriate to the source and time period, and privacy-conscious. Detection output should minimize identifiers and preserve enough context for approved triage. Rules require versioning, peer review, safe testing with synthetic fixtures, and monitoring for schema changes. An alert is a hypothesis to investigate within scope, not an attribution or verdict.

## 4. Internal Working

The learner reads the fictional rule specification and table, checks field definitions and interval boundaries, then applies the stated threshold by hand. The learner compares the result with a quiet fictional interval and notes limitations, plausible benign explanations, and data-quality concerns. The learner proposes a low-risk review workflow—validate source health and approved change context before escalation—and records what additional authorized aggregate data could improve confidence. No system is queried, rule is deployed, or traffic generated.

## 5. Architecture Diagram

```mermaid
flowchart LR
  FIX[Fabricated event-count fixture] --> SCHEMA[Review schema and time window]
  SCHEMA --> RULE[Apply documented threshold offline]
  RULE --> ALERT[Potential anomaly: review required]
  ALERT --> TRIAGE[Check data quality and approved context]
  TRIAGE -->|supported benign explanation| CLOSE[Document rationale]
  TRIAGE -->|unresolved / corroborated concern| ESC[Escalate through authorized process]
  TRIAGE --> LIMIT[Record uncertainty and blind spots]
  REAL[Live network / subscriber records] -. not accessed .-> FIX
```

## 6. Protocols Involved

The fictional labels refer generally to registration-related signaling events in a 5G system, but the table is not NAS, NGAP, SIP, or any other protocol trace. Real event names, counters, and semantics depend on network-function implementation, standards release, configuration, and telemetry pipeline. This lab performs no protocol decoding, signaling, probing, or live detection. Consult applicable 3GPP specifications and source documentation for any separately authorized defensive work.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No UE, SIM, RAN, 5G Core, server, radio, or network connection is needed. The exercise must not be extended to live or simulated network telemetry without separate explicit scope and authorization.

## 8. Software and Tools

Use a pencil, document editor, or offline spreadsheet to apply the fictional rule. No SIEM, log collector, detector deployment, packet analyzer, scanner, simulator, cloud service, or external upload is needed. Do not query production systems, create signaling traffic, or test a rule against real subscriber records. Separate authorized detection engineering requires its own reviewed data, change control, access limits, and validation plan.

## 9. Real-World Applications

Authorized signaling detections can help surface registration failures, abnormal request patterns, service disruptions, configuration regressions, or telemetry issues. Well-designed alerts help operators prioritize investigation and improve defensive visibility. Operational use requires source validation, deployment-specific baselines, privacy review, controlled rollout, and an accountable response process. Counts from a classroom exercise do not establish prevalence, threat activity, or production performance.

## 10. Security Risks

Poorly designed rules can create alert fatigue, miss meaningful events, expose sensitive identifiers, or prompt unjustified blocking or attribution. Attackers may try to evade known thresholds, while retries, maintenance, and source faults can resemble suspicious patterns. Aggregation and clock errors can distort counts; schema changes can silently invalidate assumptions. Sharing rule details or real telemetry carelessly can reveal defensive coverage or operational information. This lab uses only abstract counts and fictional labels.

## 11. Detection and Defense

Define the detection objective and approved data scope; use least-privilege access and minimized fields. Validate schema, clocks, collection coverage, duplicates, and pipeline health before interpreting an alert. Document rule logic, threshold, exclusions, owner, version, tests, expected false positives, and response steps. Review changes with a second analyst and test against synthetic fixtures before any separately authorized deployment. Triage proportionately, preserve uncertainty, avoid identity-based assumptions, and escalate through approved incident procedures. Monitor rule quality and retire or revise detections when assumptions change.

## 12. Practical Lab

**Objective:** Apply a fictional event-count rule, assess whether it warrants review, and explain why an alert is not proof of malicious signaling.

- **Required hardware:** Paper worksheet or offline computer only; no telecom or network equipment.
- **Required software:** Text editor or spreadsheet; no SIEM, simulator, or packet tool.
- **Architecture:** Follow the synthetic fixture → documented rule → offline alert → bounded triage workflow in Section 5.
- **Setup requirements:** Use only case `SIGNAL-DETECT-DEMO`, the aggregate event labels below, and fictional 5-minute windows. No identities, addresses, credentials, packet traces, or real telemetry are included. Rule for worksheet purposes: flag a window with at least 8 `REG-FAIL-DEMO` events; this is an arbitrary teaching threshold, not a recommended operational value.
- **Safe instructions:** Apply the fictional rule to these aggregate rows: `WINDOW-DEMO-01 | 10:00–10:05Z | REG-FAIL-DEMO=9 | REG-OK-DEMO=4 | source note=complete per mock fixture`; `WINDOW-DEMO-02 | 10:05–10:10Z | REG-FAIL-DEMO=3 | REG-OK-DEMO=6 | source note=complete per mock fixture`; `WINDOW-DEMO-03 | 10:10–10:15Z | REG-FAIL-DEMO=8 | REG-OK-DEMO=2 | source note=duplicate handling unknown`. Mark which rows cross the worksheet threshold, state that only the first two have a supplied completeness note, and list at least two benign explanations and two uncertainty/data-quality questions. Draft a short triage note that asks for authorized source-health and approved change-context review before escalation. Do not build, deploy, tune against, or test this rule on any live system; do not generate or query signaling.
- **Expected output:** A hand-calculated alert table, a brief false-positive/limitation assessment, and a proportionate fictional triage recommendation.
- **Analysis questions:** Which windows meet the defined teaching threshold? Why does threshold crossing not prove malicious activity? How does unknown duplicate handling affect Window 03? Which approved aggregate metadata would help distinguish a source fault, planned test, or genuine anomaly?
- **Troubleshooting:** If counts are aggregated over different window lengths, do not compare them as equivalent; use the stated windows only. If a row lacks completeness context, mark the detection result as less reliable rather than assuming missing events are absent. If real telemetry appears, stop and follow the data owner's handling process.
- **Security lessons learned:** Detection rules produce hypotheses, not verdicts. Validate telemetry, account for benign behavior, minimize data, and use authorized, proportionate triage.

## 13. Example Scenarios

The fictional rule flags `WINDOW-DEMO-01` because its count reaches the teaching threshold. A reviewer notes that a planned validation exercise or repeated benign retries could explain the pattern, and the worksheet provides no corroborating context. The analyst records a candidate anomaly and requests only approved aggregate source-health and change-window context; the alert is neither attributed nor treated as confirmed malicious activity.

## 14. Important Terminology

Detection rule, threshold, time window, baseline, false positive, false negative, alert, triage, source schema, telemetry completeness, duplicate handling, benign explanation, confidence, and change control.

## 15. Research References

- NIST SP 800-92, *Guide to Computer Security Log Management*: https://csrc.nist.gov/pubs/sp/800/92/final
- NIST SP 800-94, *Guide to Intrusion Detection and Prevention Systems (IDPS)*: https://csrc.nist.gov/pubs/sp/800/94/final
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- Applicable organizational logging, incident response, privacy, and change-management policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. What information should accompany a detection threshold so another analyst can evaluate it?
2. Why is an alert not equivalent to confirmation of malicious activity?
3. How can schema drift, clock issues, and duplicate events affect a count-based rule?
4. How would you reduce privacy exposure while preserving enough information for authorized triage?

## 17. Knowledge Check

1. Does a window crossing a threshold prove an attack occurred? **Answer:** No; it signals a condition for scoped review.
2. Should an analyst check source quality and benign explanations? **Answer:** Yes; faults, retries, and planned work may create similar patterns.
3. Is the worksheet threshold a production recommendation? **Answer:** No; it is an arbitrary synthetic teaching value.
4. Does this lab deploy a detector or generate signaling? **Answer:** No; it is an offline calculation on fictional aggregate counts.

## 18. Summary

Defensive signaling detections should have clear objectives, documented data semantics, justified windows, reviewed thresholds, and proportionate response steps. Telemetry gaps, duplicates, benign activity, and changing schemas affect alert quality. An alert is a hypothesis, not proof or attribution. This lab practices that reasoning with fictional aggregate counts only, without live systems, signaling, or subscriber data.