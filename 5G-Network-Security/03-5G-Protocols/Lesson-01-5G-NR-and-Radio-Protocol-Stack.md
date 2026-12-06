# Lesson 01: 5G NR and Radio Protocol Stack

## 1. Learning Objectives

Learners will identify major 5G New Radio (NR) protocol layers, explain the division between user-plane and control-plane radio protocols, describe basic time/frequency resource concepts, and recognize appropriate safe methods for studying radio protocol behavior.

## 2. Introduction

5G NR is the 3GPP radio access technology used between User Equipment (UE) and the gNB. It transports both control signaling and user data, but these have different logical channels, protocol handling, and security considerations. Understanding the stack helps analysts reason about where a message originates, which layer processes it, and which network function is its eventual endpoint.

## 3. Technical Explanation

The radio protocol stack is commonly described as a user plane and a control plane. In the user plane, the Packet Data Convergence Protocol (PDCP), Radio Link Control (RLC), Medium Access Control (MAC), and Physical (PHY) layers process data for radio delivery. The control plane uses Radio Resource Control (RRC) and related lower layers to manage radio connection state, configuration, mobility, and bearer setup. NAS is a UE-to-core protocol carried through the access network; it is not an NR radio layer terminating at the gNB.

PHY maps coded transport blocks to radio resources. MAC schedules access to time/frequency resources and multiplexes logical channels. RLC supports segmentation, reassembly, and delivery modes. PDCP provides functions such as header compression and, when applicable, ciphering/integrity handling according to protocol and security configuration. RRC controls radio connection configuration. Exact responsibilities and options are specified in 3GPP TS 38-series documents and vary by procedure and release.

NR uses a flexible frame structure based on numerology and subcarrier spacing, with resources allocated across time and frequency. The gNB scheduler assigns radio resources dynamically. This flexibility supports different deployments, but capture interpretation depends on timing, configuration, and available decoder context.

## 4. Internal Working

For a downlink user packet, the packet traverses core user-plane functions to the gNB, then passes through radio protocol processing before transmission. The UE reverses the processing to recover data. For control procedures, RRC messages manage the radio connection and configuration. NAS messages are transported through RRC and the RAN toward a core endpoint such as the AMF; the RAN relays them as specified rather than becoming the NAS peer. Security activation and ciphering behavior depends on the procedure and security context; a packet trace must not be assumed readable or complete.

## 5. Architecture Diagram

```mermaid
flowchart TB
  subgraph CP[Control Plane]
    NAS[ NAS: UE-to-core control ]
    RRC[RRC]
    PDCPc[PDCP]
    RLCc[RLC]
    MACc[MAC]
    PHYc[PHY]
    NAS --> RRC --> PDCPc --> RLCc --> MACc --> PHYc
  end
  subgraph UP[User Plane]
    SDAP[SDAP: QoS flow mapping]
    PDCPu[PDCP]
    RLCu[RLC]
    MACu[MAC]
    PHYu[PHY]
    SDAP --> PDCPu --> RLCu --> MACu --> PHYu
  end
  PHYc <-->|NR radio interface| GNB[gNB protocol stack]
  PHYu <-->|NR radio interface| GNB
  GNB --> CORE[5GC: control functions and UPF]
```

## 6. Protocols Involved

NR radio protocols include PHY, MAC, RLC, PDCP, RRC, and Service Data Adaptation Protocol (SDAP) for user-plane QoS flow mapping in applicable contexts. NAS is specified separately and carried over the access network. 3GPP TS 38.300 provides the overall description; TS 38.321 covers MAC, TS 38.322 RLC, TS 38.323 PDCP, TS 38.331 RRC, and TS 38.304 UE idle/inactive mode procedures. Consult the current release and applicable specifications for details.

## 7. Hardware Involved

Commercial UE and gNB RF/baseband hardware implement the radio stack. Research and testing may use protocol simulators, authorized development equipment, shielded enclosures, or conducted RF setups. A receiver or SDR does not automatically provide lawful authority to decode or monitor real subscriber traffic. This lesson requires no RF transmission or live radio capture.

## 8. Software and Tools

Wireshark can dissect supported protocol captures when the capture contains the necessary format and decoder context. srsRAN and UERANSIM support selected simulation or lab scenarios, with capabilities varying by release. GNU Radio may support non-radiating baseband demonstrations. Use synthetic traces, simulator-generated events, or public training captures with known authorization; avoid live network capture.

## 9. Real-World Applications

The radio stack enables reliable data delivery, mobility, scheduling, QoS handling, and radio resource configuration. Performance engineering examines retransmissions, scheduling, coverage, and interference. Security analysis uses layer boundaries to determine whether an anomaly is a radio access issue, a core signaling issue, or a user-plane problem.

## 10. Security Risks

Risks include radio resource exhaustion, malformed or unexpected control signaling, implementation defects, misconfigured security activation, downgrade or fallback exposure in broader interworking, and sensitive metadata in diagnostic traces. A radio capture may omit protected content or context and should not be treated as complete subscriber evidence. Unauthorized radio transmission or interception can disrupt services and violate law.

## 11. Detection and Defense

Use standards-conformant implementations, keep UE/RAN software updated, enforce applicable radio security procedures, restrict diagnostic access, and protect trace files. Monitor radio resource utilization, repeated connection failures, unusual signaling rates, and anomalous retransmission patterns while accounting for benign coverage conditions. Preserve capture provenance and avoid collecting unnecessary identifiers.

## 12. Practical Lab

**Objective:** Map abstract NR protocol layers to their responsibilities using a synthetic packet journey.

- **Required hardware:** Computer only.
- **Required software:** Markdown/Mermaid viewer; optional Wireshark with an offline synthetic capture.
- **Architecture:** Use the control-plane and user-plane stacks in Section 5.
- **Setup requirements:** Offline exercise; no live radio reception or transmission; no real subscriber information.
- **Safe instructions:** Draw one synthetic application packet through SDAP/PDCP/RLC/MAC/PHY and a separate synthetic RRC configuration event through the control-plane stack. Mark NAS as UE-to-core signaling carried through the radio access. If using a sample capture, open it offline and annotate only visible, authorized fields; do not capture over-the-air traffic.
- **Expected output:** Layer-to-function table and annotated control/user-plane paths.
- **Analysis questions:** Which layer schedules radio resources? Where does NAS terminate conceptually? Why might a capture not expose message content?
- **Troubleshooting:** Confirm capture encapsulation and decoder support; some traces require specialized context not present in a generic PCAP. Do not infer absent messages.
- **Security lessons learned:** Layer-aware analysis avoids attributing radio access behavior to core functions and supports careful interpretation of incomplete evidence.

## 13. Example Scenarios

A synthetic user packet is mapped to a QoS flow, processed through radio protocol layers, and scheduled for transmission. Separately, an RRC configuration event changes radio parameters. These are conceptual lab events; they do not represent a trace of a real device.

## 14. Important Terminology

NR, UE, gNB, PHY, MAC, RLC, PDCP, SDAP, RRC, NAS, QoS flow, logical channel, transport block, numerology, ciphering, and integrity protection. See the project glossary and applicable TS 38-series specifications.

## 15. Research References

- 3GPP TS 38.300, *NR; NR and NG-RAN Overall description; Stage-2*: https://www.3gpp.org/dynareport/38300.htm
- 3GPP TS 38.321, *NR; Medium Access Control (MAC) protocol specification*: https://www.3gpp.org/dynareport/38321.htm
- 3GPP TS 38.322, *NR; Radio Link Control (RLC) protocol specification*: https://www.3gpp.org/dynareport/38322.htm
- 3GPP TS 38.323, *NR; Packet Data Convergence Protocol (PDCP) specification*: https://www.3gpp.org/dynareport/38323.htm
- 3GPP TS 38.331, *NR; Radio Resource Control (RRC); Protocol specification*: https://www.3gpp.org/dynareport/38331.htm
- 3GPP TS 38.304, *NR; User Equipment (UE) procedures in idle mode and in RRC Inactive state*: https://www.3gpp.org/dynareport/38304.htm

## 16. Interview Questions

1. What are the principal responsibilities of PHY, MAC, RLC, and PDCP?
2. How does RRC differ from NAS in endpoint and purpose?
3. What role does SDAP play in the NR user plane?
4. Why is radio-layer packet analysis often incomplete without decoder context?

## 17. Knowledge Check

1. Does NAS terminate at the gNB? **Answer:** No; NAS is UE-to-core signaling carried through the access network.
2. Which layer performs radio resource scheduling and multiplexing? **Answer:** MAC (with scheduling decisions made by the gNB MAC entity).
3. Is every over-the-air diagnostic capture appropriate to collect? **Answer:** No; authorization, privacy, and legal restrictions apply.

## 18. Summary

NR uses layered control- and user-plane protocols to deliver signaling and data over radio resources. RRC manages radio connection behavior, while NAS communicates between UE and core. Accurate analysis requires protocol context, release-specific standards, and authorized offline or simulated data.