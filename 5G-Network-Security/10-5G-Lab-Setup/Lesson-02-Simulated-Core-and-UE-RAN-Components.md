# Lesson 02: Simulated Core and UE/RAN Components

## 1. Learning Objectives

Learners will identify the main roles of simulated UE, radio access, and 5G Core components; trace conceptual control-plane and user-plane relationships; explain what a software simulation does not represent; and create a safe, vendor-neutral topology using fictional nodes and no live connectivity.

## 2. Introduction

A simulated 5G system can make architecture and message flows easier to study without operating a carrier network. A useful model separates user equipment (UE), radio access network (RAN), and 5G Core (5GC) responsibilities. Actual simulators differ in supported procedures, interfaces, security behavior, and fidelity; a successful simulated registration is not proof of interoperability or deployment security. This lesson focuses on component roles and boundaries, not on installation or connecting software to a real network. Use only conceptual diagrams and fabricated data here.

## 3. Technical Explanation

The UE represents a device that requests network service. In a software-only setup, UE behavior may be emulated rather than produced by a physical handset or modem. The gNB represents the 5G NR access node and NG-RAN functions. A simulator may simplify or omit the real radio interface, RF effects, scheduling, mobility, hardware constraints, and security properties. Do not equate an emulated UE or RAN with a radiating device.

In the 5GC, the Access and Mobility Management Function (AMF) handles access and mobility control and terminates relevant NAS signaling through the access network. The Authentication Server Function (AUSF) participates in authentication; the Unified Data Management (UDM) and related subscription data functions provide subscriber-related services to authorized core functions. The Session Management Function (SMF) manages PDU sessions and configures the User Plane Function (UPF), which forwards user-plane packets toward a data network. The Policy Control Function (PCF) provides policy decisions, while the Network Repository Function (NRF) supports network-function discovery and registration in service-based deployments. These roles and interactions depend on release, configuration, and procedure.

Conceptually, N2 connects NG-RAN and AMF for control-plane signaling, while N3 carries user traffic between NG-RAN and UPF, commonly using GTP-U. Core service-based interfaces use specified service interactions, often over HTTP/2-based transport with security requirements described by 3GPP. A teaching model may abstract interface details or combine functions. The model should label what is simulated, omitted, or external. Keep management access distinct from simulated telecom interfaces, and do not route lab traffic to a carrier or the public Internet.

## 4. Internal Working

The lab owner defines the intended learning objective and approves a topology and scope before selecting any simulator. Learners identify each logical node, its role, interfaces, data types, and trust boundaries from current standards and software documentation. They distinguish control signaling from user traffic and mark where synthetic subscriber profiles or keys would be represented without entering real values. The topology is reviewed for external routes, management-plane exposure, data persistence, and simulator limitations. For this lesson, learners produce a paper diagram and trace a conceptual registration and session path; no software is launched and no packets are sent.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE-SIM-DEMO<br/>Fictional UE behavior] <-->|NR modeled only| RAN[gNB-SIM-DEMO<br/>Simulated NG-RAN]
  RAN <-->|N2 modeled control| AMF[AMF-SIM-DEMO]
  RAN -->|N3 modeled user plane| UPF[UPF-SIM-DEMO]
  AMF <--> AUSF[AUSF-SIM-DEMO]
  AMF <--> UDM[UDM-SIM-DEMO]
  AMF <--> NRF[NRF-SIM-DEMO]
  AMF <--> SMF[SMF-SIM-DEMO]
  SMF -->|Session configuration| UPF
  SMF <--> PCF[PCF-SIM-DEMO]
  UPF --> DN[DATA-NET-DEMO<br/>Synthetic services only]
  MGMT[Separate lab management boundary] -. authorized administration only .-> AMF
  EXT[Carrier / public network] -. no route .-> RAN
```

## 6. Protocols Involved

The conceptual path may refer to 5GS registration and session-management procedures, NAS, NGAP over N2, GTP-U over N3, and service-based interactions among core functions. HTTP/2-based service communication and associated security are relevant to 5GC service-based architecture. Interfaces and supported procedures vary among simulators; consult 3GPP TS 23.501, TS 23.502, TS 29-series specifications, and the simulator's current documentation. This lesson does not require generating or capturing protocol traffic.

## 7. Hardware Involved

Only a paper worksheet or offline computer is needed. A software simulator may later run on a host under an explicitly approved and isolated lab design, but this lesson does not require installing or launching one. A physical gNB, UE, SIM, SDR, RF enclosure, or antenna is neither required nor authorized by this lesson. Any radiating or carrier-connected activity requires separate authorization and applicable regulatory controls.

## 8. Software and Tools

Use a text editor or diagramming tool to create the conceptual topology. Vendor-neutral role descriptions and current 3GPP specifications are sufficient. Some courses may later choose an open-source UE/RAN emulator and 5GC implementation; selection must follow software supply-chain review, version compatibility checks, isolation requirements, and the system's own documentation. Do not install unreviewed images, use real credentials or subscriber profiles, expose management interfaces, or connect simulator interfaces to public or production networks. No command execution is part of this exercise.

## 9. Real-World Applications

Simulated components support architecture education, procedure walkthroughs, interoperability research, defensive configuration exercises, and reproducible demonstrations. They allow learners to reason about trust boundaries and function responsibilities without consuming operator resources. Simulation can help form test hypotheses, but results must be validated against standards, implementation documentation, and appropriately authorized environments before being applied operationally.

## 10. Security Risks

Risks include confusing emulation with real radio behavior, assuming a simulated result proves standards compliance, using default or shared credentials, exposing SBI or management services, routing GTP or test traffic outside the lab, and storing secrets or personal data in images, logs, or snapshots. A simulator may intentionally omit security controls or implement only a subset of procedures. Untrusted images and dependencies can compromise the host. A diagram that omits management interfaces or external routes can conceal important boundaries.

## 11. Detection and Defense

Document simulator and component versions, scope, topology, supported procedures, and known limitations. Use synthetic identities and secrets, least-privilege accounts, trusted and reviewed software sources, patched hosts, and controlled storage. Separate management from test interfaces; default-deny egress and verify isolation under the approved lab procedure. Do not bridge to carrier, corporate, or public networks. Review configuration and documentation rather than inferring security from a successful procedure. Keep logs and snapshots free of real subscriber data, and stop if any unexpected connectivity or data appears.

## 12. Practical Lab

**Objective:** Draw and annotate a fictional 5GC plus UE/RAN model, identifying function roles, conceptual interfaces, and safety boundaries.

- **Required hardware:** Paper worksheet or an offline computer; no telecom equipment.
- **Required software:** Text editor or diagramming tool; no simulator or packet tool.
- **Architecture:** Use the conceptual topology in Section 5.
- **Setup requirements:** Use invented labels `UE-SIM-DEMO`, `RAN-SIM-DEMO`, `AMF-SIM-DEMO`, `SMF-SIM-DEMO`, `UPF-SIM-DEMO`, and `DATA-NET-DEMO`. Keep the exercise offline and use no real identifiers, keys, or network addresses.
- **Safe instructions:** Draw control-plane and user-plane paths separately. Add AUSF, UDM, NRF, and PCF where appropriate, label N2/N3 and service-based interactions as conceptual, and mark the external carrier/public network as disconnected. For a hypothetical registration/session sequence, state which functions participate and what each does. Add a box for management access and list simulator limitations or unknowns. Do not install, start, configure, scan, transmit, or connect to any simulator, host, UE, or network.
- **Expected output:** An annotated component diagram, a short function-role table, and three explicit simulation limitations or assumptions.
- **Analysis questions:** Which functions primarily support access/mobility and which support sessions and packet forwarding? How do N2 and N3 differ? What aspects of a physical radio network are not represented by a software model? Why should management traffic be shown separately?
- **Troubleshooting:** If a simulator or standards document uses a different function grouping or omits a node, note the implementation/release difference instead of assuming every deployment has the same topology. Keep unresolved details marked unknown.
- **Security lessons learned:** Component roles, trust boundaries, and simulator limitations must be explicit; simulated connectivity does not authorize or imply connection to a real network.

## 13. Example Scenarios

A fictional class diagrams a UE registration and data-session path. The learners show NAS-related control through the simulated RAN toward AMF, authentication and subscription-service relationships, and SMF configuration of a UPF user-plane path to a synthetic data-network node. They label the radio link as modeled, note that the simulator does not reproduce real RF conditions, and draw no route to a carrier or public network. The diagram is used to discuss defensive boundaries, not to claim implementation conformance.

## 14. Important Terminology

UE, gNB, NG-RAN, 5GC, AMF, AUSF, UDM, NRF, SMF, UPF, PCF, control plane, user plane, N2, N3, NAS, NGAP, GTP-U, service-based interface, emulation, and simulator limitation.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*: https://www.3gpp.org/dynareport/29500.htm
- 3GPP TS 29.501, *5G System; Principles and Guidelines for Services Definition; Stage 3*: https://www.3gpp.org/dynareport/29501.htm
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*: https://www.3gpp.org/dynareport/38300.htm
- Current simulator project documentation and release notes, if a later authorized course activity selects a specific implementation.

## 16. Interview Questions

1. What are the main responsibilities of AMF, SMF, and UPF?
2. How do the N2 control path and N3 user path differ conceptually?
3. Why is a software UE/RAN simulation not equivalent to a physical radio network?
4. What information should accompany a claim about a simulator's supported behavior?

## 17. Knowledge Check

1. Which function configures user-plane forwarding for a PDU session? **Answer:** SMF, which manages/configures the UPF.
2. Which function forwards user-plane packets toward a data network? **Answer:** UPF.
3. Does a simulated registration prove that a deployed network is secure or standards-compliant? **Answer:** No; simulator coverage, configuration, and implementation limits apply.
4. Does this exercise require a real UE, SIM, radio transmission, or public-network connection? **Answer:** No; it is a conceptual offline diagramming exercise.

## 18. Summary

UE/RAN and 5GC simulations help learners visualize component responsibilities and control/user-plane paths. AMF, authentication and subscription functions, SMF, UPF, and policy/discovery functions have distinct roles, while simulator implementations may simplify or omit real-world behavior. Safe study makes boundaries and limitations visible, uses fabricated data, and remains offline unless a separate, explicitly authorized lab plan applies. This lesson requires no software execution or live connectivity.