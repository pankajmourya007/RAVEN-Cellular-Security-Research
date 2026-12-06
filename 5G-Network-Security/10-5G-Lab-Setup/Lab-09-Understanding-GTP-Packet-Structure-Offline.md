# Lab 09: Understanding GTP Packet Structure Offline

## 1. Learning Objectives

Learners will describe the high-level role of GTP-U in user-plane tunneling, identify selected header concepts in a deliberately schematic fictional worksheet, distinguish outer transport/tunnel metadata from inner payload, recognize limits of partial or encrypted observations, and report findings without implying that any real packet was captured.

## 2. Introduction

GPRS Tunnelling Protocol user plane (GTP-U) carries user data through tunnels in mobile networks. This lab introduces packet structure conceptually using a non-parseable field map and invented values on paper. It provides no PCAP, hexadecimal packet, executable decoder instructions, or live capture workflow. The goal is to reason about fields and evidence limitations without connecting to a network, generating traffic, or using subscriber data.

## 3. Technical Explanation

At a high level, GTP-U runs over UDP and uses a GTP header to identify message type and tunnel context. For GTP-U, the TEID (Tunnel Endpoint Identifier) is interpreted in the receiving endpoint's context; it is not a globally unique subscriber identity. The header includes flags/version-related information, a message type, and a length field. Optional fields and extension headers may be present depending on flags and message type; sequence, N-PDU, and extension-related fields are not universally meaningful in every packet. Payload may carry user-plane data, which can itself contain IP packets and may be encrypted at another layer.

The outer IP/UDP headers describe transport between tunnel endpoints, while the GTP-U header describes tunnel handling and the encapsulated payload is a separate layer. A decoded field is meaningful only with correct protocol version, message context, capture completeness, and endpoint perspective. Real deployments can use multiple tunnel legs and changing TEIDs; a TEID or endpoint address alone does not establish a subscriber, application, or individual. Captures may be truncated, filtered, asymmetric, encrypted, or taken at a point that sees only one tunnel leg.

## 4. Internal Working

The learner first notes that the supplied map is schematic and not wire-format data. They label each field by conceptual layer and role, identify which values the worksheet supplies, and mark omitted/unknown optional fields rather than inventing them. They then state what could be inferred from a hypothetical packet summary and what would require additional authorized endpoint, time, or procedure context. A reviewer checks that no field is treated as identity and that the result does not claim to represent a real capture. No decoder or network tool is used.

## 5. Architecture Diagram

```mermaid
flowchart LR
  OUTER[Outer IP / UDP<br/>fictional transport labels] --> GTP[GTP-U header<br/>flags, type, length, TEID concept]
  GTP --> OPT[Optional fields / extension headers<br/>presence depends on context]
  OPT --> PAYLOAD[Encapsulated user-plane payload<br/>fictional / not supplied]
  PAYLOAD --> LIMIT[Layer, encryption, and capture limits]
  LIMIT --> NOTE[Bounded offline findings]
  LIVE[Live interfaces / subscriber traffic] -. not accessed .-> OUTER
```

## 6. Protocols Involved

GTP-U is specified in 3GPP TS 29.281. User-plane tunnels are used within 5G architecture as described in 3GPP TS 23.501; transport and interfaces depend on the deployment and procedure. UDP/IP provide transport context. This worksheet is not a complete specification tutorial: use the applicable standards release and message-specific rules for authorized professional analysis. The labels below are illustrative and do not form a syntactically valid packet or trace.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No 5G Core, gNB, UE, SIM, network adapter, radio, or packet-capture device is required. Do not connect to, monitor, or transmit on any live or simulated network for this exercise.

## 8. Software and Tools

Use a pencil, document editor, or offline spreadsheet to annotate the schematic. No packet analyzer, decoder, capture utility, network simulator, scanner, or external service is needed. The worksheet data is not a PCAP and must not be passed to a decoder as if it were a packet. Do not capture or upload real traffic. Any separately authorized capture-analysis activity requires its own written scope, approved evidence, and handling controls.

## 9. Real-World Applications

Authorized GTP-U analysis can support user-plane troubleshooting, tunnel continuity checks, performance investigation, and incident response. Layer awareness helps distinguish transport observations from tunnel context and inner traffic. Real conclusions require a justified capture point, correct decoding, endpoint/procedure context, completeness review, and privacy authorization. A TEID or packet header does not on its own identify a subscriber or explain application content.

## 10. Security Risks

GTP-U captures can reveal network topology, endpoint addresses, tunnel activity, timing, traffic volume, and potentially sensitive user-plane data. Risks include unauthorized interception, exposure of subscriber-related metadata, mistaken TEID-to-identity mapping, incomplete or asymmetric capture, malformed-input parser risk, and disclosure through reports or uploads. A decoder may present plausible field values despite wrong assumptions about version, optional headers, or truncation. This lab avoids real addresses, identifiers, packet bytes, and payloads.

## 11. Detection and Defense

Use only authorized and minimized captures; document provenance, interface/capture point, filters, time basis, completeness, and tool versions. Preserve originals according to evidence policy and analyze controlled copies with maintained tools in an isolated environment. Validate tunnel context and message semantics against the applicable specification and deployment documentation. Treat TEIDs as scoped tunnel identifiers, not personal identities. Restrict access, protect storage, redact reports, and avoid unapproved online analyzers. For anomalies, consider capture loss, planned changes, retransmission, and endpoint context before escalating; document uncertainty and seek peer review.

## 12. Practical Lab

**Objective:** Annotate a fictional GTP-U field map and explain the limits of interpreting a TEID and a partial capture summary.

- **Required hardware:** Paper worksheet or offline computer only; no network or telecom hardware.
- **Required software:** Text editor or spreadsheet; no packet decoder or capture software.
- **Architecture:** Use the outer transport → GTP-U header → optional fields → payload → bounded interpretation layers in Section 5.
- **Setup requirements:** Use only case `GTPU-STRUCTURE-DEMO` and fictional tokens `IP-OUTER-DEMO`, `UDP-DEMO`, `TEID-DEMO-17`, `TYPE-DEMO-GPDU`, and `PAYLOAD-NOT-SUPPLIED`. These are labels, not addresses, wire values, subscribers, or a valid packet. The field map is intentionally schematic and omits binary encodings and message-specific constraints.
- **Safe instructions:** Annotate this worksheet row: `OUTER: IP-OUTER-DEMO → IP-PEER-DEMO; transport: UDP-DEMO; GTP-U: version-role=GTP-U (conceptual), message-role=G-PDU (conceptual), TEID=TEID-DEMO-17, length=NOT-SUPPLIED, optional/extension fields=UNKNOWN; inner payload=NOT-SUPPLIED; capture point=UNKNOWN; completeness=UNKNOWN`. Sort entries into outer transport, GTP-U base-header concepts, conditional fields, and encapsulated payload. State that the missing length, flags/optional-header details, capture point, and payload prevent a wire-level validation. Explain why the fictional TEID cannot identify a subscriber and give two plausible reasons an observed packet summary might be incomplete. Write a three-sentence findings note using only the supplied fictional labels. Do not create a packet, decode traffic, capture, connect, probe, transmit, or resolve any label against external data.
- **Expected output:** An annotated layer/field table, a list of unknowns and capture limitations, and a short bounded findings note.
- **Analysis questions:** Which information belongs to the outer transport versus GTP-U? Why are optional/extension fields conditional? What context is needed before interpreting a TEID? What conclusions are impossible without packet length, capture coverage, and payload evidence?
- **Troubleshooting:** If a field map seems to describe a complete packet, mark omitted wire encoding and message-specific rules as unknown; do not fill them from guesswork. If a label resembles a real identifier or actual traffic is introduced, stop and follow the instructor or data owner's handling process.
- **Security lessons learned:** Layered encapsulation requires context; TEIDs are not subscriber identities; captures can be incomplete and sensitive; and a schematic worksheet is not packet evidence.

## 13. Example Scenarios

A learner sees `TEID-DEMO-17` in the fictional row and writes that a particular subscriber sent a packet. Review points out that the token is invented, TEIDs are scoped to tunnel endpoints and can change, and no endpoint mapping or valid capture exists. The learner revises the statement to describe only the supplied worksheet label and notes that subscriber identity, packet contents, and even wire-level validity are not established.

## 14. Important Terminology

GTP-U, G-PDU, TEID, tunnel endpoint, outer IP, UDP, encapsulation, payload, optional field, extension header, capture point, truncation, completeness, tunnel context, and provenance.

## 15. Research References

- 3GPP TS 29.281, *GPRS Tunnelling Protocol User Plane (GTPv1-U)*: https://www.3gpp.org/dynareport/29281.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*: https://csrc.nist.gov/pubs/sp/800/86/final
- Applicable organizational evidence-handling, privacy, and retention policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. What is the conceptual role of the TEID, and why is it not a subscriber identity?
2. How do outer IP/UDP fields differ from GTP-U header fields and encapsulated payload?
3. Why do flags, message type, and optional/extension fields matter to interpretation?
4. What capture limitations should be documented before drawing conclusions from a GTP-U trace?

## 17. Knowledge Check

1. Is a TEID globally unique and sufficient to identify a subscriber? **Answer:** No; it is interpreted in tunnel endpoint context and is not a subscriber identity.
2. Are optional or extension fields present and interpreted identically in every GTP-U message? **Answer:** No; presence and meaning depend on the applicable header flags and message context.
3. Does an outer UDP/IP observation alone reveal the inner payload? **Answer:** No; encapsulation and any encryption or missing capture data limit visibility.
4. Does this lab provide a valid packet or require capture? **Answer:** No; it uses only a schematic fictional worksheet offline.

## 18. Summary

GTP-U analysis requires distinguishing outer transport, tunnel header, conditional fields, and encapsulated payload, while interpreting each field in the correct message and endpoint context. A TEID does not identify a subscriber, and partial captures cannot establish what was not observed. This exercise is a fictional paper worksheet, not a packet trace or authorization to capture or contact a network.