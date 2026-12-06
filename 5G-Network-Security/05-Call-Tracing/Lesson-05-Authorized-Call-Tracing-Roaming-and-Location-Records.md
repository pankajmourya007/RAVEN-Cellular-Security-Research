# Lesson 05: Authorized Call Tracing, Roaming, and Location Records

## 1. Learning Objectives

Learners will explain authorization and scope requirements for call-record review, describe how roaming can distribute records across home and visited networks, distinguish location-related records from precise real-time tracking, and document uncertainty and privacy safeguards in a synthetic case.

## 2. Introduction

Call tracing is a sensitive, purpose-bound analysis of authorized records—not an informal way to monitor people. A legitimate service-assurance or legal process defines who may access data, which subject or event is in scope, the time window, permitted record types, and retention. Roaming adds multiple administrative domains and record-generation points. Location-related information is especially sensitive and must not be inferred beyond what the authorized records and their precision support.

## 3. Technical Explanation

A call trace may combine IMS signaling, charging records, mobility events, and interconnect/roaming records. In a roaming scenario, the visited network may provide access and some service functions, while the home network retains subscription and service relationships; the precise split depends on architecture and roaming agreement. Records may be exchanged or mediated under defined business, security, and legal controls. Identifiers can differ across domains, requiring documented mappings.

Location-related records may refer to a cell, tracking area, service area, access point, or network event context. They are not equivalent to exact coordinates, continuous tracking, or proof that a particular person carried a device. Accuracy and temporal meaning depend on the source, method, sampling, configuration, and record semantics. A call record can show that a network event was recorded, but does not necessarily establish physical presence or human participation.

Before correlation, the analyst validates authority, scope, source provenance, schema, retention basis, time zone, clock accuracy, and completeness. Roaming mediation delays, clock differences, duplicate events, and identity translations may affect chronology. Findings should state the least specific supported conclusion and clearly separate data from inference.

## 4. Internal Working

An authorized request is logged and checked against a defined purpose and scope. Data custodians provide only approved fields and time ranges through controlled channels. The analyst validates each source and domain, maps identifiers using authorized reference data, normalizes time while preserving original timestamps, and records the transformation. A second reviewer checks joins, ambiguity, location precision, and potential over-collection. Results are minimized, access-logged, and retained or deleted according to the authorization and policy.

## 5. Architecture Diagram

```mermaid
flowchart LR
  AUTH[Documented authority, purpose, scope] --> HOME[Home-network records custodian]
  AUTH --> VIS[Visited-network records custodian]
  HOME --> MIN[Approved, minimized record package]
  VIS --> MIN
  MIN --> ANALYST[Authorized analyst]
  ANALYST --> REVIEW[Independent scope and inference review]
  REVIEW --> REPORT[Limited report with uncertainty]
  REPORT --> RET[Controlled retention / deletion]
  PUBLIC[Public observations or informal requests] -. not sufficient authority .-> STOP[Do not trace or disclose]
```

## 6. Protocols Involved

Call and mobility records may relate to IMS/SIP, 5GS registration and mobility, EPS mobility, charging, and roaming/interworking procedures. 3GPP TS 23.501/23.502 describe 5GS architecture/procedures; TS 23.228 and TS 24.229 cover IMS architecture and call control; TS 32-series specifications cover charging architecture and records. Data exchange and lawful access obligations vary by jurisdiction, operator, service, and agreement; standards do not themselves grant authority to access a record.

## 7. Hardware Involved

Records may originate from home and visited network core functions, IMS, charging/mediation platforms, and secure evidence systems. Analysts use controlled workstations and access-managed repositories. No radio or interception equipment is part of this lesson. Labs rely exclusively on fabricated cross-domain records.

## 8. Software and Tools

Use a local spreadsheet or approved case-management tooling with synthetic data. Review data dictionaries and authorization records before analysis. Do not query subscriber databases, use public lookup services, install tracking applications, monitor a live device, or upload real records to external tools. Real cases require organizationally approved systems and legal/privacy review.

## 9. Real-World Applications

Authorized call tracing supports service troubleshooting, roaming dispute resolution, fraud investigations, and legally governed inquiries. Home and visited operators may cooperate under documented agreements and applicable law. Location-related records may help establish network service context within stated limits, but must not be represented as exact or continuous location unless the source and method justify that claim.

## 10. Security Risks

Risks include unauthorized or overbroad requests, cross-border disclosure errors, identity-mapping mistakes, excessive location detail, insider misuse, record alteration, and false attribution. Roaming data can have inconsistent semantics and time bases. A device, subscription, and person are distinct entities; treating them as interchangeable can harm individuals. Retaining full source datasets after a narrow request increases privacy and breach impact.

## 11. Detection and Defense

Require documented authority, purpose limitation, minimization, dual approval where policy requires, and audited access. Validate cross-domain agreements and request authenticity; use encrypted transfer and integrity checks; segregate identity mappings; and enforce retention/deletion. Review location precision and source quality before reporting. Detect unusual record queries, bulk exports, repeat lookups, and access outside assigned cases. Provide independent review and a process for correcting errors.

## 12. Practical Lab

**Objective:** Review a fictional roaming call-record request for scope, data minimization, and evidentiary limits.

- **Required hardware:** Computer or paper worksheet.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Use the controlled custodian workflow in Section 5.
- **Setup requirements:** Use fabricated networks `HOME-DEMO` and `VISITED-DEMO`, invented IDs, and made-up events. No real subscriber, location, or call records.
- **Safe instructions:** Given a fictional request with an explicit authorized time interval and purpose, classify each proposed field as necessary, excessive, or unclear. Build a minimal synthetic timeline from home/visited records, preserve original and normalized timestamps, and label location evidence by its stated granularity. Do not search for a real person, infer coordinates, or attempt access to an operator system.
- **Expected output:** A short scope decision, minimized-field list, synthetic timeline, and report paragraph with explicit uncertainty.
- **Analysis questions:** Does an observed cell/event establish exact location? What can clock differences do to cross-network correlation? Why are subscription, device, and person not interchangeable? Which fields should be excluded from a narrow request?
- **Troubleshooting:** If authority, purpose, source, or field meaning is missing, mark the request incomplete and stop the analysis rather than filling gaps by assumption.
- **Security lessons learned:** Access must be authorized and proportionate; cross-domain records require careful provenance, minimization, and restrained conclusions.

## 13. Example Scenarios

A synthetic case includes a home-network call record and a visited-network mobility event with a coarse service-area label. The analyst reports that the records are temporally consistent within the documented clock tolerance and indicate network service in that area. The report explicitly states that it does not establish exact coordinates, device possession by a named person, or the contents of a conversation.

## 14. Important Terminology

Authorized request, scope, purpose limitation, home network, visited network, roaming, mediation, location record, service area, cell context, provenance, clock tolerance, data minimization, and evidentiary limitation.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 23.228, *IP Multimedia Subsystem (IMS); Stage 2*: https://www.3gpp.org/dynareport/23228.htm
- 3GPP TS 24.229, *IP multimedia call control protocol based on SIP and SDP; Stage 3*: https://www.3gpp.org/dynareport/24229.htm
- 3GPP TS 32.240, *Charging architecture and principles*: https://www.3gpp.org/dynareport/32240.htm
- NIST SP 800-122, *Guide to Protecting the Confidentiality of Personally Identifiable Information (PII)*: https://csrc.nist.gov/pubs/sp/800/122/final

## 16. Interview Questions

1. What must be established before an analyst accesses call or location records?
2. How can roaming complicate timeline and identity correlation?
3. What can a cell- or service-area record establish, and what can it not establish?
4. Why should home/visited network records be minimized and independently reviewed?

## 17. Knowledge Check

1. Does a lawful or authorized request automatically justify collecting every related record? **Answer:** No; scope and minimization still apply.
2. Does a network location record necessarily provide exact coordinates? **Answer:** No; precision and meaning depend on the source and method.
3. Does a subscription record alone prove which person used a device? **Answer:** No.

## 18. Summary

Authorized call tracing is governed by purpose, scope, access controls, and privacy safeguards. Roaming introduces multiple record sources and differing clocks and schemas. Location records support only conclusions justified by their stated granularity and provenance; reports should avoid conflating network, device, and person.