# Lesson 01: SDR and RF Research Equipment

## 1. Learning Objectives

Describe software-defined radio (SDR), antennas, spectrum tools, timing, and shielding categories. State legal and safety limits without operational transmission guidance.

## 2. Introduction

A legitimate telecom research bench may include SDRs, antennas, spectrum analyzers, signal generators, GPS-disciplined clocks, and shielded enclosures. Equipment capability does not confer permission to radiate or interact with public networks.

## 3. Technical Background

An SDR converts radio-frequency signals to digital samples and applies software-defined processing. Ettus Research publishes USRP SDR product families for research and prototyping. Other platform categories include general-purpose SDRs, test measurement equipment, and development boards. Each device has frequency, bandwidth, power, synchronization, and regulatory limits.

## 4. Architecture and Internal Working

Antennas connect to RF front ends. The SDR digitizes or synthesizes signals under software control. A host computer processes samples. A disciplined clock can provide timing reference. Shielding and conducted paths contain energy for authorized isolated work.

## 5. Architecture Diagram

```mermaid
flowchart LR
  ANT[Antenna or conducted path] <--> RF[RF front end]
  RF <--> SDR[SDR]
  SDR <--> HOST[Research host]
  CLK[Timing reference] --> SDR
  SHIELD[Authorized containment] <--> RF
```

## 6. Protocols and Interfaces Involved

Device drivers, host APIs, sample streams, Ethernet or USB interfaces, and timing inputs vary by product. Protocol behavior is determined by authorized software and configuration, which this course does not provide.

## 7. Security Mechanisms

Isolation, authorization, RF containment, equipment inventory, access control, and spectrum monitoring reduce risk. Legal permission and local radio regulations govern any transmission.

## 8. Attack Surface Analysis

| Equipment category | Research purpose | Limit |
| --- | --- | --- |
| SDR platform | Sample-based radio research in authorized settings | Frequency, power, legal limits |
| Spectrum analyzer | Observation and measurement | Does not prove transmitter identity |
| Signal generator | Authorized test stimulus | Radiating use restricted |
| GPS-disciplined clock | Timing reference | Does not authorize network access |
| Shielding | Containment for isolated benches | Must be verified for the setup |

## 9. Threat Model

Unauthorized transmission can interfere with public networks and violate law. Prerequisites for harm include radiating equipment outside containment or authorization.

## 10. Documented Vulnerabilities and Research

SDR platforms are measurement and research tools. Their existence does not prove a 5G product vulnerability. Basin et al. does not validate RF equipment behavior.

## 11. Red Team Research Perspective

Inventory equipment, frequency capability, containment, authorization, and measurement purpose. Prefer receive-only or conducted, shielded, authorized arrangements. Never transmit toward public infrastructure.

## 12. Detection and Defensive Controls

Operators monitor unauthorized transmitters, interference, and abnormal cell behavior. Research facilities document equipment, containment checks, and responsible operators.

## 13. Research Exercise

**Objective.** Build a fictional bench inventory. Use vendor documentation categories only.

Fields: equipment category, purpose, frequency capability if documented, containment method, authorization basis, limitations, and safety owner. Do not configure transmission.

## 14. Example Scenarios

If a spectrum observation shows an unknown signal, report the measurement and uncertainty. Do not identify its source or claim a rogue base station without inventory and core evidence.

## 15. Important Terminology

*SDR* means software-defined radio. *Conducted path* means a cabled RF connection rather than radiated transmission. *Containment* means keeping RF energy within an authorized controlled environment.

## 16. Research References

- Ettus Research, *USRP Software Defined Radio (SDR) online catalog*. [Product catalog](https://www.ettus.com/all-products/)
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*. [Specification history](https://www.3gpp.org/dynareport/38300.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. What does an SDR do?
2. Why is authorization needed for transmission?
3. What does a spectrum observation prove?

## 18. Knowledge Check

1. SDR ownership authorizes radiation? **No.**
2. Spectrum peak proves rogue base station? **No.**
3. Shielding replaces authorization? **No.**

## 19. Summary

SDR and RF equipment support authorized measurement and isolated research. Capability, containment, law, and authorization are separate conditions.