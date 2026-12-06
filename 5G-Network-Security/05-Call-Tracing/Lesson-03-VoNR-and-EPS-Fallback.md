# Lesson 03: VoNR and EPS Fallback

## 1. Learning Objectives

Learners will describe VoNR at a high level, distinguish it from voice service using LTE/EPC, explain the purpose of EPS fallback in supported deployments, recognize major call-flow and mobility dependencies, and analyze synthetic event timelines safely.

## 2. Introduction

5G voice service is commonly provided through IMS. Where the deployment supports voice over New Radio (VoNR), IMS voice can use 5G access and 5G Core. Some deployments instead use EPS fallback: the UE moves to LTE/EPC for voice service when voice over 5GS is not available or selected, then uses IMS over the LTE/EPC path. Support and triggering depend on device capability, network configuration, coverage, subscription, and standards release. These are service-continuity mechanisms, not methods for locating users.

## 3. Technical Explanation

VoNR is IMS voice service over 5G access and 5GC, subject to the operator's architecture and service configuration. The UE must have suitable radio and IMS capabilities, and the network must support the necessary voice and QoS behavior. IMS continues to provide SIP session control; media transport and QoS are handled in accordance with deployment policy.

EPS fallback allows a UE on 5GS to move to E-UTRA/EPC for voice service, commonly when initiating or receiving an IMS voice session in a network that does not provide VoNR for that context. The fallback may involve mobility or redirection procedures and subsequent IMS signaling on LTE. It is distinct from a generic loss of radio coverage and from legacy circuit-switched fallback. Other architectures, including interworking with EPC, have their own procedures and should not be conflated.

For analysis, separate the service request, access change, IMS call signaling, and media establishment. Handover, redirection, registration state, and call setup can produce separate records with different timestamps. A call may continue through a mobility event, fail during transition, or be set up after fallback. A trace from one interface may not show the full sequence.

## 4. Internal Working

In a VoNR scenario, the UE remains on NR/5GC while IMS procedures establish the session and the network applies appropriate QoS. In an EPS fallback scenario, a voice-service trigger causes the network and UE to use a supported path to LTE/EPC; the UE then establishes or continues IMS service over the LTE access path. Network selection, radio resources, IMS registration, and policy all affect outcome. Operational traces should be correlated across access, core, and IMS domains using authorized records and documented clock limits.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] --> NR[NR / gNB]
  NR --> CORE5[5G Core]
  CORE5 --> IMS5[IMS voice service]
  UE -. EPS fallback when applicable .-> LTE[E-UTRA / eNB]
  LTE --> EPC[EPC]
  EPC --> IMS4[IMS voice service over LTE]
  IMS5 --> PEER[Remote IMS endpoint / interconnect]
  IMS4 --> PEER
  CORE5 --> LOG[Authorized synthetic event timeline]
  EPC --> LOG
  IMS5 --> LOG
  IMS4 --> LOG
```

## 6. Protocols Involved

Relevant specifications include 3GPP TS 23.501/23.502 for 5GS architecture and procedures; TS 23.228 for IMS architecture; TS 24.229 for IMS SIP/SDP procedures; TS 23.401 for EPC architecture and procedures; and TS 23.272 for circuit-switched fallback/interworking topics where applicable. Access mobility and voice-specific procedures depend on release and deployment profile. Use the normative specification version applicable to the scenario.

## 7. Hardware Involved

UEs, NR gNBs, LTE eNBs, 5GC and EPC functions, IMS application/call-control functions, and transport/QoS infrastructure may participate. The lesson requires no RF hardware or live network; diagrams and synthetic logs are sufficient. Any implementation lab should remain isolated and use mock endpoints.

## 8. Software and Tools

Use offline Wireshark/tshark with synthetic signaling, a spreadsheet timeline, and 3GPP reference documents. A simulator can be used only in an authorized private environment configured with fabricated subscribers and no public-network interconnection. Do not monitor live subscriber mobility or attempt to trigger fallback on commercial networks.

## 9. Real-World Applications

VoNR and EPS fallback help operators provide voice continuity across 5G and LTE deployment footprints. They are relevant to service engineering, coverage planning, interoperability, emergency-service design, and troubleshooting call setup delays or failures. Authorized analysis can identify whether a synthetic or approved session used NR/5GC or transitioned to LTE/EPC, but it does not establish a person's precise location or actions.

## 10. Security Risks

Risks include signaling downgrade or misconfiguration, mobility and QoS failures, exposure of IMS or mobility metadata, inconsistent security policy across 5GC/EPC interworking, and service denial during transition. Correlating access events with call records can expose sensitive movement patterns. A fallback event alone does not prove malicious activity; legitimate coverage, capability, and policy conditions may explain it.

## 11. Detection and Defense

Maintain secure and consistent policies across 5GC, EPC, and IMS; validate supported voice and mobility configurations; protect interworking interfaces; and monitor abnormal fallback rates, repeated call setup failures, registration churn, and unexpected security-context changes. Correlate with coverage and maintenance context to avoid false positives. Restrict access to mobility and voice records, minimize retention, and audit analyst access.

## 12. Practical Lab

**Objective:** Compare a synthetic VoNR session timeline with an EPS fallback timeline and identify evidence limitations.

- **Required hardware:** Computer only.
- **Required software:** Spreadsheet or text editor; optional offline viewer for synthetic event data.
- **Architecture:** Use the conceptual alternatives in Section 5.
- **Setup requirements:** Use fictional UE labels, invented event IDs, and synthetic timestamps. No SIM, radio, or public network is used.
- **Safe instructions:** Review two supplied mock event lists. Label access type, core path, IMS call event, and outcome. In the fallback example, note the transition event separately from call setup. Record gaps and clock uncertainty. Do not generate live mobility events, monitor subscribers, or infer precise location from access identifiers.
- **Expected output:** Two annotated timelines and a comparison table stating what supports VoNR versus EPS fallback and what remains unknown.
- **Analysis questions:** Which events distinguish the paths? Can a fallback event by itself prove a call was answered? What unrelated conditions could trigger fallback? Why must timestamps be normalized cautiously?
- **Troubleshooting:** If the synthetic records disagree, preserve the discrepancy and identify possible clock or interface differences instead of forcing a single timeline.
- **Security lessons learned:** Mobility and voice records are sensitive; deployment variation and incomplete evidence require cautious interpretation.

## 13. Example Scenarios

A fictional test UE begins on NR/5GC, then a synthetic service event indicates EPS fallback before the IMS call is established over LTE/EPC. The call record later shows a successful session outcome. The analyst reports a transition followed by a session outcome, while stating that the data does not establish user identity, precise location, or the reason for the network decision without configuration context.

## 14. Important Terminology

VoNR, EPS fallback, NR, E-UTRA, 5GC, EPC, IMS, QoS, mobility, redirection, handover, registration, and service continuity. Distinguish EPS fallback from circuit-switched fallback and other interworking procedures.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 23.228, *IP Multimedia Subsystem (IMS); Stage 2*: https://www.3gpp.org/dynareport/23228.htm
- 3GPP TS 24.229, *IP multimedia call control protocol based on SIP and SDP; Stage 3*: https://www.3gpp.org/dynareport/24229.htm
- 3GPP TS 23.401, *GPRS enhancements for E-UTRAN access*: https://www.3gpp.org/dynareport/23401.htm
- 3GPP TS 23.272, *Circuit Switched (CS) fallback in EPS*: https://www.3gpp.org/dynareport/23272.htm

## 16. Interview Questions

1. What distinguishes VoNR from EPS fallback at a high level?
2. Which factors can affect whether a UE uses VoNR or fallback?
3. Why is EPS fallback not equivalent to circuit-switched fallback?
4. What evidence is needed to correlate an access transition with a call outcome?

## 17. Knowledge Check

1. Does VoNR mean voice bypasses IMS? **Answer:** No; VoNR is IMS voice over NR/5GC in supported deployments.
2. Does an EPS fallback event prove that a call completed? **Answer:** No; call establishment and outcome are separate events.
3. Does a fallback event alone identify the user's exact location or intent? **Answer:** No.

## 18. Summary

VoNR uses IMS voice over NR/5GC where supported; EPS fallback moves a UE to LTE/EPC for voice service under configured conditions. Mobility and SIP call signaling are related but distinct evidence streams. Analyze only authorized or synthetic data, account for deployment differences, and avoid overclaiming from a single transition record.