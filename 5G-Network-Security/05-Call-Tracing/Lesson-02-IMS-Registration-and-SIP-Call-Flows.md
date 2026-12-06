# Lesson 02: IMS Registration and SIP Call Flows

## 1. Learning Objectives

Learners will describe IMS registration at a high level, identify common SIP roles and message phases in registration and session setup, distinguish registration state from call state, and analyze synthetic flows with attention to authorization and privacy.

## 2. Introduction

IMS registration makes a user’s service identity reachable through an IMS domain under operator policy. It is not itself a phone call. SIP is used for registration and session signaling, while IMS functions provide security, routing, service logic, and interconnection. A registered identity may still be unavailable, barred, or subject to service-specific conditions; registration alone does not prove that a call was placed or answered.

## 3. Technical Explanation

The UE discovers and reaches an IMS proxy, commonly a Proxy-Call Session Control Function (P-CSCF), through the configured access path. It sends a SIP REGISTER request for an address-of-record and receives responses as registration proceeds. IMS authentication and security association procedures depend on the 3GPP profile; the serving CSCF (S-CSCF) handles registration state and service triggering, with other functions such as the I-CSCF involved in selection and routing. Exact message sequences vary by deployment, access, and standards release.

After registration, a UE may initiate or receive sessions using SIP. A SIP INVITE establishes a session attempt; provisional responses indicate progress; a final response communicates acceptance or failure; ACK and dialog procedures complete relevant exchanges; BYE or other mechanisms terminate a dialog. Re-INVITE or UPDATE can modify session parameters. SDP conveys media descriptions and negotiation parameters. Signaling records may be protected or partially unavailable to passive observers, and media may use encrypted RTP profiles.

Registration expiry, refresh, de-registration, mobility, and network failures influence reachability. Multiple devices, public identities, private identities, and service profiles can complicate interpretation. Do not assume one visible SIP identity maps directly to one natural person or one handset.

## 4. Internal Working

At a conceptual level, registration establishes an authenticated service context: the UE sends REGISTER, IMS security procedures authenticate the subscriber according to the profile, and IMS assigns/maintains serving state and registration lifetime. Later session signaling uses that context to route requests and invoke configured services. A call-flow analyst distinguishes registration transactions from call dialogs and correlates by the appropriate SIP identifiers and time window. Logs must be interpreted with the network's topology, privacy protections, clock quality, and retention context.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE as UE
  participant P as P-CSCF
  participant I as I-CSCF / routing
  participant S as S-CSCF
  UE->>P: SIP REGISTER (synthetic identity)
  P->>I: Registration request via trusted IMS path
  I->>S: Select/route to serving CSCF
  S-->>UE: Authentication challenge / registration response (profile-dependent)
  UE->>S: Authenticated registration continuation
  S-->>UE: Registration accepted / expiry context
  Note over UE,S: Registration state is distinct from a later SIP call dialog
  UE->>P: Later SIP INVITE (separate session transaction)
  P->>S: Route session request
```

## 6. Protocols Involved

SIP is specified by IETF RFC 3261, with extensions such as registration event behavior in related RFCs. SDP offer/answer is specified by RFC 3264. IMS architecture is specified by 3GPP TS 23.228; SIP/SDP use in IMS is specified in TS 24.229; IMS security architecture is described in TS 33.203; 5G system architecture and security context are covered in TS 23.501 and TS 33.501. Follow release-specific and operator-specific requirements.

## 7. Hardware Involved

UEs and modems use the access network to reach packet core and IMS functions. P-CSCF, I-CSCF, S-CSCF, application servers, session border controllers, and security gateways may run on protected operator compute infrastructure. No hardware is needed for offline learning; simulated flows should remain in a private host-only lab.

## 8. Software and Tools

Use Wireshark/tshark to inspect synthetic SIP traces, a text-based call-flow diagram, or a local IMS simulator with fabricated identities. Ensure no endpoints route to public services. Do not run registration scanners, enumerate public SIP servers, capture real IMS sessions, or attempt to bypass authentication. Use reserved `.test` names and redact all identifiers in any class materials.

## 9. Real-World Applications

IMS registration and SIP analysis supports operator provisioning checks, voice-service troubleshooting, roaming validation, interoperability testing, and incident response. Registration state can explain why a subscriber service appears reachable or unavailable, while SIP session records help investigate call setup failures. Proper diagnosis requires authorized access to network logs and knowledge of service configuration.

## 10. Security Risks

Threats include stolen or misused credentials, exposed SIP interfaces, registration hijacking, misconfigured trust boundaries, spoofed or malformed signaling, denial-of-service, overly verbose error messages, and leakage of public identities or contact metadata. An attacker may exploit weak interconnect controls, while logs can expose communication patterns. This course does not provide live endpoint discovery, credential attacks, or interception steps.

## 11. Detection and Defense

Require authenticated, policy-checked registration; protect IMS interfaces and interconnect; validate SIP syntax and dialog state; limit request rates; and keep software and security profiles current. Monitor anomalous registration churn, unexpected device or contact changes, authentication failures, abnormal INVITE patterns, and unusual service routing. Protect logs, reduce identity fields, maintain accurate synchronized clocks, and establish approved workflows for correlating registration and call events.

## 12. Practical Lab

**Objective:** Distinguish a synthetic IMS registration transaction from a subsequent SIP session dialog.

- **Required hardware:** Computer only.
- **Required software:** Wireshark or text editor; synthetic SIP message set or paper sequence.
- **Architecture:** Use the sequence diagram in Section 5.
- **Setup requirements:** Use identities such as `sip:subscriber-a@example.test`; use fabricated Call-ID values and private timestamps. No public SIP accounts or endpoints.
- **Safe instructions:** Annotate a mock REGISTER exchange and a separate INVITE dialog. Identify request method, response phase, registration lifetime if present, and dialog lifecycle. Create a fictional event timeline without real names, phone numbers, IP addresses, or credentials. Do not transmit SIP messages, register to public services, enumerate identities, or capture live traffic.
- **Expected output:** A two-part flow diagram and a comparison table stating what registration evidence establishes versus what call-dialog evidence establishes.
- **Analysis questions:** Does successful registration prove a call occurred? Which fields help correlate a dialog within a synthetic trace? Why can identity values be sensitive even in signaling metadata? What context is needed before attributing an event?
- **Troubleshooting:** If the synthetic trace is incomplete, mark missing messages and avoid inferring success. If message ordering is unclear, use transaction and dialog context rather than sorting on a single identifier.
- **Security lessons learned:** Registration and calls are distinct states; interpret signaling only within authorized, complete-enough context and protect metadata.

## 13. Example Scenarios

A fictional subscriber completes a REGISTER transaction, but a later INVITE receives a service-unavailable response. The analyst reports that registration was accepted in the synthetic sample and that the separate call attempt failed; neither record proves device presence at a precise location or human intent. The report notes that the trace is partial and uses fabricated identities.

## 14. Important Terminology

IMS, SIP, REGISTER, INVITE, ACK, BYE, dialog, transaction, P-CSCF, I-CSCF, S-CSCF, address-of-record, contact, registration expiry, SDP, and Call-ID. Consult relevant 3GPP and IETF specifications for normative definitions.

## 15. Research References

- 3GPP TS 23.228, *IP Multimedia Subsystem (IMS); Stage 2*: https://www.3gpp.org/dynareport/23228.htm
- 3GPP TS 24.229, *IP multimedia call control protocol based on SIP and SDP; Stage 3*: https://www.3gpp.org/dynareport/24229.htm
- 3GPP TS 33.203, *3G security; Access security for IP-based services*: https://www.3gpp.org/dynareport/33203.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- IETF RFC 3261, *SIP: Session Initiation Protocol*: https://www.rfc-editor.org/rfc/rfc3261
- IETF RFC 3264, *An Offer/Answer Model with SDP*: https://www.rfc-editor.org/rfc/rfc3264

## 16. Interview Questions

1. What is the purpose of IMS registration, and what does it not prove?
2. How do SIP transactions and dialogs differ conceptually?
3. What roles do P-CSCF and S-CSCF play at a high level?
4. What evidence is needed to distinguish a registration event from an answered call?

## 17. Knowledge Check

1. Is SIP REGISTER itself a call? **Answer:** No; it establishes or refreshes registration state.
2. Does registration acceptance guarantee that every later call succeeds? **Answer:** No; session routing and service conditions can differ.
3. Should Call-ID or SIP identities be treated as harmless public data? **Answer:** No; signaling metadata can be sensitive and linkable.

## 18. Summary

IMS registration establishes service reachability context, while SIP call dialogs establish separate session attempts and outcomes. IMS roles and procedures vary with deployment and release. Safe call-flow analysis uses synthetic/offline traces, distinguishes observed protocol state from human activity, and protects identity metadata.