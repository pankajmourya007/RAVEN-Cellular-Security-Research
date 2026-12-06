# Lesson 01: Mobile-Originated and Mobile-Terminated Call Establishment

## 1. Learning Objectives

Learners will distinguish mobile-originated (MO) from mobile-terminated (MT) call setup, identify the roles of the UE, access/core network, IMS, and interconnect, separate signaling from media, and interpret synthetic call-flow records without tracing real subscribers.

## 2. Introduction

In packet-switched mobile networks, operator voice services commonly use IMS. A call has signaling procedures to request, route, alert, accept, and release the session, while media is negotiated and transported separately. “Mobile-originated” describes a call initiated by the mobile side; “mobile-terminated” describes a call destined for it. Exact call routing varies with roaming, interconnect, service configuration, and access technology, so diagrams here are conceptual rather than universal.

## 3. Technical Explanation

An MO call begins when the originating UE submits a session request using SIP through its IMS access path. IMS functions authenticate/register the subscriber, apply service logic, and route the request toward the destination network or another IMS endpoint. A destination response may indicate progress, alerting, acceptance, or failure. Once accepted, the session uses negotiated media parameters; the signaling path and media path may differ.

An MT call starts with an incoming session request routed toward the destination's home IMS. The network determines the serving UE context using authorized network procedures, pages or otherwise notifies the UE as required, and delivers session signaling when reachable. The UE may alert, accept, reject, or fail to respond. Service logic such as forwarding, voicemail, barring, or roaming treatment can alter the flow.

SIP responses and dialog identifiers help correlate signaling within scope, but a single record does not prove that a human answered or that media was exchanged. Media may be carried using RTP/RTCP or protected variants, and can traverse media resource or relay functions. Call Detail Records (CDRs), IMS traces, and charging records are generated for distinct operational purposes and have different field semantics. Correlate only with authorized records and account for clock, retention, and identifier mapping limits.

## 4. Internal Working

For MO service, the UE must have suitable access and IMS service context. SIP signaling traverses the configured IMS path, where policy, routing, and destination reachability are assessed. For MT service, an incoming request reaches the destination's IMS service domain, which resolves service and reachability state before delivering the request toward the UE. Provisional signaling indicates progress; final outcomes may reflect acceptance, rejection, timeout, or network failure. Media setup can begin or change as session negotiation proceeds. Release signaling ends the dialog, though accounting and records may be finalized asynchronously.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE1[Originating UE] -->|SIP signaling| P1[Serving IMS / P-CSCF]
  P1 --> S1[IMS service and routing functions]
  S1 -->|Interconnect / routing| S2[Destination IMS]
  S2 --> P2[Serving IMS / P-CSCF]
  P2 --> UE2[Destination UE]
  UE1 -. negotiated media path .-> MEDIA[Media relay / peer path]
  MEDIA -. media .-> UE2
  S1 --> REC[Authorized CDR and signaling records]
  S2 --> REC
```

## 6. Protocols Involved

SIP is specified by IETF RFC 3261 and related extensions; SDP offer/answer is specified by RFC 3264 and media descriptions. RTP and RTCP are specified by RFCs 3550 and related profiles. IMS architecture and services are specified in 3GPP TS 23.228, with IP multimedia call control and media aspects covered by relevant 24-series specifications, including TS 24.229. 5G system architecture and voice procedures depend on access and deployment and are described in TS 23.501/23.502. Always consult the release and operator profile under study.

## 7. Hardware Involved

Call setup may involve UE/modem, gNB or other access, packet core functions, IMS application and call-control servers, session border controllers, and media gateways/relays. Call records may be produced by IMS, charging, and operations platforms. Course study requires only a computer and synthetic traces; no radio or production network equipment is needed.

## 8. Software and Tools

Use offline Wireshark/tshark with synthetic SIP/SDP traces, sanitized sample CDRs, or a paper sequence. A private IMS simulator may be used only in an isolated authorized lab with fabricated endpoints. Never capture live calls, connect to public IMS services for testing, or upload signaling records to third-party services. Treat timestamps, addresses, and call identifiers as sensitive even in test environments.

## 9. Real-World Applications

MO/MT call-flow knowledge supports authorized service assurance, interoperability testing, incident triage, call-quality diagnosis, and billing-record validation. Operators use multiple record sources to determine whether a session was attempted, routed, answered, or released. These records are not a general-purpose way to locate a person and require authorization and careful interpretation.

## 10. Security Risks

Risks include signaling spoofing or misrouting, exposed IMS interfaces, weak authentication or authorization, malformed signaling, denial-of-service, media-path misconfiguration, toll fraud, and sensitive metadata leakage. Detailed call records can expose relationships and activity patterns. Incorrectly equating a SIP response with a completed human conversation may lead to false conclusions. Media encryption and lawful access requirements vary by deployment and jurisdiction.

## 11. Detection and Defense

Restrict IMS interfaces to authorized peers, validate signaling identities and trust boundaries, apply rate controls and robust parser updates, and protect interconnect and media resources. Monitor unusual call attempts, routing changes, abnormal response patterns, registration anomalies, and media-resource exhaustion. Correlate approved SIP events with charging and service records while preserving time-source and completeness caveats. Minimize retention and access to call metadata.

## 12. Practical Lab

**Objective:** Compare synthetic MO and MT call setup and identify which records support each lifecycle event.

- **Required hardware:** Computer only.
- **Required software:** Wireshark or text editor; synthetic SIP trace or paper sequence; optional fictional CDR worksheet.
- **Architecture:** Use the conceptual IMS topology in Section 5.
- **Setup requirements:** Use invented users such as `sip:alice@example.test` and `sip:bob@example.test`, reserved example domains, and synthetic timestamps. No live calls or public SIP endpoints.
- **Safe instructions:** Review two offline synthetic sequences, one MO and one MT. Mark request direction, provisional response, final outcome, and release; separately label any media negotiation. Compare each with a fictional CDR entry and note what the record does not establish. Do not send SIP traffic, attempt account registration, enumerate numbers, or identify real persons.
- **Expected output:** Two annotated sequence summaries and a table mapping event claims to supporting evidence and limitations.
- **Analysis questions:** How does MO differ from MT? Why can signaling and media paths differ? What evidence distinguishes an attempt from an answered session? What timing or clock issues complicate correlation?
- **Troubleshooting:** If a decoder labels a message unexpectedly, verify capture direction and SIP transaction/dialog context; do not infer call completion from one status line. If traces contain real identifiers, stop and replace them with synthetic data.
- **Security lessons learned:** Call-flow interpretation requires context, authorization, privacy safeguards, and evidence from more than a single message.

## 13. Example Scenarios

A synthetic MO trace shows a UE-originated INVITE, a provisional response, a successful final response, and a later release. The related mock record contains a session duration. The analyst reports that signaling indicates an accepted dialog and that the record suggests a billable session under the fictional system's definitions, but does not claim who spoke or what was said.

## 14. Important Terminology

MO, MT, IMS, SIP, SDP, dialog, transaction, provisional response, final response, media path, RTP, CDR, interconnect, P-CSCF, and session release. Refer to the applicable 3GPP and IETF specifications for normative definitions.

## 15. Research References

- 3GPP TS 23.228, *IP Multimedia Subsystem (IMS); Stage 2*: https://www.3gpp.org/dynareport/23228.htm
- 3GPP TS 24.229, *IP multimedia call control protocol based on SIP and SDP; Stage 3*: https://www.3gpp.org/dynareport/24229.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- IETF RFC 3261, *SIP: Session Initiation Protocol*: https://www.rfc-editor.org/rfc/rfc3261
- IETF RFC 3264, *An Offer/Answer Model with SDP*: https://www.rfc-editor.org/rfc/rfc3264
- IETF RFC 3550, *RTP: A Transport Protocol for Real-Time Applications*: https://www.rfc-editor.org/rfc/rfc3550

## 16. Interview Questions

1. What distinguishes an MO call from an MT call at the service-flow level?
2. Why can a SIP dialog and a media path traverse different functions?
3. What can and cannot be inferred from a successful final SIP response?
4. Why should call records be correlated cautiously across systems?

## 17. Knowledge Check

1. Does a SIP success response prove that a human conversation occurred? **Answer:** No; it indicates a protocol outcome, not human activity or media content.
2. Must signaling and media follow the same network path? **Answer:** No.
3. Can ordinary call-flow knowledge determine a person's real-time location? **Answer:** No; this course does not provide subscriber tracking methods.

## 18. Summary

MO and MT calls follow different initiation paths through IMS, but both separate SIP session signaling from negotiated media. SIP traces, CDRs, and service records answer different questions and must be correlated under authorization. Synthetic offline flows are sufficient for learning call establishment and its evidentiary limits.