# Lesson 03: Signaling Storms and Denial of Service

## 1. Learning Objectives

Learners will explain how excessive signaling can affect telecom service availability, distinguish organic surges from malicious or misconfigured behavior, identify layered resilience and monitoring controls, and analyze synthetic event summaries without generating load or traffic.

## 2. Introduction

Telecom networks process signaling to register devices, manage mobility, establish sessions, and invoke services. A surge or poorly controlled retry pattern can consume shared control-plane resources and degrade service. Similar symptoms can arise from outages, mass reconnects, software defects, or planned events, so attribution requires evidence. This lesson is defensive and excludes instructions for producing floods, stress-testing public systems, or evading protections.

## 3. Technical Explanation

Signaling load is shaped by request arrival rate, processing cost, state retention, retries, fan-out to dependent functions, and resource limits. A local disturbance can propagate when clients retry aggressively, queues grow, or shared services become bottlenecks. Control-plane exhaustion may affect registration, mobility, session setup, policy, or service discovery; user-plane impact can follow if control decisions fail. Distributed deployments and shared infrastructure create common-mode dependencies.

Not every spike is an attack. Benign causes include radio coverage restoration, device software updates, power recovery, major public events, configuration rollouts, or repeated failures caused by a dependency outage. Defensive analysis compares rates and error classes against baselines, change calendars, affected regions/services, and dependency health. Use coarse, privacy-preserving metrics and authorized logs rather than collecting unnecessary subscriber traces.

Resilience controls include admission control, bounded queues and state, per-peer or per-service quotas, safe retry/backoff behavior, overload signaling, horizontal capacity planning, circuit breaking, graceful degradation, and prioritized recovery. Controls must be tuned carefully to avoid blocking legitimate emergency or high-priority service.

## 4. Internal Working

Monitoring detects deviation in aggregate request rates, queue depth, latency, failures, resource utilization, and dependency health. Operators correlate these indicators with network changes and external events, then classify whether the issue is overload, misconfiguration, dependency failure, or suspected abuse. Response uses established incident authority to apply rate/resource controls, isolate an unhealthy dependency, scale capacity where safe, or roll back a harmful change. Teams communicate service impact, preserve minimized evidence, and review root cause after recovery. No single metric proves malicious intent.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE and service requests] --> ACCESS[Access and control-plane entry]
  ACCESS --> CTRL[Core signaling functions]
  CTRL --> DEP[Shared dependencies: identity, policy, discovery]
  CTRL --> MET[Aggregated rates, latency, errors, queues]
  DEP --> MET
  MET --> SOC[Authorized operations and incident triage]
  SOC --> CTRL
  SOC --> DEP
  SURGE[Organic surge / fault / suspected abuse] -. indicators are not attribution .-> MET
  CTRL --> SAFE[Admission, quotas, backoff, graceful degradation]
```

## 6. Protocols Involved

Signaling load can involve NAS and NGAP procedures, SIP/IMS, Diameter, GTP control-plane procedures, and 5G SBA APIs over HTTP/2. Protocol-specific timers, retries, state, and overload behavior vary by interface, release, and vendor. Standards such as 3GPP TS 23.501, TS 23.502, TS 33.501, and relevant protocol specifications should be consulted for the deployed version. This lesson does not give traffic-generation parameters or exploitation steps.

## 7. Hardware Involved

Availability depends on compute, memory, storage, network interfaces, load balancers, firewalls, radio access equipment, and shared core functions. Redundant capacity and failure domains help, but poorly designed failover may move overload to another component. The exercise requires no network equipment; it uses only a fictional capacity dashboard.

## 8. Software and Tools

Use approved observability dashboards, synthetic event tables, capacity models, and incident runbooks. Test overload behavior only in a dedicated, isolated, authorized environment with explicit rate limits, safety review, rollback, and monitoring. Do not send floods, malformed messages, or load tests to public, partner, or production endpoints. Minimize subscriber identifiers in telemetry and preserve access controls on operational dashboards.

## 9. Real-World Applications

Availability engineering supports service continuity during mass reconnects, software releases, outages, roaming events, and traffic peaks. Signaling analytics help operators detect bottlenecks and tune retry, quota, and scaling policies. Tabletop exercises prepare teams to coordinate network operations, security, customer support, and partners during service degradation.

## 10. Security Risks

Risks include control-plane resource exhaustion, retry amplification, cascading dependency failures, state-table exhaustion, excessive fan-out, unfair resource allocation, and telemetry overload. Overly aggressive throttling may deny legitimate access or disproportionately affect certain populations. Detailed event logs can expose identities and location-related metadata. Misclassifying an outage as hostile activity may delay recovery or produce harmful public claims.

## 11. Detection and Defense

Establish baselines by service, peer, region, and time while using aggregated metrics. Monitor latency, queue depth, error ratios, state growth, retry patterns, capacity headroom, and dependency health. Apply bounded queues, quotas, admission control, backoff, circuit breakers, graceful degradation, and tested failover. Protect critical services with documented priority policy and ensure throttling has guardrails. Correlate anomalies with change records and known events, retain minimal evidence, and use a defined incident escalation and communications process.

## 12. Practical Lab

**Objective:** Classify fictional signaling-load conditions and select safe resilience controls from synthetic dashboard summaries.

- **Required hardware:** Computer or paper worksheet; no telecom equipment.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Use the monitoring and response flow in Section 5.
- **Setup requirements:** Use fictional service names and aggregate counts only; no packet traces, subscriber identifiers, or external systems.
- **Safe instructions:** Review three fabricated summaries: (A) a brief registration increase after planned coverage restoration with normal error ratios; (B) rising retries and latency after a fictional dependency fault; (C) sustained queue growth from an unknown synthetic peer label. For each, record evidence, alternative explanations, confidence, service impact, privacy exposure, escalation owner, and a proportional defensive action. Do not generate any traffic or modify systems.
- **Expected output:** A triage table and resilience-control mapping distinguishing surge, fault, and suspected abuse without asserting attribution from one metric.
- **Analysis questions:** Which signals best indicate cascading failure? How can retries amplify load? How do you protect priority services without unfairly excluding legitimate users? Which metrics can remain aggregated?
- **Troubleshooting:** If a scenario lacks baseline or change context, mark the cause unknown and request additional authorized evidence rather than escalating directly to attribution.
- **Security lessons learned:** Protect availability with bounded resources, safe retries, measured controls, privacy-aware monitoring, and evidence-led response.

## 13. Example Scenarios

A fictional software update causes many devices to retry session setup after a temporary dependency outage. Operators identify correlated errors and queue growth, restore the dependency, and use approved backoff and admission policies to recover gradually. The post-incident review adds a synthetic regression scenario and improves capacity alerts; it does not label the event malicious without supporting evidence.

## 14. Important Terminology

Signaling storm, overload, control plane, retry amplification, queue depth, admission control, quota, backoff, circuit breaker, graceful degradation, cascading failure, and capacity headroom.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*: https://www.3gpp.org/dynareport/29500.htm
- NIST SP 800-61 Rev. 2, *Computer Security Incident Handling Guide*: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- GSMA, *Telecommunications Resilience and Security guidance* (consult current official publications applicable to the operator).

## 16. Interview Questions

1. How can benign events create signaling surges that resemble hostile activity?
2. What is retry amplification, and how can clients and services limit it?
3. Which controls protect availability without unfairly excluding legitimate users?
4. Why is a single spike insufficient to attribute malicious intent?

## 17. Knowledge Check

1. Does a high request rate alone prove an attack? **Answer:** No; correlate with baselines, events, failures, and dependency health.
2. Can aggressive throttling disrupt legitimate or priority services? **Answer:** Yes; policy needs guardrails, impact testing, and review.
3. Does this lab generate signaling traffic? **Answer:** No; it is a synthetic dashboard exercise.

## 18. Summary

Signaling surges can arise from attacks, faults, retries, or legitimate events and can cascade across shared dependencies. Defensive resilience combines measurement, bounded resources, safe retry behavior, priority-aware controls, and careful incident response. Training must remain synthetic and offline, with attribution based on corroborated evidence.