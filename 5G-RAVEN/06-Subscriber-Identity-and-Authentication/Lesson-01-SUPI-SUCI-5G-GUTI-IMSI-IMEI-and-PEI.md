# Lesson 01: SUPI, SUCI, 5G-GUTI, IMSI, IMEI, and PEI

## 1. Learning Objectives

Distinguish permanent subscription identity, concealed identity, temporary identity, and equipment identity. State what each identifier proves.

## 2. Introduction

A fictional log contains several identifiers. One is permanent, one concealed, one temporary, and one describes equipment. Treating them as interchangeable corrupts privacy analysis and correlation.

## 3. Technical Background

The Subscription Permanent Identifier (SUPI) identifies a subscription. In an IMSI-based format, it contains the International Mobile Subscriber Identity (IMSI). The Subscription Concealed Identifier (SUCI) conceals the SUPI for applicable initial signaling using the home network public key. The 5G Globally Unique Temporary Identifier (5G-GUTI) is a temporary identity assigned by the serving network. IMEI identifies equipment in applicable contexts; PEI is the broader 5G equipment identifier concept.

## 4. Architecture and Internal Working

The UE presents a concealed identity during applicable initial registration. The home network can recover the SUPI. The serving network may assign a temporary identity for later procedures. Equipment identity serves device-management purposes and is distinct from subscription identity.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE and USIM] -->|SUCI| SN[Serving network]
  SN -->|SUCI for home processing| HN[Home network]
  HN -->|Recovered SUPI internally| SUB[Subscription record]
  SN -->|5G-GUTI| UE
  UE -.->|Equipment identity where required| SN
```

## 6. Protocols and Interfaces Involved

NAS registration conveys applicable subscription identity representations. The home network deconceals SUCI to recover SUPI. Temporary identifiers are used in serving-network procedures. Equipment identification follows applicable NAS procedures.

## 7. Security Mechanisms

SUCI protects SUPI exposure during applicable initial signaling. Temporary identifiers limit repeated permanent-identity use. Neither mechanism makes a subscriber anonymous to authorized network functions. Metadata, behavior, and network records can still support correlation under lawful and authorized processing.

## 8. Attack Surface Analysis

| Identifier | Concept | Privacy limit |
| --- | --- | --- |
| SUPI | Permanent subscription identity | Must be protected and minimized |
| SUCI | Concealed SUPI representation | Does not hide all metadata |
| 5G-GUTI | Temporary serving identity | Can still be correlated within network records |
| IMSI | Permanent identity in applicable legacy or IMSI-based formats | Exposure enables tracking concerns |
| IMEI/PEI | Equipment identity | Distinct from subscription identity |

## 9. Threat Model

An observer positioned near initial access signaling may attempt identity solicitation or correlation. Prerequisites depend on radio reachability and network behavior. Impact requires evidence of identifier exposure or linkability, not merely the presence of a radio signal.

## 10. Documented Vulnerabilities and Research

Published identity-privacy research has examined SUCI deployment and residual exposure. Basin et al. formally analyzed 5G AKA assumptions. Neither establishes that a particular network exposes a real SUPI.

## 11. Red Team Research Perspective

Use synthetic identifiers only. Record identifier type, procedure, protection state, and correlation assumptions. Never collect or publish a real SUPI, IMSI, or authentication secret.

## 12. Detection and Defensive Controls

Operators verify SUCI provisioning and home public keys, monitor abnormal identity requests, protect subscription records, and minimize retained identifiers. Equipment identity access requires authorization.

## 13. Research Exercise

**Objective.** Classify five synthetic identifiers. Use TS 33.501 and TS 23.003 concepts.

| Identifier label | Type |
| --- | --- |
| Permanent subscription identity | SUPI |
| Concealed SUPI representation | SUCI |
| Temporary serving identity | 5G-GUTI |
| Legacy permanent identity | IMSI |
| Equipment identity | IMEI/PEI |

State why equipment identity cannot prove subscription ownership.

## 14. Example Scenarios

If a log contains a temporary identifier, correlate it only within its assignment scope and validity interval. If a SUCI is present, do not record the recovered SUPI unless the authorized investigation specifically requires it.

## 15. Important Terminology

*SUPI* means Subscription Permanent Identifier. *SUCI* means Subscription Concealed Identifier. *5G-GUTI* means 5G Globally Unique Temporary Identifier. *PEI* means Permanent Equipment Identifier.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)

## 17. Technical Interview Questions

1. What is the difference between SUPI and SUCI?
2. Why is 5G-GUTI temporary?
3. Why does equipment identity not prove subscription identity?

## 18. Knowledge Check

1. SUCI is a permanent identifier? **No, it conceals SUPI.**
2. IMEI identifies subscription? **No, equipment.**
3. Does SUCI provide anonymity to the home network? **No.**

## 19. Summary

Keep subscription, concealed, temporary, and equipment identities separate. Each proves a different attribute and carries different privacy limits.