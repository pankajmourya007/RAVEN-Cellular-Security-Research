# Lesson 02: NAS and RRC Signaling

## 1. Learning Objectives

Learners will distinguish NAS from RRC by endpoint and function, describe their relationship during registration and radio connection procedures, understand where security protection applies conceptually, and perform a safe analysis of synthetic signaling timelines.

## 2. Introduction

Non-Access Stratum (NAS) and Radio Resource Control (RRC) are both control-plane protocols, but they serve different relationships. NAS provides UE-to-core signaling, including registration and mobility/session-related procedures. RRC manages the radio connection between UE and NG-RAN, including radio configuration and connection state. Confusing the two leads to incorrect protocol analysis and incident attribution.

## 3. Technical Explanation

NAS messages are exchanged between the UE and core-network control functions, especially the AMF for 5GS mobility management. The NG-RAN transports NAS signaling between the UE and core. RRC messages are exchanged between UE and gNB to establish, maintain, reconfigure, or release radio connections and to transfer NAS signaling where required.

NAS includes 5GS Mobility Management and Session Management message families. RRC procedures cover cell access and radio connection state, bearer and measurement configuration, mobility support, and related radio control. These are distinct from authentication algorithms themselves: authentication and security procedures use standardized NAS and lower-layer mechanisms, with keys and security contexts established according to 3GPP procedures. Whether a particular message is ciphered or integrity protected depends on security activation state and applicable procedure; never infer protection merely from a protocol name.

## 4. Internal Working

At a simplified level, a UE first establishes radio access and RRC signaling with a gNB. The UE can then send a NAS registration request carried through the RAN toward the AMF. The AMF handles core access and mobility procedures and coordinates with relevant functions. A later PDU Session Establishment request is also NAS signaling, but session handling involves the SMF. RRC state and configuration may change independently from NAS registration or session state. Detailed message ordering and conditions are specified in TS 23.502 and TS 38.331.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE as UE
  participant GNB as gNB / NG-RAN
  participant AMF as AMF
  participant SMF as SMF
  UE->>GNB: RRC connection establishment / configuration
  UE->>GNB: NAS Registration Request (carried by RRC)
  GNB->>AMF: NAS signaling transfer over N2
  AMF-->>GNB: NAS response / procedure signaling
  GNB-->>UE: NAS response carried through radio access
  Note over UE,GNB: RRC controls the radio connection; it is not NAS
  UE->>GNB: NAS PDU Session Establishment Request
  GNB->>AMF: NAS transfer
  AMF->>SMF: Session management interaction
```

## 6. Protocols Involved

5GS NAS is specified in 3GPP TS 24.501. NR RRC is specified in TS 38.331. NG-RAN overall behavior and interfaces are described in TS 38.300; core procedures are specified in TS 23.502. NAS travels via access-stratum transport, but the NAS endpoint is in the core. RRC is the UE-gNB radio control protocol. Security handling is specified in TS 33.501 and related protocol specifications.

## 7. Hardware Involved

UE and gNB hardware implement radio-side RRC and lower-layer handling. Core functions such as AMF and SMF process NAS-related procedures and session management. For educational work, a computer-based simulation or paper timeline is sufficient; no radio transmission or subscriber device capture is required.

## 8. Software and Tools

Wireshark can decode supported NAS and RRC traces when capture formats and context are available. UERANSIM, srsRAN, Open5GS, and free5GC can support selected isolated procedures, but implementation support differs. Use lab-only synthetic identifiers and offline captures. Do not collect live subscriber signaling, reuse production credentials, or connect a simulator to a public network.

## 9. Real-World Applications

RRC supports radio access, connection management, and mobility behavior; NAS supports core registration, mobility management, and session procedures. Troubleshooting can use both to separate radio connection failures from core registration or session failures. Authorized operator logs may correlate events across layers, subject to privacy, retention, access, and legal controls.

## 10. Security Risks

Risks include malformed signaling handling, state exhaustion, privacy exposure in diagnostic traces, misinterpretation of protection state, and inconsistencies between access and core policy. Attackers may seek to disrupt access or exploit implementation weaknesses, but this course does not provide operational attack procedures. A captured message may be incomplete, protected, or detached from its original context.

## 11. Detection and Defense

Use protocol-aware monitoring and correlate RRC connection outcomes with NAS registration/session outcomes. Look for abnormal rate changes, repeated failures, unexpected state transitions, and configuration changes, while ruling out coverage and maintenance causes. Apply vendor updates, protocol conformance testing, rate and resource safeguards, strict trace access control, and privacy-minimizing retention. Preserve timestamps and source context for authorized investigations.

## 12. Practical Lab

**Objective:** Classify synthetic events as RRC, NAS, or core-function interactions.

- **Required hardware:** Computer only.
- **Required software:** Spreadsheet or text editor; optional Wireshark with an offline synthetic training trace.
- **Architecture:** Use the sequence diagram in Section 5.
- **Setup requirements:** Synthetic UE labels only; offline material; no live radio, public network, or real subscriber data.
- **Safe instructions:** Create a timeline with (a) RRC connection event, (b) NAS registration request, (c) NAS transfer to AMF, (d) NAS session request, and (e) AMF-SMF interaction. Mark the endpoints of each protocol. If reviewing an offline trace, do not attempt to decrypt protected traffic or identify a real subscriber; record only fields available in the synthetic authorized dataset.
- **Expected output:** A protocol classification table with endpoint, purpose, transport, and likely owner function.
- **Analysis questions:** Why can successful RRC connection coexist with failed NAS registration? Which protocol is UE-gNB? Which is UE-core? What context is missing from an isolated message?
- **Troubleshooting:** Check the trace format and decoder support. If security context is unavailable, state that message content cannot be concluded rather than guessing.
- **Security lessons learned:** Distinguishing protocols and endpoints improves triage and avoids overclaiming what an individual capture proves.

## 13. Example Scenarios

In a synthetic scenario, the UE establishes an RRC connection successfully but the NAS registration procedure receives a failure response. This points investigation toward core registration, subscription, or policy context rather than assuming a radio-link failure. A separate later session-establishment failure may involve SMF or data-session policy.

## 14. Important Terminology

NAS, RRC, AS (Access Stratum), UE, gNB, AMF, SMF, registration, PDU session, RRC state, integrity protection, ciphering, and signaling transfer. See the project glossary and referenced specifications.

## 15. Research References

- 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS); Stage 3*: https://www.3gpp.org/dynareport/24501.htm
- 3GPP TS 38.331, *NR; Radio Resource Control (RRC); Protocol specification*: https://www.3gpp.org/dynareport/38331.htm
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall description; Stage-2*: https://www.3gpp.org/dynareport/38300.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm

## 16. Interview Questions

1. What are the respective endpoints of NAS and RRC?
2. How can NAS signaling traverse a gNB without the gNB being the NAS endpoint?
3. Why are RRC connection state and NAS registration state distinct?
4. What should an analyst report when a capture lacks security context?

## 17. Knowledge Check

1. Which protocol manages the UE-gNB radio connection? **Answer:** RRC.
2. Which protocol supports UE-to-core registration signaling? **Answer:** NAS.
3. Does a successful RRC connection prove successful 5GC registration? **Answer:** No.

## 18. Summary

RRC controls the UE-gNB radio connection; NAS provides UE-to-core control signaling transported through the access network. Their states and failures are related but distinct. Safe analysis relies on synthetic or authorized offline traces, accurate endpoint attribution, and careful statements about what security context and evidence are actually available.