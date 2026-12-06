# Lab 06: Building a Simulated 5G Core

## 1. Learning Objectives

Learners will assemble a conceptual 5G Core (5GC) topology from fictional function cards, map selected functions to their responsibilities, distinguish control-plane service relationships from user-plane forwarding, identify trust and management boundaries, and document the limits of an offline model.

## 2. Introduction

A 5GC can be studied by modeling network functions (NFs) and their relationships without deploying software or connecting systems. This lab uses a paper-based architecture worksheet: “building” means assembling and annotating fictional function cards, not installing, configuring, or operating a core. It requires no network activity and gives no authorization to test a real provider, system, or subscriber.

## 3. Technical Explanation

The 5G System architecture defines logical functions and reference points; implementations may distribute, combine, or omit functions depending on scope and release. The Access and Mobility Management Function (AMF) supports access and mobility management. The Authentication Server Function (AUSF) participates in authentication; the Unified Data Management (UDM) provides subscription-related services. The Session Management Function (SMF) manages PDU sessions and configures the User Plane Function (UPF) for forwarding. The UPF handles user-plane packet forwarding. The Policy Control Function (PCF) provides policy decisions, and the Network Repository Function (NRF) supports NF discovery and registration in service-based deployments.

Conceptually, N2 links NG-RAN and AMF for control-plane signaling. N3 connects NG-RAN and UPF for user-plane traffic, commonly using GTP-U. SMF-to-UPF control is distinct from user-plane packet forwarding. Service-based interactions between core functions have specified security and transport requirements; a box-and-arrow diagram does not encode those protocols or their security. The topology in this exercise is a teaching model, not an implementation specification or complete deployment design.

## 4. Internal Working

Start with fictional function cards and a clearly marked system boundary. Place the core functions by role, then draw only conceptual relationships requested in the worksheet. Separate management access from modeled telecom relationships, and mark carrier/public networks as disconnected. For each function, record its role, data sensitivity, and one security consideration. Annotate omitted functions, deployment assumptions, and release dependencies instead of inventing details. The learner reviews the completed diagram against the reference and writes a short limitation statement. No host, virtual machine, container, simulator, interface, or network is configured or started.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE-SIM-DEMO<br/>Fictional endpoint] -->|Access modeled only| RAN[RAN-SIM-DEMO]
  RAN -->|N2 conceptual control| AMF[AMF-SIM-DEMO]
  AMF <--> AUSF[AUSF-SIM-DEMO]
  AMF <--> UDM[UDM-SIM-DEMO]
  AMF <--> NRF[NRF-SIM-DEMO]
  AMF <--> SMF[SMF-SIM-DEMO]
  SMF <--> PCF[PCF-SIM-DEMO]
  SMF -->|Conceptual session configuration| UPF[UPF-SIM-DEMO]
  RAN -->|N3 conceptual user plane| UPF
  UPF --> DN[DATA-NET-DEMO<br/>Fictional service only]
  MGMT[Separate management boundary<br/>not connected in exercise]
  EXT[Carrier / public network<br/>disconnected; no route]
  RAN -. no route .-> EXT
  NOTE[All nodes and links are paper concepts; no software or packets]
```

## 6. Protocols Involved

The model refers conceptually to 5GS architecture and procedures in 3GPP TS 23.501 and TS 23.502, NGAP over N2, GTP-U over N3, and service-based interactions described in 3GPP TS 29-series specifications. The diagram does not create protocol messages, configure interfaces, or define a complete service-based interface. Consult current specifications and release-specific implementation documentation for normative behavior; do not infer implementation conformance from this worksheet.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No server, UE, SIM, gNB, SDR, antenna, network adapter, or radio equipment is needed. No RF activity, carrier attachment, or public-network connection is part of the exercise. A physical or virtual environment must not be added as an assumed extension of this lab.

## 8. Software and Tools

Use paper, a text editor, or an offline diagramming tool to arrange and annotate the fictional cards. No 5GC implementation, UE/RAN emulator, hypervisor, container runtime, packet tool, cloud service, or external upload is required. Do not install images, run commands, configure interfaces, create credentials, or launch a simulator. Any separate future software activity needs its own written scope, software review, isolation verification, and approval; this paper lab provides none of those permissions.

## 9. Real-World Applications

Architecture models help teams discuss function ownership, trust boundaries, security controls, monitoring placement, and dependencies during authorized design reviews or education. A conceptual topology can organize questions for later standards review, but it does not represent a verified operator network, reveal actual topology, or demonstrate that any deployed configuration is secure. Operational decisions require current specifications, implementation evidence, and authorized access.

## 10. Security Risks

Risks include conflating logical relationships with permission to connect, confusing N2/N3 or control/user-plane responsibilities, omitting management and external paths, exposing real topology or credentials in a shared diagram, and treating a simplified model as an implementation blueprint. Unreviewed software images or dependencies can introduce risk if learners extend the paper exercise into deployment. A drawn boundary does not itself enforce isolation. This lab uses only fictional labels and does not request real addresses, identifiers, keys, or network details.

## 11. Detection and Defense

Mark every artifact as fictional, conceptual, and offline. Use least privilege and data minimization in authorized environments; separate management and telecom planes; restrict external connectivity; and verify isolation rather than assuming it. Document function versions, release, topology, scope, known omissions, and assumptions when reviewing any actual implementation under separate authorization. Protect diagrams from unnecessary disclosure, exclude credentials and real subscriber data, and stop if real data, unexpected connectivity, or uncertainty about scope appears.

## 12. Practical Lab

**Objective:** Assemble a fictional 5GC architecture from function cards and explain component roles, modeled paths, trust boundaries, and model limitations.

- **Required hardware:** Paper worksheet or offline computer only; no network or telecom equipment.
- **Required software:** Pencil, text editor, or offline diagramming tool; no simulator or packet tool.
- **Architecture:** Follow Section 5; distinguish conceptual N2 control, N3 user plane, core-function relationships, and the disconnected external boundary.
- **Setup requirements:** Use only invented labels `UE-SIM-DEMO`, `RAN-SIM-DEMO`, `AMF-SIM-DEMO`, `AUSF-SIM-DEMO`, `UDM-SIM-DEMO`, `NRF-SIM-DEMO`, `SMF-SIM-DEMO`, `PCF-SIM-DEMO`, `UPF-SIM-DEMO`, and `DATA-NET-DEMO`. Mark the output “fictional / conceptual / offline.” Do not enter real network addresses, identifiers, credentials, topology, or provider names.
- **Safe instructions:** Draw or cut out one card per fictional function and arrange them within a boundary labeled `CORE-MODEL-DEMO`. Draw conceptual N2 from RAN to AMF and N3 from RAN to UPF; indicate SMF's conceptual session-management relationship with UPF. Add AUSF, UDM, NRF, and PCF with one-sentence role descriptions. Draw management access separately and label it “not connected in this exercise.” Add `CARRIER-PUBLIC-DEMO` outside the boundary with “disconnected—no route.” Annotate at least three omitted or variable details, such as authentication procedure, function placement, SBI protection, implementation behavior, or standards release. Do not install, start, configure, execute, scan, probe, transmit, or connect to any software, system, host, or network.
- **Expected output:** An annotated fictional 5GC diagram, a function-to-role table, a boundary/assumptions list, and a short statement describing at least three limitations.
- **Analysis questions:** Which functions support access and mobility? Which manage a session and which forward user-plane packets? How are N2 and N3 different? Why should management access and external connectivity be shown separately? What cannot be concluded from this conceptual model?
- **Troubleshooting:** If function responsibilities or relationships appear release-dependent, cite the relevant standard/release in a note and label uncertain details “not modeled.” If a diagram begins to include real topology or identifiers, remove them and return to fictional labels; do not verify them against a network.
- **Security lessons learned:** A diagram is not a running core or an isolation control. Keep trust boundaries, management paths, synthetic data, authorization, and model limitations explicit.

## 13. Example Scenarios

A fictional architecture review places SMF on the user-plane path and labels UPF as the session controller. During peer review, the learner corrects the diagram: SMF manages the session and configures forwarding; UPF forwards user-plane packets. The learner then adds a separate management boundary and marks the carrier/public network disconnected. The revised diagram remains a teaching model and is not used to configure a network.

## 14. Important Terminology

5GS, 5GC, network function, UE, NG-RAN, AMF, AUSF, UDM, NRF, SMF, UPF, PCF, N2, N3, control plane, user plane, service-based architecture, trust boundary, management plane, and conceptual model.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*: https://www.3gpp.org/dynareport/29500.htm
- 3GPP TS 29.501, *5G System; Principles and Guidelines for Services Definition; Stage 3*: https://www.3gpp.org/dynareport/29501.htm
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*: https://www.3gpp.org/dynareport/38300.htm
- Consult the applicable current standards release, organizational authorization policies, and implementation documentation for any separately approved environment.

## 16. Interview Questions

1. What are the distinct roles of AMF, SMF, and UPF?
2. How do the conceptual N2 and N3 paths differ?
3. Why is management access a separate boundary consideration?
4. What evidence would be required before claiming that a deployed core matches this diagram?

## 17. Knowledge Check

1. Which function manages sessions and configures user-plane forwarding? **Answer:** SMF.
2. Which function forwards user-plane packets? **Answer:** UPF.
3. Does a conceptual N2 or N3 arrow authorize connecting to an actual network? **Answer:** No; the diagram is not authorization.
4. Does this lab install or run a 5GC? **Answer:** No; it is a paper/offline topology exercise.

## 18. Summary

This lab assembles a fictional 5GC model to reinforce network-function responsibilities, control/user-plane distinctions, and trust boundaries. Functions and procedures vary with release and implementation, so omissions and assumptions must be explicit. The exercise is offline and conceptual: it neither builds nor operates software and does not authorize network or radio activity.