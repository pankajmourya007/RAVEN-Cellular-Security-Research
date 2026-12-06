# Lesson 03: PFCP, GTP-U, and User-Plane Transport

## 1. Learning Objectives

Learners will distinguish PFCP control signaling from GTP-U user traffic, identify the roles of N4 and N3, explain the basic purpose of tunnel identifiers and forwarding rules, and analyze synthetic protocol examples safely offline.

## 2. Introduction

The 5G user plane depends on coordinated control and packet forwarding. The Session Management Function (SMF) configures the User Plane Function (UPF) over N4 using the Packet Forwarding Control Protocol (PFCP). The gNB and UPF exchange user traffic over N3, commonly using GPRS Tunnelling Protocol User Plane (GTP-U). PFCP establishes or changes forwarding state; GTP-U transports encapsulated user packets. These protocols serve different purposes and should not be conflated.

## 3. Technical Explanation

PFCP defines control-plane messages between a control-plane node, commonly an SMF, and a user-plane node, commonly a UPF. PFCP session procedures convey state needed to apply packet detection, forwarding, reporting, and related rules as specified by the applicable release. PFCP is not the application-data tunnel.

GTP-U encapsulates user packets across a tunnel endpoint path. A GTP-U header includes a Tunnel Endpoint Identifier (TEID) that identifies a tunnel context at the receiving endpoint; it is not a subscriber identity and does not by itself identify a person. N3 commonly carries GTP-U between NG-RAN and UPF. Outer IP/UDP and tunnel metadata coexist with an inner packet, so packet analysis must separate encapsulation from payload and account for encryption at higher layers.

Actual forwarding can involve multiple UPFs, branching, or different access and data-network paths. Tunnel and rule behavior depends on session state, configuration, and topology. The standards specify message formats and procedures; this lesson avoids constructing or transmitting live control traffic.

## 4. Internal Working

At session setup, the SMF uses PFCP over N4 to establish or modify UPF state. The UPF applies authorized forwarding and reporting behavior. The gNB and UPF exchange user packets over N3 using tunnel context established through the session procedure. When session state changes or is released, corresponding control procedures update or remove state. Troubleshooting should correlate PFCP events with SMF session logs and observed user-plane behavior; an isolated packet rarely proves the entire subscriber session history.

## 5. Architecture Diagram

```mermaid
flowchart LR
  SMF[SMF] -->|N4: PFCP control messages| UPF[UPF]
  UE[UE] <-->|NR user traffic| GNB[gNB]
  GNB -->|N3: IP/UDP + GTP-U tunnel| UPF
  UPF --> DN[Data Network]
  subgraph Control[Control path]
    SMF
    UPF
  end
  subgraph User[User-data path]
    UE
    GNB
    UPF
    DN
  end
```

## 6. Protocols Involved

PFCP is specified in 3GPP TS 29.244 and is used on N4 for control between SMF and UPF. GTP-U is specified in TS 29.281 and is commonly used for user-plane tunneling on N3. IP and UDP provide transport in common deployments. The 5G architecture and procedures are specified in TS 23.501 and TS 23.502. Exact message support and fields are release-dependent.

## 7. Hardware Involved

UPFs may use general-purpose servers, virtual network interfaces, and high-performance NICs. gNBs connect over operator transport networks. Lab analysis needs only a computer and synthetic PCAP files; if a software core is used, it should be confined to host-only or private virtual networks. No radio equipment is needed for packet-format study.

## 8. Software and Tools

Wireshark and tcpdump support offline inspection of authorized PCAPs, with decoder support depending on version and encapsulation. Linux network namespaces and virtual interfaces can model private paths. Open5GS and free5GC implement selected functions with version-dependent PFCP/GTP-U behavior. Use generated synthetic captures or approved training data. Do not capture live operator traffic or replay control messages against external hosts.

## 9. Real-World Applications

PFCP lets session control configure user-plane forwarding without handling each application packet. GTP-U tunnels carry traffic between access and core user-plane endpoints. These mechanisms support mobility, service routing, UPF selection, and distributed user-plane placement. Operators use counters and session records to diagnose packet loss, tunnel setup failures, and forwarding problems.

## 10. Security Risks

Risk categories include unauthorized PFCP peers, weak control-plane segmentation, malformed-message handling defects, tunnel or TEID state misuse, spoofed or unexpected GTP-U traffic, resource exhaustion, and overly permissive forwarding rules. Misconfiguration may cause cross-tenant leakage, misrouting, or denial of service. Captures can expose IP addresses and metadata and must be treated as sensitive, even when payloads are encrypted.

## 11. Detection and Defense

Restrict N4 and N3 reachability to intended peers and paths; authenticate and protect infrastructure according to standards and deployment profiles; validate PFCP associations and session changes; and apply strict UPF rule validation. Monitor unexpected PFCP requests, session churn, unknown or inconsistent tunnel context, abnormal packet rates, malformed packets, and destination deviations. Correlate alarms with SMF records and approved configuration changes. Secure and minimize packet capture retention.

## 12. Practical Lab

**Objective:** Identify differences between PFCP control events and GTP-U user-plane packets in a synthetic offline dataset.

- **Required hardware:** Computer only.
- **Required software:** Wireshark or another offline PCAP viewer; optional text editor for a synthetic event list.
- **Architecture:** Use the diagram in Section 5.
- **Setup requirements:** Use a supplied or locally generated synthetic capture in an offline environment. Do not capture or replay traffic from public networks.
- **Safe instructions:** Inspect packet metadata only: protocol, direction, interface context if documented, and whether a packet is PFCP or GTP-U. In a separate synthetic timeline, associate a fictional PFCP session event with a fictional GTP-U flow. Do not attempt to identify subscribers, extract private content, inject packets, or transmit control messages.
- **Expected output:** A table separating control-plane PFCP records from user-plane GTP-U packets and listing what each can and cannot establish.
- **Analysis questions:** What does a TEID identify in context? Why is it not a permanent subscriber identity? What evidence is needed to correlate a tunnel to a session record? What may be hidden by encryption?
- **Troubleshooting:** If Wireshark does not decode a packet, check capture encapsulation and decoder version; do not infer protocol contents from port numbers alone.
- **Security lessons learned:** User-plane and control-plane evidence must be correlated with trustworthy context; packet metadata is sensitive and can be incomplete.

## 13. Example Scenarios

A fictional session record states that a lab SMF established a user-plane context. A synthetic PCAP contains GTP-U packets with an example TEID. An analyst uses the lab's documented mapping to correlate the events, while recording that the TEID alone does not identify a subscriber and that the inner application content is outside the exercise.

## 14. Important Terminology

PFCP, GTP-U, N4, N3, SMF, UPF, TEID, tunnel endpoint, PDU session, outer header, inner packet, forwarding rule, and PCAP. See the project glossary and 3GPP TS 29.244/29.281.

## 15. Research References

- 3GPP TS 29.244, *Interface between the Control Plane and the User Plane nodes*: https://www.3gpp.org/dynareport/29244.htm
- 3GPP TS 29.281, *GPRS Tunnelling Protocol User Plane (GTPv1-U)*: https://www.3gpp.org/dynareport/29281.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/

## 16. Interview Questions

1. What is PFCP used for, and which interface commonly carries it?
2. What is GTP-U used for on N3?
3. What does a TEID identify, and what should it not be treated as?
4. Which records are needed to correlate user-plane packets with session control context?

## 17. Knowledge Check

1. Does PFCP carry ordinary application payloads? **Answer:** No; it controls user-plane state.
2. Is a TEID equivalent to a subscriber's permanent identity? **Answer:** No; it identifies tunnel context at a receiving endpoint.
3. Is a UDP port number alone sufficient to prove a packet's protocol? **Answer:** No; validate packet structure and capture context.

## 18. Summary

PFCP controls user-plane behavior between SMF and UPF over N4; GTP-U commonly tunnels user packets between gNB and UPF over N3. The protocols must be analyzed separately and correlated using authorized session records. Safe study relies on synthetic, offline captures and careful handling of sensitive metadata.