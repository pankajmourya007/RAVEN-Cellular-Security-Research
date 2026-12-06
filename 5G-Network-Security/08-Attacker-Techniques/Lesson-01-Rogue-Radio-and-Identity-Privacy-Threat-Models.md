# Lesson 01: Rogue Radio and Identity-Privacy Threat Models

## 1. Learning Objectives

Learners will explain rogue-radio risks at a conceptual level, identify identity and metadata exposures, distinguish evidence from speculation, and develop a defensive response plan using synthetic observations without transmitting, intercepting, or tracking real devices.

## 2. Introduction

Radio access is a trust boundary: devices must select and communicate with networks under standardized procedures, and operators must protect identity, service integrity, and availability. A rogue or misconfigured radio environment can create privacy or service risks, but an unusual signal or device symptom alone does not establish malicious activity. This lesson is strictly defensive. It does not explain how to build, configure, or operate an impersonating base station.

## 3. Technical Explanation

Threat modeling considers adversary capability, physical access, radio conditions, device behavior, network configuration, and the data at risk. Potential harms include identity exposure under specific protocol or configuration conditions, service disruption, downgrade or misconfiguration effects, location inference, and collection of metadata. 5G protections such as SUCI reduce exposure of permanent subscription identity in applicable procedures, but their effectiveness depends on configuration, key management, device/network support, and procedure context. Temporary identifiers and metadata may still be linkable through repeated observations or auxiliary records.

The presence of an unfamiliar cell, a change in signal strength, battery drain, or a dropped call is not conclusive evidence of a rogue transmitter. Coverage, mobility, device software, congestion, and benign network maintenance can produce similar effects. Defensive assessment should combine authorized network configuration, validated device telemetry, appropriately scoped RF compliance monitoring, and corroborated operational reports. Attribution should be cautious and evidence-led.

## 4. Internal Working

A privacy review maps how device identity and signaling metadata move across UE, access network, core, and operational systems. Analysts identify protocol protections, configuration dependencies, and failure modes, then assess collection, access, retention, and correlation risk. Reports are triaged by authorized personnel who preserve only necessary evidence, validate timestamps and equipment context, and compare against known network changes. Mitigations may include configuration correction, key lifecycle improvements, operator-side monitoring, device updates, privacy controls, and user communication. Any RF investigation must be conducted under specific authority and validated containment; this course lab uses no RF collection.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[User equipment] -->|Protected procedures and temporary identity where applicable| RAN[Authorized access network]
  RAN --> CORE[Core identity and security functions]
  CORE --> LOG[Minimized operational telemetry]
  LOG --> SOC[Authorized security review]
  CONFIG[Approved configuration and change records] --> SOC
  REPORT[User symptom report] --> TRIAGE[Evidence-led triage]
  SOC --> TRIAGE
  UNKNOWN[Unverified radio observation] -. not proof alone .-> TRIAGE
  TRIAGE --> RESP[Scoped mitigation and privacy-preserving communication]
```

## 6. Protocols Involved

Relevant protections and behavior are described in 3GPP TS 33.501 for 5G security architecture, TS 23.003 for numbering and identities, TS 24.501 for 5GS NAS, TS 38.331 for NR RRC, and TS 38.300 for NR/NG-RAN overall description. Actual behavior is release-, capability-, and configuration-dependent. This lesson does not provide operational radio procedures or instructions for interacting with unauthorized cells.

## 7. Hardware Involved

Potentially relevant equipment includes UE/modem hardware, RAN equipment, core functions, secure key-management infrastructure, and authorized spectrum-compliance monitoring systems. Device indicators are imperfect and should not be treated as forensic proof. No SDR, antenna, SIM reader, test transmitter, or live device capture is needed for the exercise.

## 8. Software and Tools

Use policy documents, synthetic event tables, privacy-impact worksheets, and approved operator configuration/telemetry review. Do not use fake-base-station tools, identity collectors, public-network scanners, or location-tracking services. Do not capture or decode private radio communications. Any production telemetry review must be authorized, access-controlled, minimized, and governed by applicable privacy rules.

## 9. Real-World Applications

Threat models inform network configuration assurance, security operations, device-vendor coordination, privacy impact assessments, incident response, and user education. They help teams prioritize identity protections and distinguish actionable anomalies from normal radio variability. Good communication prevents unsupported claims while ensuring credible risks are escalated appropriately.

## 10. Security Risks

Risks include permanent-identity exposure in unsupported or misconfigured procedures, correlation of temporary identifiers, metadata-based location inference, service denial, malicious or accidental configuration drift, false attribution, and overcollection during investigation. Public claims based on weak indicators can create unnecessary alarm or expose sensitive network details. Countermeasures that disrupt legitimate service may also harm users.

## 11. Detection and Defense

Maintain supported device and network configurations, protect subscription-identity keys, verify identity-protection procedures, control network changes, and minimize identity data in logs. Correlate reports with authorized configuration and change evidence; establish confidence levels and document alternative explanations. Provide a clear escalation path to the operator or organizational security team. If RF monitoring is warranted, ensure legal authority, trained personnel, approved equipment, bounded scope, and privacy protections. Communicate user-facing advice conservatively and never promise that a consumer indicator definitively detects a rogue radio.

## 12. Practical Lab

**Objective:** Triage a fictional identity-privacy concern using a synthetic evidence table and write a cautious defensive response.

- **Required hardware:** Computer or paper worksheet; no radio equipment or mobile capture device.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Use the evidence and reporting paths in Section 5.
- **Setup requirements:** Use fictional site `campus-lab.invalid`, device `UE-DEMO`, and placeholder identifiers only. No RF scans, captures, external queries, or real subscriber data.
- **Safe instructions:** Review fictional observations: a device reports two service interruptions during a scheduled coverage change; an approved change record shows a nearby cell software update; synthetic logs show no identity-protection alarm; an unverified online post alleges tracking. Create an evidence table with source, timestamp confidence, corroboration, privacy sensitivity, and alternative explanations. Recommend next steps limited to authorized configuration review and user support. Do not attempt to locate a transmitter or identify a person.
- **Expected output:** A one-page triage memo distinguishing confirmed facts, hypotheses, unknowns, and safe escalation steps.
- **Analysis questions:** Which observations are weak indicators? What evidence would corroborate a configuration issue? How do SUCI and temporary identifiers reduce different risks? How can investigations themselves create privacy harm?
- **Troubleshooting:** If any material contains real identifiers or location details, stop, remove them, and replace with obvious synthetic placeholders.
- **Security lessons learned:** Anomalies require corroboration; protect identity data and avoid operational collection without authority.

## 13. Example Scenarios

A fictional user reports repeated network loss and fears their identity is being tracked. Support checks only authorized service health and maintenance records, explains that symptoms alone cannot identify a cause, and escalates a verified configuration discrepancy to the operator security team. No attempt is made to identify or locate a radio source.

## 14. Important Terminology

Rogue radio, trust boundary, SUCI, SUPI, temporary identity, metadata, correlation, configuration drift, corroboration, confidence level, privacy impact, and evidence minimization.

## 15. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 23.003, *Numbering, addressing and identification*: https://www.3gpp.org/dynareport/23003.htm
- 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS)*: https://www.3gpp.org/dynareport/24501.htm
- 3GPP TS 38.331, *NR; Radio Resource Control (RRC) protocol specification*: https://www.3gpp.org/dynareport/38331.htm
- 3GPP TS 38.300, *NR and NG-RAN Overall Description*: https://www.3gpp.org/dynareport/38300.htm
- NIST Privacy Framework: https://www.nist.gov/privacy-framework

## 16. Interview Questions

1. Why is an unfamiliar cell or dropped call not proof of malicious activity?
2. Which conditions affect the privacy benefit of SUCI?
3. How can analysts preserve evidence while minimizing identity collection?
4. What governance is required before any RF investigation?

## 17. Knowledge Check

1. Does a consumer handset symptom definitively identify a rogue radio? **Answer:** No; multiple benign causes may produce similar symptoms.
2. Does SUCI eliminate every form of identity correlation? **Answer:** No; protection is procedure- and configuration-dependent, and metadata may remain linkable.
3. Is this lesson's lab allowed to collect live RF or subscriber identifiers? **Answer:** No; it is synthetic and offline.

## 18. Summary

Rogue-radio risk should be analyzed through evidence-led threat modeling, not unsupported attribution or unauthorized collection. 5G identity protections reduce specific exposures but depend on correct deployment and do not erase metadata risk. Defensive work prioritizes corroboration, configuration assurance, privacy minimization, authorized escalation, and careful communication.