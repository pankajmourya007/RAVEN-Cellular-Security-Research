# Lesson 05: Ghidra, GNU Radio, Scapy, Prometheus, and Grafana

## 1. Learning Objectives

Distinguish reverse-engineering, radio signal-processing, packet-manipulation, metrics, and visualization tools. State each tool’s evidence limits.

## 2. Introduction

A fictional research team uses different tools for compiled-code analysis, radio samples, packet inspection, metrics, and dashboards. Each tool answers a different question and produces a different evidence type.

## 3. Technical Background

Ghidra describes itself as a software reverse-engineering framework for analyzing compiled code. GNU Radio describes itself as free and open-source software radio. Scapy describes itself as a Python program and powerful interactive packet-manipulation program. Prometheus describes itself as an open-source systems monitoring and alerting toolkit that collects and stores time-series metrics. Grafana documentation states that Grafana OSS enables users to query, visualize, alert on, and explore metrics, logs, and traces wherever they are stored.

## 4. Architecture and Internal Working

Reverse-engineering software examines binaries and supported code structures. GNU Radio processes radio samples through software-defined signal-processing components. Scapy can construct, send, receive, dissect, and forge network packets in authorized contexts. Prometheus collects time-series metrics. Grafana queries connected data sources and presents dashboards, alerts, and exploration views.

## 5. Architecture Diagram

```mermaid
flowchart LR
  BIN[Authorized binary artifact] --> GH[Ghidra analysis]
  RF[Authorized radio samples] --> GNU[GNU Radio processing]
  CAP[Authorized packet artifact] --> SC[Scapy dissect and inspect]
  MET[Instrumented NF metrics] --> PROM[Prometheus time series]
  PROM --> GRAF[Grafana dashboards and alerts]
  GH --> EV[Scoped evidence records]
  GNU --> EV
  SC --> EV
  GRAF --> EV
```

## 6. Protocols and Interfaces Involved

Ghidra operates on binary formats and processor architectures. GNU Radio operates on sample streams and radio hardware interfaces. Scapy operates on packet protocols. Prometheus uses metric and label models. Grafana connects to data-source APIs. None of these interfaces replaces 3GPP interface evidence.

## 7. Security Mechanisms

Authorized artifacts, isolated hosts, synthetic data, access control, protected samples and captures, minimized metrics, and log redaction limit risk. Tool capability does not confer permission to probe, transmit, or access a network.

## 8. Attack Surface Analysis

| Tool | Research use | Evidence limit |
| --- | --- | --- |
| Ghidra | Static analysis of an authorized binary | Does not prove runtime network behavior |
| GNU Radio | Signal-processing research with authorized samples or equipment | Does not prove a transmitter identity |
| Scapy | Interactive packet construction, dissection, and inspection in authorized contexts | Packet capability does not authorize network use |
| Prometheus | Time-series metrics and alerting rules | Metric absence does not prove a specific failure |
| Grafana | Querying and visualizing connected telemetry | Dashboard display does not prove cause |

## 9. Threat Model

Unauthorized packet sending, radio transmission, binary handling, or telemetry access can cause harm or expose sensitive data. Prerequisites include system access and missing authorization. This lesson provides no operational probing or exploitation procedure.

## 10. Documented Vulnerabilities and Research

Vendor and project documentation establishes each tool’s stated purpose and architecture. It does not establish vulnerabilities in 5G products. Findings still require identified components, versions, provenance, and scoped evidence.

## 11. Red Team Research Perspective

Record artifact origin, tool version, input type, query or analysis scope, timestamp basis, completeness, and interpretation limits. Keep raw samples, captures, metrics, and function decisions separate.

## 12. Detection and Defensive Controls

Operators protect analytical workstations, control Prometheus targets and Grafana access, minimize labels containing sensitive identifiers, audit dashboard and query activity, and retain evidence under authorization.

## 13. Research Exercise

**Objective.** Classify five synthetic tool outputs. Use the references below.

| Output | Supported conclusion |
| --- | --- |
| Decompiled function in an authorized binary | Static code observation |
| Signal-processing graph completes | Authorized sample-processing stage |
| Saved packet dissected offline | Packet structure at capture point |
| Metric series shows a rate change | Telemetry observation for its cohort |
| Dashboard panel displays the change | Visualization of queried telemetry |

State why none proves a production authorization decision without NF records.

## 14. Example Scenarios

If Prometheus shows rising denials and Grafana displays them, the supported finding is a telemetry trend. A producer authorization conclusion still requires the producer’s operation-level decision record.

## 15. Important Terminology

*Reverse engineering* means analyzing compiled software structure and behavior. *Time series* means timestamped measurements. *Data source* means a system Grafana queries. *Packet dissection* means decoding packet fields for inspection.

## 16. Research References

- National Security Agency, *Ghidra is a software reverse engineering (SRE) framework*. [Ghidra project](https://ghidra-sre.org/)
- GNU Radio, *GNU Radio – Free & Open Source Software Radio*. [GNU Radio website](https://www.gnuradio.org/)
- Scapy, *Introduction*. [Scapy documentation](https://scapy.readthedocs.io/en/latest/introduction.html)
- Prometheus, *Overview*. [Prometheus documentation](https://prometheus.io/docs/introduction/overview/)
- Grafana Labs, *Grafana documentation*. [Grafana documentation](https://grafana.com/docs/grafana/latest/)

## 17. Technical Interview Questions

1. Which tools analyze binaries, radio samples, packets, metrics, and dashboards?
2. Why does a dashboard trend not prove causation?
3. What authorization is needed before packet or radio tool use?

## 18. Knowledge Check

1. Grafana creates the underlying NF decision? **No.**
2. Scapy capability alone authorizes network probing? **No.**
3. Prometheus stores time-series metrics? **Yes, per its documentation.**

## 19. Summary

Ghidra, GNU Radio, and Scapy analyze artifacts, samples, and packets. Prometheus stores metrics, and Grafana visualizes queried telemetry. Each output remains limited to its input and provenance.