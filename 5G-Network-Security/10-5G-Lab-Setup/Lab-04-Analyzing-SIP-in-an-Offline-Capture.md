# Lab 04: Analyzing SIP in an Offline Capture

## 1. Learning Objectives

Learners will identify common SIP request and response roles in a fictional call attempt, distinguish a transaction from a dialog, construct a cautious event timeline from an offline text excerpt, recognize sensitive signaling metadata, and state what a partial SIP sample cannot prove.

## 2. Introduction

Session Initiation Protocol (SIP) carries signaling for session setup, modification, and termination in IMS and other systems. An offline excerpt can illustrate message order and protocol roles without interacting with a service. This lab uses invented, non-parseable labels in a worksheet; it does not provide a real PCAP file or instruct learners to capture traffic. A SIP response may describe signaling state, but it does not alone prove that a person answered, media flowed, or a call was experienced by a human.

## 3. Technical Explanation

A SIP transaction associates a request with its responses; a dialog is a longer-lived peer relationship identified by dialog context such as Call-ID and local/remote tags. CSeq and method help interpret request sequencing, while Via and branch information help transaction processing. INVITE commonly initiates a session attempt; provisional responses such as 100 Trying or 180 Ringing indicate progress, while a final response communicates an outcome. ACK has distinct behavior depending on the final response class. BYE is commonly used to terminate an established dialog. Actual flows can include proxies, authentication, retransmissions, forks, provisional responses, cancellations, failures, and extensions.

Session Description Protocol (SDP), when present, describes media/session parameters and offer-answer exchanges; it is not itself proof that media was successfully exchanged. A capture only reflects what was visible at its capture point and may be filtered, incomplete, encrypted, or missing packets. Real SIP fields can reveal identities, routing, addresses, relationships, and timing. The lab excerpt intentionally replaces such fields with explanatory labels and is not syntactically complete SIP or a valid trace.

## 4. Internal Working

An analyst first confirms authorization and source provenance, then reviews an offline working copy. For a real capture, integrity, completeness, capture point, time basis, filters, and privacy handling are documented before interpretation. In this paper exercise, learners label each fictional row as request, provisional response, final response, acknowledgment, or termination; place rows on a timeline; identify the modeled transaction/dialog; and list missing evidence. The analyst separates direct observations from inferences and avoids attributing the events to a person. No network capture, packet decoding, or live protocol activity occurs.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant A as UA-A-DEMO
  participant P as IMS-PROXY-DEMO
  participant B as UA-B-DEMO
  A->>P: INVITE (fictional session attempt)
  P->>B: Forward modeled request
  B-->>P: 180 Ringing (fictional progress)
  P-->>A: 180 Ringing
  B-->>P: 200 OK (modeled final response)
  P-->>A: 200 OK
  A->>P: ACK (modeled dialog confirmation)
  A->>P: BYE (modeled termination)
  P->>B: Forward modeled termination
  Note over A,B: Text worksheet only; no real SIP messages or media
```

## 6. Protocols Involved

The lesson discusses SIP as specified in IETF RFC 3261 and SDP offer/answer as specified in RFC 3264. IMS-specific SIP/SDP behavior is described by 3GPP TS 24.229, with IMS architecture in TS 23.228. The rows in this lab are conceptual annotations, not actual message headers, binary packet fields, complete IMS procedures, or an interoperability test. No RTP/media packets are provided or generated.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No phone, SIM, modem, network interface, capture appliance, radio, or IMS equipment is needed. Do not place or receive live calls, connect to public SIP services, or radiate. Any separate technical exercise must have its own written authorization and verified isolation; this lab does not authorize one.

## 8. Software and Tools

Use a pencil, document editor, or offline spreadsheet to annotate the fictional table. No Wireshark, tshark, capture utility, SIP client, scanner, or external analysis service is required. If a separate course module later supplies an authorized synthetic PCAP, use only its stated offline instructions and reviewed tools; do not capture live traffic or upload artifacts. The text rows here are deliberately non-parseable and should not be imported as a real capture.

## 9. Real-World Applications

SIP analysis supports authorized troubleshooting of call setup, service routing, registration-related issues, and interoperability. Transaction/dialog distinctions help analysts understand retries and call progression, while SDP can help describe negotiated session parameters. Production analysis requires authorized evidence, deployment-specific context, privacy controls, and a careful account of capture limitations. A signaling record is not a transcript and does not establish what participants said or intended.

## 10. Security Risks

Captures and logs may expose SIP identities, contact details, IP addresses, topology, call timing, and communication relationships; SDP may disclose media-related addresses and parameters. Risks include unauthorized interception, retention or sharing of captures, parser vulnerabilities in malformed files, mistaken attribution, overclaiming call completion, and treating metadata as harmless. Incomplete or asymmetric capture can omit messages and create a false timeline. This lab avoids valid identities, real addresses, complete SIP headers, and live traffic.

## 11. Detection and Defense

Use only authorized, minimized evidence and preserve provenance, integrity, time basis, capture point, and filter details. Restrict access to captures, protect storage, redact identifiers in reports, and apply retention limits. Review parsers using trusted, updated tools in a controlled environment for separately authorized file analysis. Distinguish observation (e.g., a fictional 200 OK row) from interpretation (e.g., an accepted signaling response) and unsupported conclusions (e.g., a person spoke). Stop if real subscriber data or unauthorized captures appear, and follow the applicable evidence-handling process.

## 12. Practical Lab

**Objective:** Annotate a fictional, offline SIP call-flow excerpt and report what the signaling sequence supports and leaves unknown.

- **Required hardware:** Paper worksheet or offline computer; no network or telecom hardware.
- **Required software:** Text editor or spreadsheet; no packet analyzer or capture tool is required.
- **Architecture:** Use the conceptual UA-A → IMS proxy → UA-B flow in Section 5.
- **Setup requirements:** Use only the invented case `SIP-OFFLINE-DEMO` and tokens `CALL-DEMO-A`, `UA-A-DEMO`, `UA-B-DEMO`, and `TIME-DEMO-01` through `TIME-DEMO-06`. These are worksheet labels, not real SIP header values or a parseable capture. Do not enter real names, phone numbers, addresses, domains, credentials, Call-IDs, or captured traffic.
- **Safe instructions:** Review this fictional event table on paper: `TIME-DEMO-01 / UA-A-DEMO / INVITE / session attempt begins`; `TIME-DEMO-02 / IMS-PROXY-DEMO / 100 Trying / request processing indicated`; `TIME-DEMO-03 / UA-B-DEMO / 180 Ringing / progress indicated`; `TIME-DEMO-04 / UA-B-DEMO / 200 OK / modeled final success response`; `TIME-DEMO-05 / UA-A-DEMO / ACK / modeled acknowledgment`; `TIME-DEMO-06 / UA-A-DEMO / BYE / modeled termination request`. Order the rows, classify each method/status, identify which events are transaction-related versus dialog progression at this simplified level, and draw a timeline. Mark at least three capture limitations or omitted elements, including the absence of real headers, SDP/media evidence, and provenance. State that the excerpt cannot establish a human answer or media exchange. Do not capture, decode, transmit, call, register, scan, probe, or contact any SIP endpoint.
- **Expected output:** An annotated fictional timeline, a request/response classification table, and a short findings paragraph separating observations from inferences and unknowns.
- **Analysis questions:** What does each provisional/final response indicate at a high level? Why are transaction and dialog not interchangeable? What does a 200 OK row fail to prove? How could missing capture coverage affect interpretation?
- **Troubleshooting:** If a row appears to prove more than its label supports, narrow the statement to the modeled signaling event. If real capture data is introduced, stop, do not redistribute it, and notify the responsible instructor or data owner under applicable handling policy.
- **Security lessons learned:** SIP metadata is sensitive; offline analysis still requires authorization, provenance, privacy controls, and limits on attribution. A synthetic row is not evidence of live behavior.

## 13. Example Scenarios

A learner sees the fictional 200 OK row and writes “the user answered the call.” The reviewer points out that the row represents only a modeled final signaling response; there are no validated dialog headers, endpoint context, SDP, media evidence, or corroborating authorized records. The learner revises the finding to “the fictional sequence includes a successful final response” and notes that human participation and media exchange are unknown.

## 14. Important Terminology

SIP, IMS, UA, request, response, INVITE, provisional response, final response, ACK, BYE, transaction, dialog, Call-ID, CSeq, Via, tag, SDP, offer-answer, capture point, and provenance.

## 15. Research References

- IETF RFC 3261, *SIP: Session Initiation Protocol*: https://www.rfc-editor.org/rfc/rfc3261
- IETF RFC 3264, *An Offer/Answer Model with SDP*: https://www.rfc-editor.org/rfc/rfc3264
- 3GPP TS 23.228, *IP Multimedia Subsystem (IMS); Stage 2*: https://www.3gpp.org/dynareport/23228.htm
- 3GPP TS 24.229, *IP multimedia call control protocol based on SIP and SDP; Stage 3*: https://www.3gpp.org/dynareport/24229.htm
- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*: https://csrc.nist.gov/pubs/sp/800/86/final
- Consult current applicable standards and organizational authorization, evidence-handling, privacy, and retention policies.

## 16. Interview Questions

1. How does a SIP transaction differ from a dialog?
2. What can provisional and final responses establish in a limited trace?
3. Why does a successful SIP response not prove that a person spoke or media flowed?
4. Which provenance and privacy details should accompany an offline capture analysis?

## 17. Knowledge Check

1. Is a provisional response such as 180 Ringing a final session outcome? **Answer:** No; it indicates progress.
2. Does a fictional 200 OK line prove a human answered or media was exchanged? **Answer:** No; it is only a modeled signaling observation.
3. Are a SIP transaction and dialog identical concepts? **Answer:** No; a transaction is request/response processing, while a dialog represents a longer-lived relationship.
4. Does this lab require a live capture or SIP endpoint? **Answer:** No; it uses only an offline fictional worksheet.

## 18. Summary

SIP traces can illustrate session signaling, but accurate interpretation depends on transaction/dialog context, completeness, provenance, and deployment-specific behavior. SIP and SDP metadata can be sensitive, and signaling does not by itself prove human participation or media exchange. This lab uses an intentionally non-parseable fictional event table offline, with no live capture, endpoint contact, or real subscriber data.