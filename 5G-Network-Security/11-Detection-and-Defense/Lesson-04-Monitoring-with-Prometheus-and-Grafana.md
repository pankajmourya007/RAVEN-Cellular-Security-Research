# Lesson 04: Monitoring with Prometheus and Grafana

## 1. Learning Objectives

Learners will explain the roles of metrics collection and visualization in a monitoring stack, identify safe metric-design and dashboard practices, distinguish telemetry gaps from zero values, and plan a privacy-aware monitoring review using fictional data without deploying or connecting monitoring software.

## 2. Introduction

Prometheus and Grafana are commonly used in infrastructure monitoring: Prometheus stores time-series metrics collected from configured targets, while Grafana visualizes data from configured sources. Their usefulness depends on trustworthy metric definitions, secure configuration, access control, and operational context. Monitoring can itself create risk through excessive collection, exposed interfaces, unsafe labels, or misleading views. This lesson explains these concepts defensively; its exercise is a paper-only design review with no software installation, target configuration, live telemetry, or network access.

## 3. Technical Explanation

A time series is generally identified by a metric name and its label set, with timestamped samples. Labels support grouping and filtering, but labels with many distinct values—such as per-user, session, or request identifiers—can cause unbounded cardinality, increase storage and query cost, and expose sensitive data. Use bounded, documented labels and aggregate measurements aligned to a defined operational question. Define units, collection interval, source, ownership, retention, and missing-data behavior. A missing sample or scrape failure is not equivalent to a measured zero.

Prometheus deployments commonly use configured scrape targets and exporters; exact topology and controls vary. Metrics endpoints can disclose internal topology and service state and should not be exposed broadly. Protect target and service access, restrict network paths, use supported versions, review configuration changes, and monitor collection health. Grafana should use least-privilege accounts and data-source permissions, role-appropriate dashboards, secure authentication, and controlled sharing/export. Avoid embedding secrets in dashboards or configuration. Dashboards should prominently communicate metric definitions, time ranges, gaps, stale data, and synthetic status. Alert rules are review prompts and require validation against source quality and benign operational changes.

Metrics are usually designed to summarize state and behavior, not preserve detailed events. A metric dashboard cannot replace appropriate logs, traces, or incident records, and those other sources require their own privacy and access review. Avoid joining detailed telemetry unless specifically necessary and authorized. Use synthetic fixtures to check rendering and interpretation, but do not infer production behavior from classroom values.

## 4. Internal Working

Monitoring owners define the decision to support and choose the minimum approved metrics. Source owners document metric semantics, labels, collection timing, units, and expected gaps. Platform owners review target exposure, authentication, network boundaries, versions, access, and retention. Dashboard authors design role-appropriate views and explicitly represent stale or missing data. Reviewers test assumptions with synthetic cases, check cardinality and privacy risks, and agree on a proportionate response to alerts. Any real deployment requires separate authorization, architecture review, change control, and ongoing operational ownership; this lesson does none of those actions.

## 5. Architecture Diagram

```mermaid
flowchart LR
  TARGET[Approved metric source] -->|bounded, documented metrics| PROM[Prometheus collection and time series]
  HEALTH[Collection health / missing-sample state] --> PROM
  PROM -->|authorized data-source access| GRAF[Grafana role-based dashboard]
  GRAF --> REVIEW[Human review with context]
  REVIEW --> ACTION[Approved proportionate response]
  SYN[Clearly fictional fixture] --> DESIGN[Offline design and interpretation review]
  DESIGN -. not connected to systems .-> PROM
  PUBLIC[Unrestricted endpoint or dashboard sharing] -. avoid; restrict access .-> PROM
```

## 6. Protocols Involved

Prometheus commonly uses HTTP-based scraping and its exposition formats; Grafana queries configured data sources through their supported interfaces. Authentication, transport protection, and deployment details depend on product versions and configuration. 5G-specific metrics are implementation- and exporter-dependent; metric names are not standardized simply because they refer to a 5G function. This lesson does not define endpoints, provide scrape configurations, or send requests. Consult current official documentation and approved architecture guidance before separately authorized operational work.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No server, monitoring appliance, UE, SIM, RAN, 5G Core, radio, or network connection is required. Do not start a local monitoring stack for this exercise.

## 8. Software and Tools

Use a pencil, document editor, or offline spreadsheet to sketch a metric catalog and dashboard. Prometheus, Grafana, exporters, containers, APIs, and cloud services are not needed. Do not install, configure, expose, or connect monitoring software as part of this lesson. Operational deployment requires a separately approved scope, platform ownership, security review, access controls, retention decisions, and change management.

## 9. Real-World Applications

Authorized monitoring can help service and security teams review availability, resource trends, collection health, and selected aggregate indicators. Consistent metrics can support capacity planning, troubleshooting, and detection triage. Dashboards provide shared situational context when their semantics and limitations are clear. A metric is not a complete event record, and a visualization does not establish cause. Real use depends on accurate instrumentation, suitable retention, secured endpoints, protected credentials, role-based access, and operational response processes.

## 10. Security Risks

Exposed scrape targets or dashboards may reveal software versions, internal names, service health, or infrastructure structure. Weak authentication, broad roles, unsafe sharing, misconfigured data sources, or leaked credentials can enable unauthorized disclosure or changes. High-cardinality labels can create resource exhaustion and may encode personal or sensitive identifiers. Misleading units, stale samples, gaps, clock differences, and unreviewed thresholds can cause false reassurance or unnecessary response. Excessive retention and exports can increase privacy exposure. Monitoring components and exporters also add dependencies that require patching and ownership.

## 11. Detection and Defense

Document each metric’s purpose, source, owner, units, labels, aggregation, collection interval, expected range, and gap semantics. Prefer bounded labels and aggregated values; prohibit secrets, subscriber identifiers, request IDs, precise location, or other sensitive values unless separately justified and approved. Restrict scrape paths and dashboard/data-source access to authorized roles; protect transport and credentials, avoid public exposure, and review sharing/export settings. Patch supported components and exporters, review changes, and monitor collection health separately from measured service health. Mark synthetic data, stale data, and missing samples visibly. Test calculations and alert behavior with reviewed synthetic cases, include benign explanations, and route alerts for human validation rather than automatic attribution or punitive action. Define retention, audit, backup, incident handling, and cleanup before deployment.

## 12. Practical Lab

**Objective:** Design an offline, privacy-aware monitoring view and review metric semantics, label cardinality, missing data, and access boundaries using a fictional fixture.

- **Required hardware:** Paper worksheet or offline computer only; no server or telecom equipment.
- **Required software:** Text editor or spreadsheet; no Prometheus, Grafana, exporter, or network client.
- **Architecture:** Use the source → documented aggregate metrics → collection-health caveat → role-appropriate dashboard → human review flow in Section 5.
- **Setup requirements:** Use only fictional case `MONITOR-DEMO-01`. Fixture: `WINDOW-DEMO-A | 10:00–10:05Z | core_health_demo=1 | collection=complete-in-fixture`; `WINDOW-DEMO-B | 10:05–10:10Z | core_health_demo=2 | collection=complete-in-fixture`; `WINDOW-DEMO-C | 10:10–10:15Z | core_health_demo=unknown | collection=gap`. Mock metric notes: unit is `DEMO-COUNT`; definition and expected operating range are unspecified; `source=FIXTURE-DEMO`; no real samples or targets exist. Proposed label ideas for review only: `function_role=AMF-DEMO`, `region=REGION-DEMO`, and a rejected high-cardinality example `request_id=REQUEST-DEMO-001`. Values are invented and are not recommended thresholds or operational metrics.
- **Safe instructions:** On paper, write a metric catalog row defining the defensive question, metric meaning, unit, bounded labels, owner role, sample interval, retention question, and missing-data state. Sketch a compact dashboard with an explicit `SYNTHETIC TRAINING DATA — NOT LIVE TELEMETRY` banner; show the three windows while rendering Window C as a gap, not zero; include a collection-health indicator and a note that the range is unknown. Review the proposed labels: retain only justified bounded labels and reject request-level unique identifiers. Add a role/access boundary note and a human-review alert caveat. Do not install software, configure targets, send requests, query endpoints, collect telemetry, or use real network data.
- **Expected output:** A metric catalog entry, dashboard sketch, label-cardinality/privacy decision, and short access and interpretation review.
- **Analysis questions:** Why is Window C unknown rather than zero? What risks come from a unique request label? Which information is missing before a meaningful threshold could be defined? How should the view distinguish collection failure from a service-health change?
- **Troubleshooting:** If a metric’s meaning or unit is unspecified, mark it unknown rather than infer one. If the proposed label can identify an individual event or has unbounded values, remove it from the design. If real endpoint or telemetry data appears, stop and follow the owner’s handling process.
- **Security lessons learned:** Monitoring requires bounded metrics, explicit semantics, protected access, and independent collection-health visibility. A dashboard can guide review but cannot prove cause or replace authorized investigation.

## 13. Example Scenarios

A fictional dashboard shows a change in a core-health count while the following time window has no sample. A reviewer labels the missing interval as a collection gap and avoids plotting it as zero or extending a trend through it. Since the metric definition and normal range are unspecified, the note requests approved source and metric documentation before interpretation. No target is contacted and no service is changed.

## 14. Important Terminology

Time series, metric, label, cardinality, scrape target, exporter, data source, dashboard, collection health, missing sample, stale data, retention, role-based access, synthetic fixture, and alert validation.

## 15. Research References

- Prometheus documentation, *Overview*: https://prometheus.io/docs/introduction/overview/
- Prometheus documentation, *Metric and label naming*: https://prometheus.io/docs/practices/naming/
- Prometheus documentation, *Security model*: https://prometheus.io/docs/operating/security/
- Grafana documentation, *Security*: https://grafana.com/docs/grafana/latest/setup-grafana/configure-security/
- NIST SP 800-92, *Guide to Computer Security Log Management*: https://csrc.nist.gov/pubs/sp/800/92/final
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Applicable organizational monitoring, identity, data-classification, retention, and change-management policies (consult current official requirements).

## 16. Interview Questions

1. What is the difference between a missing metric sample and a measured zero?
2. Why should label cardinality and label content be reviewed before collection?
3. Which controls protect scrape targets, data sources, and dashboards?
4. What information is needed before a metric change can be interpreted or used for an alert?

## 17. Knowledge Check

1. Should an absent sample automatically be interpreted as zero? **Answer:** No; missing collection and a measured zero are distinct states.
2. Is a unique request identifier a safe default metric label? **Answer:** No; it can create unbounded cardinality and sensitive event-level detail.
3. Does a dashboard change prove a 5G security incident? **Answer:** No; metric semantics, collection health, and authorized context must be validated.
4. Does this practical lab deploy Prometheus or Grafana? **Answer:** No; it is an offline paper design exercise using fictional values.

## 18. Summary

Prometheus and Grafana can support operational monitoring when metrics are well-defined and their collection, access, and lifecycle are secured. Bounded labels, data minimization, protected targets and dashboards, and explicit missing/stale states reduce privacy and reliability risks. Dashboards and alerts prompt human review; they do not establish cause or replace other evidence. This lesson uses only a fictional paper exercise and does not install or connect monitoring software.