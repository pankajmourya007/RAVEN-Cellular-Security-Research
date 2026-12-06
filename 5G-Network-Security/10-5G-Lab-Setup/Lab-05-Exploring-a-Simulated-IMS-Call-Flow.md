# Lab 05: Exploring a Simulated IMS Call Flow

## 1. Learning Objectives

Learners will describe the high-level roles of IMS functions in a fictional session attempt, distinguish IMS registration context from a call dialog, trace the modeled signaling lifecycle, separate SIP signaling from media, and document uncertainty without attributing activity to a real subscriber.

## 2. Introduction

The IP Multimedia Subsystem (IMS) provides service functions that support IP-based communication. SIP is commonly used for session signaling; SDP may describe media parameters. A conceptual call flow helps learners reason about roles and lifecycle without running a simulator or creating network traffic. This lab is a paper-based, fictional exercise: its sequence is not a complete standards trace, implementation recipe, or proof of a real call.

## 3. Technical Explanation

At a high level, an IMS access path can involve a UE and a Proxy-CSCF (P-CSCF); routing and serving service functions can involve I-CSCF and S-CSCF roles, depending on deployment and procedure. An INVITE requests a session. Provisional responses indicate progress; a final response communicates acceptance or failure. ACK and dialog procedures complete relevant exchanges; BYE commonly requests termination of an established dialog. Actual SIP behavior includes transaction and dialog rules, optional services, authentication, routing, and extensions.

IMS registration establishes service context and is distinct from a later session attempt. Registration acceptance does not prove a call occurred or guarantee that a later call succeeds. SDP can express offer/answer parameters, but does not prove that media was successfully exchanged; signaling and media paths may differ. IMS functions and message sequences vary by 3GPP release, operator configuration, access type, and service logic. This exercise abstracts those details and should not be used to infer a universal deployment flow.

## 4. Internal Working

The learner first records that the source is a fictional classroom worksheet with no packet provenance. They then trace the invented sequence from registered service context to INVITE routing, provisional progress, final response, ACK, and termination. They label the roles as conceptual, note that authentication and other procedures are intentionally omitted, and separate SIP events from any hypothetical media exchange. Findings describe only the supplied model; no identity resolution or cross-system correlation is attempted.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE1 as UE-A-DEMO
  participant P as P-CSCF-DEMO
  participant I as I-CSCF-DEMO
  participant S as S-CSCF-DEMO
  participant UE2 as UE-B-DEMO
  participant M as MEDIA-PATH-DEMO
  Note over UE1,S: Fictional registration context already exists; not a call
  UE1->>P: INVITE (modeled session request)
  P->>I: Route request (abstracted)
  I->>S: Select/route serving function (abstracted)
  S->>UE2: Deliver modeled request
  UE2-->>S: 180 Ringing (fictional progress)
  S-->>UE1: Provisional progress
  UE2-->>S: 200 OK (modeled final response)
  S-->>UE1: Final response
  UE1->>S: ACK (modeled acknowledgment)
  UE1-->>M: Hypothetical media negotiation/path (not demonstrated)
  UE1->>S: BYE (modeled session termination)
  Note over UE1,UE2: No SIP packets, registration, call, or media are generated
```

## 6. Protocols Involved

SIP is specified by IETF RFC 3261; SDP offer/answer is specified by RFC 3264. IMS architecture and SIP/SDP use are covered by 3GPP TS 23.228 and TS 24.229, respectively. Exact procedures and profiles are release- and deployment-dependent. The diagram is an educational abstraction, not a normative message sequence, complete IMS trace, or interoperability result. No RTP/RTCP or media protocol exchange occurs in this lab.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No handset, SIM, modem, radio, IMS appliance, or network interface is needed. The exercise does not authorize placing or receiving calls, radiating, registering with any IMS service, or connecting to a carrier or public network.

## 8. Software and Tools

Use a pencil, document editor, or offline diagramming tool to annotate the sequence. No IMS simulator, SIP client, packet analyzer, capture utility, or external service is required. Do not install or run telecom software for this exercise. If a separate course activity later uses a simulator, it requires independently documented authorization, isolation, scope, and safeguards; this lab does not supply or imply those permissions.

## 9. Real-World Applications

Authorized IMS call-flow analysis can assist service assurance, troubleshooting, interoperability review, and incident response. Distinguishing registration from call state helps prevent incorrect assumptions; mapping signaling roles can help locate where an authorized service workflow may have progressed or failed. Operational conclusions require complete-enough evidence, knowledge of the relevant profile, appropriate access, and privacy review. A call-flow diagram alone cannot establish user intent, conversation content, or precise device location.

## 10. Security Risks

SIP/IMS records can expose identities, contact data, routing details, and communication patterns. Misinterpretation can falsely attribute a call or overstate acceptance, answer, or media exchange. Real-world risks also include exposed interfaces, misconfigured trust boundaries, signaling abuse, and unauthorized capture or disclosure. This lab avoids operational techniques and real identity fields; learners should not substitute production or personal data into its worksheet.

## 11. Detection and Defense

Protect IMS interfaces and interconnects with authenticated, policy-checked procedures and current security controls. Validate signaling state, apply suitable rate controls, and monitor anomalous registration churn, routing changes, and abnormal session patterns. For authorized analysis, minimize captured fields, protect evidence, document source, clocks, capture limitations, and applicable release/profile, and redact reports. State explicitly whether a conclusion is a direct observation, protocol interpretation, or unresolved inference. Do not treat successful registration as evidence that a call occurred.

## 12. Practical Lab

**Objective:** Trace a fictional IMS call attempt from modeled registered context through signaling progress and termination, while distinguishing protocol events from unsupported real-world claims.

- **Required hardware:** Paper worksheet or offline computer only; no telecom or network hardware.
- **Required software:** Text editor or diagramming tool; no simulator, SIP client, or packet tool.
- **Architecture:** Annotate Section 5's conceptual UE / P-CSCF / I-CSCF / S-CSCF flow.
- **Setup requirements:** Use only the invented case `IMS-CALL-DEMO`, endpoints `UE-A-DEMO` and `UE-B-DEMO`, functions ending in `-DEMO`, and relative event labels `EVENT-DEMO-01` through `EVENT-DEMO-06`. All are worksheet tokens, not routable addresses, real identities, or SIP headers. Assume registration context is already modeled; do not model or perform actual registration.
- **Safe instructions:** On paper, annotate this fictional sequence: `EVENT-DEMO-01: UE-A-DEMO requests a session (INVITE)`; `EVENT-DEMO-02: serving path indicates request processing (100 Trying)`; `EVENT-DEMO-03: destination side indicates progress (180 Ringing)`; `EVENT-DEMO-04: destination side returns a modeled final success response (200 OK)`; `EVENT-DEMO-05: origin side acknowledges (ACK)`; `EVENT-DEMO-06: origin side requests dialog termination (BYE)`. Draw arrows among conceptual roles, mark the separate registration context, and label any media path “not evidenced.” List at least three omitted items, such as authentication details, actual headers/transaction identifiers, SDP, media evidence, and source provenance. State what the sequence does and does not support. Do not transmit SIP, register, place calls, capture traffic, run a simulator, scan, probe, or contact any endpoint.
- **Expected output:** An annotated sequence diagram, a lifecycle table with event and interpretation columns, and a concise findings note distinguishing modeled observations from unknowns.
- **Analysis questions:** Why is the assumed registration state not a call? What does each provisional/final response represent at a high level? Does 200 OK prove a person answered or media flowed? Which omitted context would be necessary in a real authorized analysis?
- **Troubleshooting:** If the sequence is treated as universal, add a note that IMS procedures vary by profile and deployment. If the modeled final response is called proof of a conversation, revise the claim to refer only to the fictional signaling event. If real data is introduced, stop and follow the instructor or data owner's handling policy.
- **Security lessons learned:** Keep registration, call signaling, and media evidence distinct. Use authorized, minimized data, respect privacy, and report only what the evidence supports.

## 13. Example Scenarios

A fictional exercise shows a modeled INVITE followed by provisional progress, 200 OK, ACK, and BYE. A learner reports that the scenario contains a modeled successful final signaling response and later termination request. The learner explicitly avoids claiming a person answered, media flowed, or a particular real subscriber made a call because the worksheet contains no validated endpoint identity, SDP, media evidence, or source provenance.

## 14. Important Terminology

IMS, SIP, SDP, UE, P-CSCF, I-CSCF, S-CSCF, registration context, INVITE, provisional response, final response, ACK, BYE, transaction, dialog, signaling, media path, and provenance.

## 15. Research References

- 3GPP TS 23.228, *IP Multimedia Subsystem (IMS); Stage 2*: https://www.3gpp.org/dynareport/23228.htm
- 3GPP TS 24.229, *IP multimedia call control protocol based on SIP and SDP; Stage 3*: https://www.3gpp.org/dynareport/24229.htm
- 3GPP TS 33.203, *3G security; Access security for IP-based services*: https://www.3gpp.org/dynareport/33203.htm
- IETF RFC 3261, *SIP: Session Initiation Protocol*: https://www.rfc-editor.org/rfc/rfc3261
- IETF RFC 3264, *An Offer/Answer Model with SDP*: https://www.rfc-editor.org/rfc/rfc3264
- Consult the applicable current 3GPP release and organizational authorization, privacy, and evidence-handling policies.

## 16. Interview Questions

1. How does IMS registration differ from a SIP session dialog?
2. Which IMS roles may appear in a high-level session-routing model, and why can actual flows differ?
3. What can and cannot be inferred from a final SIP response without media evidence?
4. How would you document uncertainty and privacy considerations when reviewing authorized signaling records?

## 17. Knowledge Check

1. Does a successful IMS registration prove a call occurred? **Answer:** No; registration context and call dialogs are separate.
2. Does a modeled 200 OK prove that a person answered or media flowed? **Answer:** No; it represents only a fictional signaling event.
3. Is every IMS call required to follow the exact diagram shown? **Answer:** No; procedures vary by deployment, profile, access, and release.
4. Does this lab generate SIP traffic or contact an IMS endpoint? **Answer:** No; it is a paper/offline exercise.

## 18. Summary

IMS call flows use signaling roles and procedures that depend on deployment and standards profile. Registration context, SIP dialog events, and media exchange are distinct and should not be conflated. This lab uses a fictional paper sequence to explore those distinctions safely, with no simulator, live call, network activity, or real subscriber data.