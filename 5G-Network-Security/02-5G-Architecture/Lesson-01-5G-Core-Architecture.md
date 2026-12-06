# Lesson 01: 5G Core Architecture

## 1. Learning Objectives

Learners will describe the 5G Core (5GC) architecture, explain the separation of control and user planes, identify major network functions and reference points, and recognize the security implications of a service-based, virtualized core.

## 2. Introduction

The 5GC is the core-network portion of the 5G System (5GS). It coordinates access, authentication, mobility, sessions, policy, and packet forwarding. Unlike a single monolithic switch, the 5GC is organized into network functions with defined responsibilities and interfaces. Operators may deploy functions in physical, virtual-machine, container, centralized, or distributed environments; deployment does not change the need to follow the applicable 3GPP procedures and security requirements.

## 3. Technical Explanation

The 5GC architecture is specified primarily in 3GPP TS 23.501, with procedures in TS 23.502. The Access and Mobility Management Function (AMF) handles access and mobility management and NAS signaling termination. The Session Management Function (SMF) manages Protocol Data Unit (PDU) sessions and controls User Plane Function (UPF) behavior. The UPF forwards user-plane packets. The Authentication Server Function (AUSF), Unified Data Management (UDM), and related subscription functions support authentication and subscription handling. Policy, charging, exposure, and other functions provide additional capabilities.

The architecture uses service-based interfaces (SBI) among specified control-plane network functions. Other interfaces are represented as reference points such as N2 (NG-RAN to AMF), N3 (NG-RAN to UPF), and N4 (SMF to UPF). The control plane makes decisions and configures behavior; the user plane carries application traffic. The separation allows independent scaling and distributed user-plane placement, but increases the importance of identity, authorization, transport security, and orchestration controls.

## 4. Internal Working

At a conceptual level, registration signaling travels between the UE and AMF through the NG-RAN. The AMF coordinates required authentication and subscription interactions with other functions. When the UE requests a data session, the SMF selects session parameters and configures one or more UPFs. User traffic then travels over the radio access and N3 to a UPF, and onward to a Data Network (DN). Exact message sequences, function selection, and optional steps are procedure- and deployment-dependent; consult the release-specific TS 23.502 procedure.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] <-->|NR and NAS| RAN[NG-RAN / gNB]
  RAN -->|N2 control| AMF[AMF]
  RAN -->|N3 user plane| UPF[UPF]
  AMF <--> AUSF[AUSF]
  AUSF <--> UDM[UDM / subscription data]
  AMF <--> SMF[SMF]
  SMF <--> PCF[PCF]
  SMF -->|N4 / PFCP control| UPF
  UPF --> DN[Data Network]
  NEF[NEF] -. controlled exposure .-> AF[Application Function]
  NRF[NRF: NF discovery] -. discovery .-> AMF
  NRF -. discovery .-> SMF
```

## 6. Protocols Involved

NAS carries UE-to-core control procedures through the access network. N2 connects NG-RAN and AMF; N3 carries user traffic, commonly using GTP-U; and N4 uses the Packet Forwarding Control Protocol (PFCP) between SMF and UPF. SBI communication uses service-based mechanisms specified by 3GPP. Security procedures and requirements are specified in TS 33.501. Not every interface or protocol is shown in the simplified diagram.

## 7. Hardware Involved

Production 5GC deployments run on operator-controlled compute and network infrastructure, including servers, switches, routers, storage, and hardware security or timing components as required by the design. Radio equipment belongs to the NG-RAN, not the 5GC itself, although it connects to the core over defined interfaces. Research can use ordinary computers and isolated virtual networks.

## 8. Software and Tools

Open5GS and free5GC provide software implementations for selected 5G core functions. UERANSIM can emulate UE and RAN behavior for certain study scenarios. Capabilities and supported procedures vary by release and implementation. Wireshark can inspect authorized captures; container and VM tooling can isolate lab components. Use synthetic identities, local-only addressing, and no public-network or radio attachment.

## 9. Real-World Applications

5GC supports mobile broadband, enterprise/private networks, edge services, and policy-controlled connectivity. The user plane may be distributed closer to a service while control functions remain centralized. Roaming and interworking can involve additional functions and trust boundaries. These options are operator deployment choices, not automatic properties of every 5G network.

## 10. Security Risks

Core risks include over-privileged functions, exposed SBI endpoints, weak service authorization, misconfigured transport protection, unprotected management interfaces, software and container vulnerabilities, insecure secrets, and insufficient tenant isolation. Incorrect session rules can cause traffic leakage or disruption. Centralized subscription data and authentication services require strict access control and auditability.

## 11. Detection and Defense

Maintain a current NF and interface inventory; restrict management and SBI reachability; apply least privilege and specified mutual authentication; protect credentials and keys; segment control, user, and management networks; harden and patch hosts and orchestration; and validate configuration changes. Monitor service discovery, authentication failures, SBI error rates, session changes, PFCP events, and user-plane anomalies. Retain protected logs with synchronized time and documented access controls.

## 12. Practical Lab

**Objective:** Identify control-plane and user-plane roles in a paper-based 5GC architecture.

- **Required hardware:** Computer only.
- **Required software:** Markdown/Mermaid viewer; optional offline 3GPP documents.
- **Architecture:** Use the diagram in Section 5.
- **Setup requirements:** No RF transmission, no public-network connectivity, and no real subscriber information.
- **Safe instructions:** Label each diagram link as control or user plane; mark which function originates or consumes the interaction; add one defensive control at each trust boundary. Trace registration conceptually, then trace a PDU-session data path separately. Keep the exercise at architecture level and do not replay signaling against live systems.
- **Expected output:** Annotated diagram and a short control-plane/user-plane comparison.
- **Analysis questions:** What is gained by decoupling SMF and UPF? Which interfaces carry user packets? Why is SBI authorization distinct from network reachability?
- **Troubleshooting:** If function responsibilities appear ambiguous, consult TS 23.501 clauses and confirm the applicable release. Do not treat the diagram as a complete list of NFs.
- **Security lessons learned:** A 5GC assessment must cover interfaces, orchestration, function identity, and user-plane configuration—not only radio security.

## 13. Example Scenarios

In a synthetic lab, a UE registers through an emulated gNB. The AMF coordinates access procedures; separate authentication and subscription functions participate. A session request is handled by the SMF, which configures a UPF. Test packets reach a private DN. All addresses, identities, and events are fabricated.

## 14. Important Terminology

5GS, 5GC, NF (Network Function), SBA/SBI, AMF, SMF, UPF, AUSF, UDM, PCF, NRF, NEF, AF, DN, NAS, N2, N3, N4, PFCP, and PDU session. See the project glossary and 3GPP TS 23.501 for normative terminology.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 29.244, *Interface between the Control Plane and the User Plane nodes*: https://www.3gpp.org/dynareport/29244.htm
- 3GPP specifications portal: https://www.3gpp.org/specifications

## 16. Interview Questions

1. What distinguishes a reference point from a service-based interface at a high level?
2. Describe AMF, SMF, and UPF responsibilities.
3. Why is the 5GC control/user-plane separation useful, and what new risks does it create?
4. What security controls should protect management and SBI paths?

## 17. Knowledge Check

1. Which function configures UPF behavior? **Answer:** SMF.
2. Which interface connects NG-RAN and AMF? **Answer:** N2.
3. Does this diagram represent every 5GC function? **Answer:** No; it is deliberately simplified.

## 18. Summary

The 5GC is a function-based core with distinct control and user-plane responsibilities. Standardized interfaces connect the RAN, core functions, and data networks. Its flexibility depends on secure function identity, access control, transport, configuration, and monitoring. Always use release-specific 3GPP procedures to validate detailed behavior.