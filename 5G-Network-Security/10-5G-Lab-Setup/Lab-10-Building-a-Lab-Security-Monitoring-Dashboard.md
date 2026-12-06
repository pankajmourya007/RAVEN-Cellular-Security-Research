# Lab 10: Building a Lab Security Monitoring Dashboard

## 1. Learning Objectives

Learners will plan a dashboard around a defined defensive question, select minimal fictional aggregate metrics, sketch a clear and accessible offline layout, represent data-quality and time-window caveats, and distinguish a visualization from evidence or an operational monitoring system.

## 2. Introduction

A security dashboard summarizes selected telemetry to support a specific review task. It is not a substitute for source validation, investigation, or incident-response judgment. This lab uses invented counts and a paper or offline mockup to practice dashboard design for a fictional 5G learning environment. It does not install a dashboard, connect a SIEM, ingest logs, query a system, or monitor live network activity.

## 3. Technical Explanation

Good dashboard design starts with a user and decision: who will use it, what question it helps answer, and what action is appropriate when a value changes. Each metric needs a documented definition, unit, source role, aggregation window, timestamp basis, completeness caveat, and owner. Counts from different windows or sources should not be compared as if equivalent. Trends need context such as expected operational changes, baseline period, and telemetry health.

Use the least data needed. Prefer aggregate counts and service-health summaries over raw events or identity-level drill-down. Avoid subscriber identifiers, precise locations, addresses, credentials, or content in charts. Access controls, retention, review, and escalation expectations should be designed before an operational deployment. Visual encodings should be legible and not rely on color alone; labels, units, thresholds, missing-data states, and uncertainty should be visible. A polished chart does not make incomplete or synthetic data representative, and a displayed alert is not proof of malicious activity.

## 4. Internal Working

Learners define a fictional audience and one monitoring question, then inspect the supplied aggregate fixture and its caveats. They choose only metrics that answer the question, label the time window and source completeness, and sketch a dashboard with an explicit synthetic-data banner and a visible unknown-data state. They add a small interpretation note that prevents threshold or trend overclaiming. A peer reviews privacy, units, accessibility, and whether the view would cause an unjustified response. No software is configured and no telemetry is accessed.

## 5. Architecture Diagram

```mermaid
flowchart LR
  FIX[Clearly fictional aggregate fixture] --> DEF[Metric definitions, units, time windows]
  DEF --> QC[Completeness and provenance caveats]
  QC --> PICK[Minimal privacy-reviewed metrics]
  PICK --> MOCK[Offline dashboard sketch]
  MOCK --> REVIEW[Peer review: clarity, access, action limits]
  REVIEW --> NOTE[Bounded interpretation and known unknowns]
  LIVE[Production telemetry / subscriber records] -. not accessed .-> FIX
```

## 6. Protocols Involved

The fictional metrics refer generically to registration-related outcomes and service health in a 5G environment. They are not actual NAS, NGAP, GTP-U messages, network-function counters, or a standards-defined telemetry schema. In real systems, metric semantics depend on implementation, configuration, release, aggregation and pipeline behavior. Consult applicable documentation and authorized operational processes before designing production monitoring. This lab does not decode protocols or collect telemetry.

## 7. Hardware Involved

Paper, a whiteboard, or an offline computer is sufficient. No server, SIEM, network device, radio, UE, SIM, or 5G Core is needed. Do not connect any source or deploy a dashboard for this exercise.

## 8. Software and Tools

Use paper, a text editor, or an offline drawing/spreadsheet tool to sketch the view. No dashboard framework, SIEM, database, log collector, cloud service, plug-in, or external upload is required. Do not paste production logs or course data into online visualization services. Any separately authorized operational implementation requires explicit scope, security review, access controls, retention decisions, and change management; this lab does not authorize implementation.

## 9. Real-World Applications

Authorized dashboards can help security and operations teams notice service-health changes, alert volumes, telemetry gaps, and trends that warrant further review. Carefully designed aggregate views can improve coordination and reduce time spent finding relevant context. A dashboard should support, not replace, validated evidence and analyst judgment. Production use requires reliable metric definitions, privacy assessment, tested data pipelines, role-appropriate access, and an accountable response plan.

## 10. Security Risks

Dashboards can expose sensitive information through over-detailed charts, exports, screenshots, browser caches, shared links, or excessive access. Misleading aggregation, stale data, clock mismatch, silent pipeline failure, changed schemas, or ambiguous units can create false assurance or unnecessary escalation. A dashboard can also leak defensive thresholds or topology. Color-only warnings may be inaccessible; unexplained red indicators can encourage disproportionate response. Synthetic exercises risk being mistaken for production evidence if their fictional status is not prominent. This worksheet contains only invented aggregate values.

## 11. Detection and Defense

Define the audience, decision, approved sources, metric semantics, aggregation, data owner, and refresh expectations. Minimize fields and default to aggregated views; restrict drill-down and exports by role. Label synthetic data, units, window boundaries, last-update status, gaps, and uncertainty. Use accessible labels and multiple visual cues rather than color alone. Validate calculations and data quality with reviewed fixtures; monitor pipeline health separately from the metric being displayed. Document thresholds as review prompts, not automatic verdicts. Apply access, retention, change review, audit, and incident-response policies before any operational deployment.

## 12. Practical Lab

**Objective:** Sketch an offline dashboard mockup that presents a fictional service-health picture while making scope, privacy, and telemetry limitations explicit.

- **Required hardware:** Paper/whiteboard or offline computer; no network hardware.
- **Required software:** Pencil, document editor, or offline spreadsheet/drawing tool; no SIEM or dashboard deployment.
- **Architecture:** Follow the fictional fixture → metric definitions → data-quality caveats → minimal mockup → peer review flow in Section 5.
- **Setup requirements:** Use only case `DASHBOARD-DEMO-01` and aggregate fictional rows: `WINDOW-DEMO-A | 10:00–10:05Z | REG-OK-DEMO=96 | REG-FAIL-DEMO=4 | source_status=complete-in-fixture`; `WINDOW-DEMO-B | 10:05–10:10Z | REG-OK-DEMO=90 | REG-FAIL-DEMO=10 | source_status=complete-in-fixture`; `WINDOW-DEMO-C | 10:10–10:15Z | REG-OK-DEMO=unknown | REG-FAIL-DEMO=unknown | source_status=fixture-gap`. Values are invented teaching counts, not operational data or recommended thresholds. No user, subscriber, address, location, or packet-level fields are provided.
- **Safe instructions:** On paper or in an offline tool, sketch one dashboard for a fictional operations reviewer. Include a prominent `SYNTHETIC TRAINING DATA — NOT LIVE TELEMETRY` label; a title that states the question; a small time-window trend for the supplied aggregate success/failure counts; an explicit missing-data state for Window C; metric definitions and count units; a source/completeness note; and a short action note saying that a change in count triggers validation of source health and approved context, not an automatic claim of attack. Choose no more than three main visual elements and avoid identity-level drill-down. Add a peer-review checklist for privacy, legibility without color, correct units, time window, and uncertainty. Do not build or publish a dashboard, ingest data, connect a source, or use real telemetry.
- **Expected output:** An annotated dashboard sketch, metric-definition note, missing-data indicator, and short privacy/accessibility/interpretation review.
- **Analysis questions:** What decision does the mockup support? Why must Window C not be plotted as zero? Could the counts be compared to a baseline not included in the fixture? What privacy risks would be introduced by adding subscriber-level detail? How can the dashboard signal uncertainty without encouraging automatic response?
- **Troubleshooting:** If the visualization implies a continuous trend despite a missing window, mark the gap clearly rather than interpolating. If units or window boundaries are unclear, define them before plotting. If anyone introduces production data, stop and follow the data owner's handling rules; do not retain or redistribute it.
- **Security lessons learned:** Dashboards are only as trustworthy as their definitions, data quality, access controls, and visible limitations. Minimal aggregation and explicit uncertainty help prevent privacy exposure and overreaction.

## 13. Example Scenarios

A learner sketches a rising failure-count chart and colors the last interval red, labeling it “attack.” Peer review notes that the final fixture window is missing, no baseline is supplied, and the count has no operational threshold. The learner instead marks the missing interval distinctly and adds a note to validate telemetry and approved change context before drawing conclusions.

## 14. Important Terminology

Dashboard, metric, aggregation, time window, baseline, data provenance, telemetry health, missing-data state, access control, data minimization, accessibility, false positive, and operational response.

## 15. Research References

- NIST SP 800-92, *Guide to Computer Security Log Management*: https://csrc.nist.gov/pubs/sp/800/92/final
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- NIST SP 800-94, *Guide to Intrusion Detection and Prevention Systems (IDPS)*: https://csrc.nist.gov/pubs/sp/800/94/final
- Applicable organizational data-classification, accessibility, privacy, logging, and retention policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. What questions should be answered before choosing dashboard metrics?
2. How can missing telemetry be represented without implying that the value is zero?
3. What privacy and access risks arise from dashboard drill-down and export features?
4. Why should an alert visualization prompt validation rather than automatic attribution?

## 17. Knowledge Check

1. Should an unknown metric value be charted as zero? **Answer:** No; represent missing or unknown data explicitly.
2. Does a higher fictional failure count prove malicious activity? **Answer:** No; it requires data-quality checks and authorized contextual review.
3. Is subscriber-level detail necessary for this paper dashboard? **Answer:** No; the exercise uses aggregate counts and data minimization.
4. Does this lab deploy a dashboard or ingest telemetry? **Answer:** No; it produces an offline mockup from fictional values.

## 18. Summary

Useful security dashboards begin with a defined decision and carefully documented metrics. Privacy minimization, clear units and time windows, accessible design, and visible missing-data and provenance caveats reduce misunderstanding. Visualizations guide review but do not establish cause or threat. This lab produces only an offline sketch using clearly fictional aggregate data and does not connect to monitoring systems.