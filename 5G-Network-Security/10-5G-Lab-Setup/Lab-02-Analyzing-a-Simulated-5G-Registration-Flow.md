# Lab 02: Analyzing a Simulated 5G Registration Flow

## 1. Learning Objectives

Learners will order a simplified, fictional 5GS registration event sequence, identify the conceptual roles of UE, NG-RAN, AMF, AUSF, and UDM, distinguish registration control signaling from user-plane session traffic, and document uncertainty without treating the worksheet as a real trace or a complete standards procedure.

## 2. Introduction

Registration establishes a UE's relationship with a 5G system for access and mobility services. The procedure involves control-plane signaling and may include identity handling, authentication, security activation, and a registration outcome. The exact messages, conditions, and function interactions depend on the 3GPP release, UE state, network configuration, and procedure variant. This lab analyzes a fictional sequence on paper. It does not create packets, run a simulator, connect a UE, or authorize testing of a real network.

## 3. Technical Explanation

At a high level, the UE sends a registration request through NG-RAN toward an AMF. The AMF coordinates relevant access and mobility procedures and may interact with authentication and subscription-related functions, including AUSF and UDM, according to the procedure. Authentication-related exchanges and security-mode procedures establish or activate protections as specified. The network then provides a registration outcome, which may be acceptance or rejection. This summary is intentionally simplified and does not specify complete message contents or every conditional step.

NAS carries UE-to-core control procedures through the access network; NGAP is used on the NG-RAN-to-AMF control interface. These are control-plane concepts. A registration worksheet does not by itself establish that a PDU session exists or that application data traverses N3. Session management and user-plane forwarding involve separate procedures and functions such as SMF and UPF. Analysts should not infer successful authentication or security solely from a label in a synthetic event list.

## 4. Internal Working

Learners receive a small list of invented event cards with neutral descriptions, no wire-format fields, and no real identifiers. They arrange the events into a plausible high-level order, connect each event to the conceptual participating roles, and label the plane and interface where appropriate. They identify what the simplified sequence omits, then compare their reasoning to the reference sequence and relevant 3GPP procedures. Any ambiguity is recorded as a release/configuration-dependent assumption. No packet decoder, simulator, host, or network is accessed.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE as UE-DEMO-A
  participant RAN as RAN-DEMO-A
  participant AMF as AMF-DEMO-A
  participant AUSF as AUSF-DEMO-A
  participant UDM as UDM-DEMO-A
  UE->>RAN: Fictional registration request (control plane)
  RAN->>AMF: Forward modeled request (N2 / NGAP concept)
  AMF->>UDM: Conceptual subscription/authentication interaction
  AMF->>AUSF: Conceptual authentication coordination
  AUSF-->>AMF: Fictional authentication result
  AMF-->>UE: Modeled security activation / registration outcome via RAN
  Note over UE,AMF: Worksheet only; exact steps vary; no packets or live system
```

## 6. Protocols Involved

The exercise references 5GS registration, NAS, NGAP over N2, and authentication/security procedures described by 3GPP TS 23.501, TS 23.502, and TS 33.501. The event cards are plain-language placeholders, not actual NAS or NGAP messages, packet fields, cryptographic exchanges, or a full call flow. Message ordering and optional interactions must be checked against the applicable specification release and procedure conditions. No protocol traffic is generated or captured.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No SIM, UE, gNB, SDR, antenna, RF enclosure, or network hardware is needed. Do not attach to public cellular infrastructure or radiate. Any future radio activity would require separate explicit authorization, suitable RF containment, and applicable regulatory review; it is outside this lab.

## 8. Software and Tools

Use printed event cards, a text editor, or an offline diagramming tool. No simulator, packet analyzer, protocol generator, scanner, network client, or external upload is required. Do not import real packet captures, subscriber records, credentials, or provider configurations. If a separate authorized course exercise later uses a simulator, follow its own scope, software review, and isolation requirements; this worksheet does not instruct or authorize that activity.

## 9. Real-World Applications

A high-level registration model helps security and operations teams understand control-plane dependencies, identify where authentication and security procedures fit, and plan review questions for authorized troubleshooting or design assurance. Analysts can use it to communicate what a record does and does not show. The model cannot establish the behavior of a particular UE, operator, implementation, or live incident without authorized, validated evidence.

## 10. Security Risks

Risks include mistaking fictional events for a captured trace, assuming every registration follows one fixed sequence, inferring authentication success from incomplete records, exposing real subscriber identities or authentication material, confusing registration with PDU session establishment, and using a diagram as justification for live probing. Real traces may contain sensitive identifiers and security-related information. Avoid copying such data into this exercise; stop if actual records or secrets are introduced.

## 11. Detection and Defense

Label all material “fictional / conceptual / offline,” use invented roles and event IDs, and omit message payloads, keys, SUPI/SUCI values, and provider-specific details. Keep registration control-plane events distinct from session/user-plane activity. State the assumed procedure variant and relevant release where known; mark unknown details explicitly. For authorized real-world analysis, require documented authority, minimized evidence, provenance, access controls, and privacy review. Do not try to resolve or validate a fictional identity against any external system.

## 12. Practical Lab

**Objective:** Reconstruct and annotate a simplified fictional 5GS registration sequence from plain-language event cards.

- **Required hardware:** Paper worksheet or offline computer; no telecom or network hardware.
- **Required software:** Text editor or diagramming tool; no simulator, packet capture, or protocol tool.
- **Architecture:** Follow the UE → RAN → AMF control path and conceptual AMF interactions with AUSF/UDM shown in Section 5.
- **Setup requirements:** Use only fictional labels `UE-DEMO-A`, `RAN-DEMO-A`, `AMF-DEMO-A`, `AUSF-DEMO-A`, `UDM-DEMO-A`, and event IDs `REG-EVENT-01` through `REG-EVENT-06`. Do not use subscriber identifiers, keys, real timestamps from an incident, IP addresses, or provider names.
- **Safe instructions:** Write these fictional event cards on paper and shuffle them: (A) “registration outcome recorded as accepted in the model”; (B) “UE begins a modeled registration request”; (C) “security activation step represented in the model”; (D) “RAN forwards the fictional control request toward AMF”; (E) “authentication/subscription functions participate conceptually”; (F) “modeled authentication result is available to the AMF.” Put them in a plausible high-level order, draw arrows among roles, label the sequence control-plane only, and note that actual ordering and substeps depend on the applicable procedure. Mark at least three omitted details. Explain why this does not demonstrate a PDU session or user-plane traffic. Do not run a simulator, inspect or create packets, connect a UE, transmit, scan, probe, or contact any network.
- **Expected output:** An annotated sequence diagram, ordered event list, role mapping, and three or more explicit limitations/assumptions.
- **Analysis questions:** Which function coordinates access and mobility? Why are AUSF/UDM interactions represented as conceptual rather than fixed arrows? What evidence would be required to claim that authentication succeeded in a real event? Why does registration not automatically mean user-plane service is established?
- **Troubleshooting:** If event cards appear to imply a universal order, qualify the sequence as a teaching abstraction and consult the applicable 3GPP release. If a real identifier or trace is introduced, stop, remove it from the exercise, and notify the responsible instructor or data owner under the applicable handling process.
- **Security lessons learned:** Registration is a control-plane procedure with conditional details; synthetic event labels are not evidence of live behavior, successful authentication, or an established data session.

## 13. Example Scenarios

A fictional learner orders the cards and concludes that an accepted registration means application packets must already be flowing. During review, the instructor distinguishes registration from subsequent PDU session establishment and user-plane configuration. The learner updates the diagram to end at the modeled registration outcome and adds a separate, explicitly out-of-scope session path. The worksheet remains a conceptual exercise with no packet or subscriber data.

## 14. Important Terminology

5GS registration, UE, NG-RAN, gNB, AMF, AUSF, UDM, NAS, NGAP, N2, control plane, authentication, security mode, registration outcome, PDU session, user plane, and procedure variant.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*: https://www.3gpp.org/dynareport/38300.htm
- Consult the applicable current specification release; procedure details can vary by UE state, deployment, and configuration.

## 16. Interview Questions

1. What is the AMF's role in a high-level registration model?
2. Why should authentication and subscription interactions not be reduced to one universal sequence?
3. How does registration differ from PDU session establishment?
4. What limitations must accompany a conclusion drawn from a simplified or incomplete event sequence?

## 17. Knowledge Check

1. Does this lab's fictional registration event list represent a real NAS/NGAP capture? **Answer:** No; it is a plain-language teaching abstraction.
2. Does registration necessarily mean a PDU session and user-plane data path are established? **Answer:** No; those involve separate procedures and functions.
3. Can the exact registration message sequence be assumed identical in every deployment? **Answer:** No; conditions, release, and configuration matter.
4. Does this lab require a simulator, live network, SIM, or radio transmission? **Answer:** No; it is an offline paper exercise.

## 18. Summary

This lab models registration as a high-level control-plane sequence involving UE, NG-RAN, AMF, and conceptual authentication/subscription interactions. Learners order fictional events, identify roles, and document omissions rather than claiming a universal call flow. Registration is distinct from session establishment and user-plane forwarding. The exercise is offline, uses no real identifiers or packets, and provides no authorization for live network or radio activity.