# Lesson 01: Introduction to 5G

## 1. Learning Objectives

After this lesson, learners can describe the purpose of 5G, distinguish radio access from core-network functions, explain control-plane and user-plane roles, and identify the boundaries of authorized telecom security research.

## 2. Introduction

Fifth-generation (5G) mobile systems are standardized by the 3rd Generation Partnership Project (3GPP). 5G is not simply a faster radio interface: it combines a radio access network, a packet core, subscriber and policy functions, and service networks. Deployments vary; a device's 5G icon alone does not establish which core or voice architecture is in use.

## 3. Technical Explanation

The User Equipment (UE), commonly a handset or test device, communicates over the 5G New Radio (NR) air interface with a gNB. The 5G Core (5GC) provides access and mobility management, session management, policy, authentication, and packet forwarding. The Access and Mobility Management Function (AMF) handles access and mobility control; the Session Management Function (SMF) manages data sessions; and the User Plane Function (UPF) forwards user traffic toward data networks.

Control-plane signaling coordinates registration, authentication, mobility, and session establishment. User-plane traffic carries application packets. This separation supports flexible deployment and service-based interactions among core functions, but also makes identity, API, configuration, and interconnect security important.

## 4. Internal Working

At a high level, a UE searches for a suitable cell, establishes radio signaling, and performs registration with the 5GC. Network authentication and security procedures establish protected signaling. When data connectivity is needed, session procedures configure a path through the RAN and UPF toward a data network. Specific messages and optional steps depend on release, deployment, and configuration; consult the normative procedures rather than assuming a single universal flow.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE: handset or test device] <-->|NR radio| RAN[gNB / NG-RAN]
  RAN <-->|N2 control signaling| AMF[AMF]
  RAN <-->|N3 user-plane tunnel| UPF[UPF]
  AMF <--> SMF[SMF]
  SMF --> UPF
  UPF --> DN[Data Network / services]
  AMF -.-> AUSF[AUSF and subscription functions]
```

## 6. Protocols Involved

NR radio protocols operate between UE and gNB. Non-Access Stratum (NAS) control signaling supports UE-to-core procedures, carried through the RAN. N2 connects NG-RAN to the AMF; N3 carries user-plane traffic toward the UPF, commonly using GTP-U encapsulation. Service-based interfaces connect 5GC functions. Exact protocol details are specified in 3GPP TS 38.300, TS 23.501, and TS 23.502.

## 7. Hardware Involved

Commercial deployments use operator-managed radio units, antennas, baseband processing, transport networks, and data-center or cloud compute. Research may use computers, authorized test devices, conducted RF setups, shielded enclosures, or simulation. No radiating transmitter should be used outside an authorized, appropriately contained setup.

## 8. Software and Tools

Simulation platforms such as UERANSIM and software cores such as Open5GS or free5GC can support isolated study, subject to their own documentation and limitations. Wireshark and tcpdump support offline packet inspection. Use synthetic identities, local-only interfaces, and generated or authorized captures; do not connect experimental systems to public mobile infrastructure.

## 9. Real-World Applications

5G supports mobile broadband, fixed wireless access, private networks, industrial connectivity, and low-latency or high-reliability services where the deployment is engineered to support them. Security engineering must account for operator roaming, multi-vendor components, cloud infrastructure, and interworking with earlier generations.

## 10. Security Risks

Relevant risk classes include exposed management interfaces, weak service authentication, misconfigured network functions, signaling abuse, software supply-chain weaknesses, subscriber-identity privacy exposure, and inadequate separation between tenants or slices. These are threat categories, not proof that a particular network is vulnerable.

## 11. Detection and Defense

Operators should inventory network functions and interfaces, apply least privilege and mutual authentication where specified, restrict management access, monitor control-plane rates and failures, protect logs, validate configuration, and maintain incident response procedures. Researchers should test only systems for which they have explicit authorization.

## 12. Practical Lab

**Objective:** Map major 5G functions without transmitting radio signals.

- **Required hardware:** A computer; no radio hardware is required.
- **Required software:** A Markdown editor and diagram viewer; optionally a local simulator documentation set.
- **Architecture:** UE → gNB → AMF (control); gNB → UPF → data network (user plane).
- **Setup requirements:** Work offline or in a private host-only lab. Use no real subscriber information.
- **Safe instructions:** Draw the architecture from the diagram; label control-plane versus user-plane links; identify which function manages access, sessions, and packet forwarding. Do not configure an RF transmitter.
- **Expected output:** An annotated architecture diagram and a one-paragraph explanation of each path.
- **Analysis questions:** Which components participate in registration? Which carry application data? What evidence would be needed to distinguish a simulated flow from an operator record?
- **Troubleshooting:** If terminology differs between software documentation and standards, use the relevant 3GPP specification as the normative reference and note release differences.
- **Security lessons learned:** Architecture mapping helps scope defensive controls and prevents conflating radio access, core signaling, and application traffic.

## 13. Example Scenarios

A UE registers through a serving gNB; the AMF manages access control and mobility procedures, while a session is established through the SMF and UPF. This conceptual example does not identify a real subscriber or expose live network signaling.

## 14. Important Terminology

UE, NR, gNB, NG-RAN, 5GC, AMF, SMF, UPF, control plane, user plane, NAS, N2, N3, and GTP-U are defined in the project glossary and relevant 3GPP specifications.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*: https://www.3gpp.org/dynareport/38300.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm

## 16. Interview Questions

1. What is the difference between the control plane and user plane?
2. What are the primary responsibilities of AMF, SMF, and UPF?
3. Why is a 5G system more than its radio interface?
4. What makes a telecom security experiment authorized and contained?

## 17. Knowledge Check

1. Which function forwards user-plane packets toward a data network? **Answer:** UPF.
2. Does the 5G icon alone prove that voice uses VoNR? **Answer:** No; deployment and fallback behavior matter.
3. Can an ordinary person infer another person's real-time location from a phone number? **Answer:** No.

## 18. Summary

5G combines NR access with a flexible core that separates signaling from packet forwarding. Understanding the architecture is a prerequisite for protocol analysis, authorized forensics, and effective defense. Safe research uses isolated simulations, synthetic data, and explicit authorization.