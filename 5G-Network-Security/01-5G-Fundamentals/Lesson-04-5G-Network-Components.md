# Lesson 04: 5G Network Components

## 1. Learning Objectives

Learners will identify the principal components of a 5G System (5GS), distinguish radio access, core control, user-plane, and service functions, understand major interfaces, and map defensive responsibilities to component boundaries.

## 2. Introduction

A 5G network is a system of cooperating functions rather than a single “tower” or server. The 3GPP architecture separates the User Equipment (UE), Next Generation Radio Access Network (NG-RAN), 5G Core (5GC), and external Data Networks (DNs). Operators may distribute these functions across sites, data centers, cloud infrastructure, and partner networks.

## 3. Technical Explanation

**UE and USIM:** The UE is the endpoint; its Universal Subscriber Identity Module (USIM) application supports subscription authentication operations. Device identity and subscription identity are distinct concepts.

**NG-RAN and gNB:** The NG-RAN provides radio access and communicates with 5GC functions. A gNB may be implemented as an integrated node or split into logical units such as Central Unit (CU) and Distributed Unit (DU), depending on architecture. The Radio Unit (RU) handles radio-frequency transmission and reception.

**5GC control plane:** The AMF manages access and mobility signaling. The SMF manages Protocol Data Unit (PDU) sessions and controls UPF behavior. The Authentication Server Function (AUSF) participates in authentication; the Unified Data Management (UDM) and Unified Data Repository (UDR) support subscription-related data management. The Policy Control Function (PCF) provides policy decisions. The Network Exposure Function (NEF) provides controlled exposure of selected network capabilities. Additional functions exist; roles and interactions are defined normatively in 3GPP specifications.

**5GC user plane:** The UPF forwards user packets between the NG-RAN and a DN and may provide additional user-plane functions. The DN may be the public internet, an enterprise network, or a service platform. Control and user traffic can follow different paths.

## 4. Internal Working

During registration, signaling traverses the RAN to the AMF; authentication and subscription functions participate as specified. For a data session, the SMF selects/configures user-plane resources and provides forwarding rules to the UPF. User traffic then traverses the UE, gNB, and UPF toward the selected DN. This is a conceptual view: specific procedures, function selection, interfaces, and optional elements depend on release and deployment.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE + USIM] <-->|NR radio| RAN[NG-RAN: gNB / CU-DU / RU]
  RAN -->|N2 control| AMF[AMF]
  RAN -->|N3 user plane| UPF[UPF]
  AMF <--> SMF[SMF]
  AMF <--> AUSF[AUSF]
  AUSF <--> UDM[UDM]
  UDM <--> UDR[UDR]
  SMF <--> PCF[PCF]
  SMF -->|N4 control| UPF
  UPF --> DN[Data Network]
  NEF[NEF: controlled exposure] -. authorized services .-> AF[Application Function]
  PCF <--> AF
```

## 6. Protocols Involved

NR protocols operate over the radio. NAS signaling supports UE-to-core procedures; N2 connects NG-RAN and AMF, N3 connects NG-RAN and UPF, and N4 carries SMF-to-UPF control using the Packet Forwarding Control Protocol (PFCP). 5GC functions interact using service-based interfaces (SBI), commonly specified with HTTP/2-based service communication and applicable security mechanisms. GTP-U is commonly used on N3 for user-plane tunneling. Interface details and security requirements are specified in the relevant 3GPP documents.

## 7. Hardware Involved

The deployment may include UE devices, gNB radios and antennas, timing equipment, routers, switches, compute servers, storage, and hardware security features. Cloud-native deployments may distribute network functions across virtual machines or containers. Research hardware should remain disconnected from public radio networks unless explicitly authorized; simulations are preferred for foundational component mapping.

## 8. Software and Tools

Open5GS and free5GC implement selected 5GC functions for lab study; UERANSIM and srsRAN provide different simulation or radio access capabilities. Their feature sets vary by version and are not equivalent to a production operator deployment. Wireshark can inspect supported protocols in authorized offline captures, while Prometheus and Grafana can visualize lab telemetry. Use synthetic identities and host-only/private networking.

## 9. Real-World Applications

Function separation enables operators to place user-plane resources closer to an enterprise or edge service while maintaining centralized control functions, subject to design. Network functions also support roaming, policy enforcement, mobility, and service exposure. Real deployments include additional operational systems such as orchestration, charging, lawful-intercept controls, observability, and security operations.

## 10. Security Risks

Each interface and function creates a trust boundary. Risks include unauthorized management access, insufficient SBI authorization, exposed APIs, weak segmentation, improper subscription-data protection, insecure container or cloud configuration, incorrect UPF rules, and inadequate log integrity. Compromise of one function can have different consequences depending on its privileges and reachable interfaces.

## 11. Detection and Defense

Maintain a current function and interface inventory. Apply least privilege, secure configuration, mutual authentication and transport protection as specified, network segmentation, secrets management, timely patching, and role-based administrative access. Monitor registration and session outcomes, SBI failures, configuration changes, user-plane policy changes, and management-plane activity. Protect forensic records and correlate events across functions using synchronized clocks and controlled access.

## 12. Practical Lab

**Objective:** Map 5G components to their high-level responsibilities using a paper architecture exercise.

- **Required hardware:** Computer only.
- **Required software:** Markdown/Mermaid viewer; optional offline 3GPP specifications.
- **Architecture:** See the Mermaid diagram in Section 5.
- **Setup requirements:** No radio transmission or external network access; use synthetic UE and subscription labels.
- **Safe instructions:** Annotate each function with (a) control plane or user plane, (b) data it handles at a conceptual level, and (c) one defensive control. Trace registration signaling separately from application packet forwarding. Avoid inserting real subscriber data or live network captures.
- **Expected output:** A diagram with component responsibilities and trust boundaries marked.
- **Analysis questions:** Which function controls a PDU session? Which function forwards packets? Why should the UDM/UDR and NEF be protected differently? What does the diagram omit from an operational network?
- **Troubleshooting:** Treat the diagram as a simplified reference, not a complete topology. Resolve exact interfaces and function behavior against TS 23.501 and TS 23.502 for a chosen release.
- **Security lessons learned:** Function inventories and interface boundaries help scope monitoring, privilege, and incident-response ownership.

## 13. Example Scenarios

A synthetic UE registers through a lab gNB. The AMF handles access and mobility procedures, authentication-related functions and subscription data are consulted as defined, and a session is established through the SMF and UPF. Packets reach a private test DN. All identifiers and logs in this example are fabricated.

## 14. Important Terminology

5GS, UE, USIM, NG-RAN, gNB, CU, DU, RU, AMF, SMF, UPF, AUSF, UDM, UDR, PCF, NEF, AF, DN, SBI, PDU session, N2, N3, N4, and PFCP. See [GLOSSARY.md](../GLOSSARY.md) and 3GPP specifications for normative definitions.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall description; Stage-2*: https://www.3gpp.org/dynareport/38300.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 29.244, *Interface between the Control Plane and the User Plane nodes*: https://www.3gpp.org/dynareport/29244.htm

## 16. Interview Questions

1. Distinguish the roles of AMF, SMF, and UPF.
2. What is the purpose of N2, N3, and N4 at a high level?
3. Which functions support authentication and subscription-data management?
4. Why does function decomposition require explicit trust-boundary monitoring?

## 17. Knowledge Check

1. Which function forwards user traffic toward a DN? **Answer:** UPF.
2. Which function manages PDU sessions and controls UPF behavior? **Answer:** SMF.
3. Is every possible 5GC function shown in this diagram? **Answer:** No; it is a simplified view.

## 18. Summary

5G networks comprise UE, NG-RAN, control-plane functions, user-plane forwarding, and external services. Their responsibilities and interfaces are specified by 3GPP and vary in implementation and deployment. Security depends on identifying each function, its privileges, its interfaces, and the controls protecting them.