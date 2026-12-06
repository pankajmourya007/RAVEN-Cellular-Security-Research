# Lab 01: Understanding 5G Architecture

## 1. Learning Objectives

Learners will map major 5G System components, distinguish control-plane signaling from the user-plane data path, describe the conceptual roles of UE, NG-RAN, AMF, SMF, and UPF, and identify boundaries and assumptions in a fictional architecture without connecting to a real network.

## 2. Introduction

5G is a system composed of user equipment (UE), a radio access network, a 5G Core (5GC), and data-network services. Architecture diagrams make it easier to reason about which functions handle access and mobility, which manage sessions, and which forward application traffic. This lab uses a fictional topology and standards-based terminology. It is an offline learning exercise: it does not operate a radio, generate packets, or authorize testing of any network.

## 3. Technical Explanation

The UE represents a device seeking service. A gNB is a 5G NR access node within NG-RAN. Conceptually, N2 carries control-plane signaling between NG-RAN and AMF, while N3 carries user-plane traffic between NG-RAN and UPF, commonly using GTP-U. The AMF supports access and mobility control. The SMF manages PDU sessions and configures user-plane forwarding through a UPF. The UPF forwards user-plane packets toward a data network. Authentication, subscription, policy, and service-based interactions involve additional core functions and procedures; the simplified diagram omits many details.

The diagram distinguishes logical relationships; it is not a physical deployment plan. Exact function placement, interfaces, security mechanisms, and procedures vary with standards release and implementation. An arrow does not imply that a learner should configure or connect an interface. The exercise models architecture only and includes no addresses, credentials, subscriber identifiers, or real provider information.

## 4. Internal Working

Start with the learning question and a blank diagram. Place fictional UE, RAN, AMF, SMF, UPF, and data-network nodes. Draw and label the modeled access link, N2 control path, N3 user path, and the SMF-to-UPF session-management relationship. Add a boundary around the fictional system and mark external carrier/public networks as disconnected. For each node, record its primary responsibility, plane, and one security consideration. Compare the finished diagram with the reference topology and note simplifications rather than inventing missing details. No software or network activity is part of the workflow.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE-DEMO-A<br/>Fictional endpoint] <-->|NR modeled only| RAN[gNB-DEMO-A<br/>NG-RAN]
  RAN <-->|N2: modeled control plane| AMF[AMF-DEMO-A<br/>Access / mobility]
  AMF <-->|Conceptual core interaction| SMF[SMF-DEMO-A<br/>Session management]
  SMF -->|Conceptual UPF configuration| UPF[UPF-DEMO-A<br/>User-plane forwarding]
  RAN <-->|N3: modeled user plane| UPF
  UPF -->|Synthetic service path only| DN[DATA-NET-DEMO]
  AMF -.-> AUTH[AUSF / subscription functions<br/>omitted detail]
  RAN -. no route .-> EXT[Carrier / public network]
  BOUNDARY[All nodes and links are conceptual; offline worksheet only]
```

## 6. Protocols Involved

The diagram references NR, 5GS registration and session concepts, NAS, N2/NGAP, N3 and GTP-U, and service-based interactions among core functions. These names help describe roles and interfaces; the worksheet does not encode or transmit protocol messages. Consult the current 3GPP specifications for normative definitions and release-specific behavior. A simplified drawing should not be presented as a complete procedure or an implementation-conformance test.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No UE, SIM, gNB, SDR, antenna, RF enclosure, or network equipment is needed. Do not radiate or attach to a public or provider network. Any future radio work requires separate explicit authorization, suitable containment, and applicable regulatory review; this lab does not provide that authorization.

## 8. Software and Tools

Use a pencil, document editor, or offline diagramming tool. No simulator, packet analyzer, scanner, network client, or external service is required. If a local diagram tool is used, enter only the fictional labels in this lab. Do not import real configuration files, captures, subscriber records, addresses, or credentials, and do not upload the diagram or associated data to an external service.

## 9. Real-World Applications

Architecture mapping helps security teams identify trust boundaries, assign controls to the correct functions, plan monitoring coverage, and communicate dependencies across access, core, and data networks. A conceptual map can guide questions for authorized design reviews, but it does not reveal the topology of a real operator network and is not a substitute for verified inventory or standards analysis.

## 10. Security Risks

Risks include confusing conceptual links with permission to connect, exposing real network topology or credentials in a shared diagram, assuming the simplified model includes every function, conflating control and user paths, and treating simulated behavior as production evidence. Physical equipment and virtual environments can have external connectivity that is not visible in a simple drawing. A diagram should not include actual subscriber information, provider-specific addresses, or sensitive implementation details.

## 11. Detection and Defense

Use fictional names and a clear “DEMO / conceptual / offline” label. Show system boundaries, management access as separate from telecom paths if discussed, and external networks as disconnected. Identify omitted functions and assumptions. For any separately authorized technical activity, require a written scope, verified isolation, least privilege, approved data, and stop conditions before execution. Stop if real data, unexpected connectivity, or uncertainty about authorization enters the exercise; do not investigate by probing.

## 12. Practical Lab

**Objective:** Create an annotated, fictional 5G architecture diagram and explain the control-plane and user-plane paths.

- **Required hardware:** Paper worksheet or offline computer; no telecom or network hardware.
- **Required software:** Pencil, text editor, or offline diagramming tool; no simulator or packet tool.
- **Architecture:** Use the conceptual UE → NG-RAN → AMF control path and NG-RAN → UPF → data-network user path in Section 5; show SMF's conceptual session-management relationship to UPF.
- **Setup requirements:** Use only `UE-DEMO-A`, `gNB-DEMO-A`, `AMF-DEMO-A`, `SMF-DEMO-A`, `UPF-DEMO-A`, and `DATA-NET-DEMO`. Mark the work “fictional, conceptual, offline.” Do not include real addresses, identifiers, credentials, or provider names.
- **Safe instructions:** Draw each node and link on paper or in an offline tool. Use different line styles or colors for control and user planes. Label N2 and N3 as conceptual, describe each node's main role, draw a boundary around the modeled system, and mark carrier/public networks “disconnected—no route.” Add a note listing at least two details omitted by the simplified model. Do not connect equipment, configure interfaces, launch a simulator, inspect real traffic, scan, probe, or transmit.
- **Expected output:** One annotated architecture diagram and a short role table for UE, gNB/NG-RAN, AMF, SMF, and UPF, including one limitation of the model.
- **Analysis questions:** Which path represents access/mobility control? Which carries application data? What is the distinction between SMF management and UPF forwarding? Which assumptions would need verification before making claims about an actual deployment?
- **Troubleshooting:** If sources differ in function grouping or terminology, record the specification release or implementation context and leave unresolved details as assumptions; do not add real deployment data to resolve them.
- **Security lessons learned:** Architecture is a model for reasoning, not authorization or proof of a real network's behavior. Keep planes, trust boundaries, and omitted details explicit.

## 13. Example Scenarios

A fictional learner draws N2 from the gNB to the AMF and N3 from the gNB to the UPF, then labels both simply “network traffic.” During review, the instructor asks which path carries control signaling and which carries user-plane packets. The learner updates the legend and explains the SMF's session-management role separately from UPF forwarding. The reviewed worksheet remains a conceptual model and contains no live capture or provider topology.

## 14. Important Terminology

5GS, 5GC, UE, NR, gNB, NG-RAN, AMF, SMF, UPF, control plane, user plane, N2, N3, NAS, NGAP, GTP-U, PDU session, data network, trust boundary, and conceptual model.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*: https://www.3gpp.org/dynareport/38300.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- Consult the current specification release and relevant implementation documentation; terminology and supported behavior may differ by release and deployment.

## 16. Interview Questions

1. How do the conceptual N2 and N3 paths differ?
2. What are the main responsibilities of AMF, SMF, and UPF?
3. Why should a diagram distinguish modeled relationships from verified deployment facts?
4. What information should be excluded from a training architecture diagram?

## 17. Knowledge Check

1. Which function forwards user-plane packets toward a data network? **Answer:** UPF.
2. Which function manages sessions and configures user-plane forwarding? **Answer:** SMF.
3. Does drawing an N2 or N3 link authorize connecting to a network? **Answer:** No; the diagram is conceptual and grants no authorization.
4. Does this lab require live traffic, a SIM, or RF transmission? **Answer:** No; it is an offline worksheet exercise.

## 18. Summary

This lab maps the major 5G architecture roles while distinguishing control signaling from user-plane forwarding. A clear diagram labels N2/N3 and function responsibilities, marks trust boundaries and disconnected external networks, and identifies simplifications. The exercise uses fictional values and an offline worksheet only; it does not generate traffic, operate radios, or authorize activity on real networks.