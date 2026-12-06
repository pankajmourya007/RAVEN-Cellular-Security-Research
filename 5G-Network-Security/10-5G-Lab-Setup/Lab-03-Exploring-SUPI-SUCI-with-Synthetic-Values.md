# Lab 03: Exploring SUPI/SUCI with Synthetic Values

## 1. Learning Objectives

Learners will distinguish SUPI from SUCI, explain the purpose and limits of subscriber-identity concealment, classify fields in a fictional identity-flow worksheet, and identify safe handling practices without generating cryptographic SUCI values or using real subscriber information.

## 2. Introduction

SUPI is a permanent subscription identity. SUCI is a concealed representation of SUPI used in applicable 5G procedures to reduce exposure of the permanent identity. SUCI is not a guarantee of complete anonymity: routing/protection-related information and surrounding signaling or metadata may still be observable or linkable. This lab uses labels such as `SUPI-DEMO-A` and `SUCI-DEMO-A` as semantic placeholders, not as standards-valid identifier encodings. The activity is a paper-based, offline exercise; it does not calculate SUCI, inspect radio traffic, or identify any subscriber.

## 3. Technical Explanation

The form of a SUPI depends on the subscription identifier type; IMSI is one possible SUPI format. A SUCI is constructed according to standardized formats and a selected protection scheme, with home-network public-key parameters in schemes that use them. Its components and encoding are defined by 3GPP and vary according to the identifier type and configuration. It is not simply a universally reversible “encrypted string.” Authorized home-network procedures use the corresponding protected key material to process the concealed identity as specified.

Concealment protects the permanent identity in relevant signaling contexts, but does not suppress all metadata or eliminate correlation through repeated observations, temporary identifiers, timing, location context, logs, or other data. A placeholder such as `SUCI-DEMO-A` represents only “a concealed-identity role” in this lab; it has no cryptographic value and cannot be decoded. Do not invent realistic-looking digits or copy real values into the worksheet.

## 4. Internal Working

Learners review a fictional data-flow diagram showing a UE presenting a placeholder SUCI in an applicable identity procedure, access-network forwarding, and authorized home-network identity processing. They classify each placeholder by role and identify which data should be protected, minimized, or excluded from routine logs. They then evaluate short claims about privacy, marking what the diagram supports and what it cannot establish. No cryptographic calculations, real encodings, key material, external lookups, or network interactions are performed.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE-DEMO-A<br/>holds subscription context] -->|SUCI-DEMO-A placeholder<br/>applicable procedure only| RAN[RAN-DEMO-A<br/>forwards modeled signaling]
  RAN --> AMF[AMF-DEMO-A<br/>serving function]
  AMF --> HOME[HOME-ID-DEMO<br/>authorized identity processing]
  HOME -.->|SUPI-DEMO-A placeholder<br/>restricted context only| AUTH[Authorized subscription / authentication function]
  AMF --> OUT[Registration processing continues]
  META[Timing / routing / signaling metadata] -. may remain observable .-> OBS[Privacy review: assess linkage risk]
  EXT[External lookup / identity harvesting] -. not part of exercise .-> STOP[Do not perform]
```

## 6. Protocols Involved

The lab discusses identity handling in 5GS registration, NAS, and the standardized SUPI/SUCI concepts in 3GPP TS 23.003, TS 24.501, and TS 33.501. The diagram does not encode NAS information elements or specify the full identity-protection procedure. Protection scheme details, fields, and applicability depend on standards release and configuration. No protocol messages are generated, captured, decoded, or transmitted.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No SIM, USIM reader, UE, gNB, SDR, antenna, or telecom equipment is required. Do not connect a device to cellular infrastructure, capture radio traffic, or radiate. Any separate RF work requires distinct authorization, suitable containment, and regulatory review; it is outside this lab.

## 8. Software and Tools

Use a pencil, document editor, or offline diagramming tool. No cryptographic library, SUCI generator, identifier decoder, packet analyzer, scanner, subscriber lookup service, or external website is needed. Do not paste identity values or keys into online tools. Placeholder labels are explanatory tokens only; they are not valid SUPI/SUCI values and must not be used to test an implementation.

## 9. Real-World Applications

Understanding the difference between permanent and concealed identity helps engineers review registration privacy, minimize sensitive identity exposure, design log-redaction policies, and assess residual metadata risks. Synthetic identity-flow diagrams can support education and design reviews without exposing subscriber records. Real implementations should be assessed against current specifications, configuration, and authorized evidence rather than inferred from a conceptual worksheet.

## 10. Security Risks

Risks include placing real SUPI, SUCI, keys, or subscriber records in training materials; confusing a placeholder with a valid standardized encoding; assuming SUCI conceals every field or prevents all correlation; exposing identity in logs or support exports; mishandling home-network key material; and attempting to collect identifiers from live radio systems. Pseudonyms and temporary identifiers can remain linkable in context. Identity data is sensitive even when it does not directly name a person.

## 11. Detection and Defense

Use unmistakable alphabetic `DEMO` placeholders and label every artifact fictional. Keep real identifiers and private keys out of worksheets, logs, screenshots, and shared storage. Apply supported SUCI protection configurations and protect associated home-network key material in operational systems; limit permanent-identity access, minimize and redact logs, restrict retention, and audit access. Assess metadata and linkage risks as well as payload protection. Stop if real identity data is introduced and follow the data owner's handling process; do not query or test the value externally.

## 12. Practical Lab

**Objective:** Classify fictional SUPI/SUCI placeholders and assess what identity protection does—and does not—demonstrate.

- **Required hardware:** Paper worksheet or offline computer; no telecom equipment.
- **Required software:** Text editor or spreadsheet; no decoder, generator, or packet tool.
- **Architecture:** Use the conceptual UE → RAN → AMF → home-network identity-processing flow in Section 5.
- **Setup requirements:** Use only `UE-DEMO-A`, `RAN-DEMO-A`, `AMF-DEMO-A`, `HOME-ID-DEMO`, `SUPI-DEMO-A`, and `SUCI-DEMO-A`. These are semantic placeholders, not standards-valid identifiers. Do not include numeric subscriber values, keys, real network names, or real records.
- **Safe instructions:** Create a table with columns `placeholder`, `conceptual role`, `where it may be handled`, `sensitivity`, and `safe conclusion`. Add rows for `SUPI-DEMO-A`, `SUCI-DEMO-A`, and `GUTI-DEMO-A` (temporary identity, included only for comparison). Draw arrows showing the conceptual signaling path and mark permanent identity processing as restricted to authorized home-network context. Beside the diagram, assess three statements: “SUCI is the permanent identity”; “SUCI prevents every kind of correlation”; and “a placeholder proves a real network used a particular protection scheme.” Mark each true/false/unsupported and explain. Do not construct realistic values, perform encryption/decryption, use keys, run tools, decode captures, search identifiers, collect radio traffic, or contact any network.
- **Expected output:** A role-and-sensitivity table, annotated fictional flow, and short explanation of at least two limits of SUCI-related privacy claims.
- **Analysis questions:** How does SUPI differ from SUCI? Why is `SUCI-DEMO-A` not a decodable SUCI? What metadata may remain relevant to privacy? What additional evidence would be required to assess an actual implementation, and who must authorize access to it?
- **Troubleshooting:** If a value looks like a real or standards-valid subscriber identifier, remove it and replace it with an alphabetic DEMO placeholder; do not validate or search for it. If unsure about field semantics, consult the current 3GPP specifications without entering real identity data into external services.
- **Security lessons learned:** SUCI reduces exposure of permanent identity in applicable procedures but does not guarantee anonymity. Use fictional placeholders, protect identity data throughout its lifecycle, and avoid unsupported attribution.

## 13. Example Scenarios

A fictional reviewer sees `SUCI-DEMO-A` in a training diagram and claims that it proves the home network's protection scheme is correctly configured. The instructor clarifies that the string is only a role label, not a standards-valid value or test result. The reviewer changes the claim to say the diagram illustrates the intended privacy concept and records that actual configuration and behavior require separately authorized, standards-based validation. No real identifier or key is introduced.

## 14. Important Terminology

SUPI, SUCI, IMSI-based SUPI, concealed identifier, protection scheme, home-network public key, private-key material, NAS, 5GS registration, metadata, linkage, temporary identity, placeholder, and identity minimization.

## 15. Research References

- 3GPP TS 23.003, *Numbering, addressing and identification*: https://www.3gpp.org/dynareport/23003.htm
- 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS)*: https://www.3gpp.org/dynareport/24501.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- Course reference: `04-Subscriber-Identity/Lesson-02-SUPI-SUCI-5G-GUTI-and-IMEI.md`.
- Consult the applicable current specification release; identifier formats and protection details may vary.

## 16. Interview Questions

1. What is the distinction between SUPI and SUCI?
2. Why is SUCI not equivalent to complete anonymity?
3. Why should a diagram placeholder not be treated as a valid identifier or cryptographic test vector?
4. Which operational controls protect identity data beyond the air-interface procedure?

## 17. Knowledge Check

1. Is `SUCI-DEMO-A` a standards-valid SUCI that can be decoded? **Answer:** No; it is an explanatory placeholder only.
2. Does SUCI eliminate every possible source of subscriber correlation? **Answer:** No; metadata, repeated observations, logs, and other context may remain linkable.
3. Is IMSI the only possible SUPI format? **Answer:** No; it is one possible SUPI format.
4. Does this lab require real identifiers, cryptographic operations, radio capture, or a live network? **Answer:** No; it is an offline classification exercise using fictional labels.

## 18. Summary

SUPI is a permanent subscription identity; SUCI is a concealed representation used in applicable procedures to reduce direct exposure. Protection depends on standardized behavior and correct configuration, and does not remove all metadata or linkage risks. This lab treats all values as non-decodable fictional placeholders, performs no cryptography, and uses no real identity data, radio activity, or network access.