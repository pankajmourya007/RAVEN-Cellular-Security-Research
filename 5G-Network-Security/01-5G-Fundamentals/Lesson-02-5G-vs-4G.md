# Lesson 02: 5G vs. 4G LTE

## 1. Learning Objectives

Learners will compare LTE and 5G system architecture, identify major core and radio differences, understand interworking and migration, and explain security implications without assuming that newer generation automatically means secure deployment.

## 2. Introduction

Long-Term Evolution (LTE) is a 3GPP fourth-generation system. 5G introduces New Radio (NR) and the 5G Core (5GC), while deployments may also use LTE radio with a 5G core or NR radio anchored to an LTE Evolved Packet Core (EPC). These deployment choices affect signaling paths, service capabilities, and security controls.

## 3. Technical Explanation

LTE's Evolved Packet System includes the Evolved Universal Terrestrial Radio Access Network (E-UTRAN), typically using eNodeBs, and the EPC, whose major nodes include the Mobility Management Entity (MME), Serving Gateway (S-GW), and Packet Data Network Gateway (P-GW). The 5G System (5GS) uses NG-RAN (including gNBs) and a service-based 5GC with functions such as AMF, SMF, and UPF.

5GC service-based interfaces and function decomposition differ from EPC's reference-point architecture. NR can be deployed in standalone (SA) mode with 5GC, or non-standalone (NSA) configurations that use LTE/EPC anchoring. Operators also support interworking and mobility between systems. Features and security properties depend on the exact release, option, implementation, and configuration.

## 4. Internal Working

In a simplified LTE path, the eNodeB connects control signaling to the MME and user traffic through EPC gateways. In a 5G SA path, the gNB connects control signaling to AMF and user traffic to UPF; SMF configures sessions and UPF behavior. In NSA, NR radio resources are added while LTE/EPC remains an anchor in common deployment options. The exact NSA option determines architecture and should be checked against 3GPP specifications.

## 5. Architecture Diagram

```mermaid
flowchart TB
  subgraph LTE[4G LTE / EPC]
    UE4[UE] <-->|LTE| ENB[eNodeB]
    ENB -->|S1-MME| MME[MME]
    ENB -->|S1-U| SGW[S-GW] --> PGW[P-GW] --> DN4[Data Network]
  end
  subgraph SA[5G Standalone / 5GC]
    UE5[UE] <-->|NR| GNB[gNB]
    GNB -->|N2| AMF[AMF]
    GNB -->|N3| UPF[UPF] --> DN5[Data Network]
    AMF <--> SMF[SMF]
    SMF --> UPF
  end
  UE5 -. NSA deployments may use LTE/EPC anchoring .-> ENB
```

## 6. Protocols Involved

LTE uses E-UTRA radio protocols, NAS, S1 signaling, and EPC interfaces such as S1-MME and S1-U. 5G uses NR, NAS, NG interfaces N2 and N3, and 5GC service-based interfaces. Both generations use GTP in relevant user-plane contexts, but interface endpoints, procedures, and security associations differ. IMS may provide operator voice services across generations; voice service is not synonymous with a particular radio generation.

## 7. Hardware Involved

LTE and 5G deployments include radio units, antennas, baseband processing, transport, timing, and compute. Multi-mode UE hardware may support both LTE and NR. Safe research hardware is limited to authorized test equipment and contained lab setups; software simulation avoids over-the-air transmission.

## 8. Software and Tools

Use Wireshark for authorized/offline protocol captures, and simulators or core implementations for isolated experiments. Open5GS, free5GC, UERANSIM, and srsRAN have different capabilities and should be evaluated against their official documentation. Do not attach laboratory components to public networks or use unapproved SIM credentials.

## 9. Real-World Applications

Operators migrate incrementally, maintaining LTE coverage and compatibility while introducing NR and 5GC. NSA can accelerate NR deployment using existing LTE infrastructure; SA enables a 5GC-based path. Roaming and interworking preserve service continuity but introduce additional trust boundaries and configuration requirements.

## 10. Security Risks

Interworking can inherit risks from legacy signaling, gateways, and inconsistent policy enforcement. A service-based architecture can introduce API and cloud-configuration risks. Neither generation is inherently secure if authentication, transport protection, access control, patching, and monitoring are deficient. Legacy components can remain in the path even when a user device supports 5G.

## 11. Detection and Defense

Maintain an accurate inventory of deployed radio/core modes and interconnects. Apply security controls appropriate to every interface, protect and monitor signaling gateways, enforce API authorization, correlate events across LTE and 5G functions, and test fallback and roaming policies in a controlled environment. Use standards-based configuration baselines and vendor advisories.

## 12. Practical Lab

**Objective:** Compare a conceptual LTE/EPC flow with a 5G SA flow.

- **Required hardware:** Computer only; no RF device required.
- **Required software:** Diagram editor or Markdown viewer; optional Wireshark for a provided offline training capture.
- **Architecture:** Compare the two subgraphs above.
- **Setup requirements:** Use offline materials, synthetic captures, and a private lab. Do not capture live operator traffic.
- **Safe instructions:** Create a table mapping eNodeB to gNB, MME to AMF (not a one-to-one functional equivalence), and EPC gateways to 5G session/user-plane roles. Mark control and user planes. Label NSA as an LTE-anchored deployment family, not a synonym for SA.
- **Expected output:** A one-page comparison table and annotated diagram.
- **Analysis questions:** Which interfaces change? Which responsibilities are decomposed in 5GC? Why must a security assessment include legacy interworking?
- **Troubleshooting:** If a message name or deployment option is unclear, record the specification release and consult TS 23.501, TS 23.502, TS 23.401, and TS 38.300.
- **Security lessons learned:** Migration creates mixed-generation trust boundaries; security must be assessed end to end rather than inferred from the radio label.

## 13. Example Scenarios

A device camps on LTE where NR coverage is unavailable and later uses an operator's configured 5G service. Mobility and voice behavior depend on network configuration and device support. This example does not imply that every 5G-capable device uses 5GC or VoNR in every location.

## 14. Important Terminology

EPC, E-UTRAN, eNodeB, MME, S-GW, P-GW, NG-RAN, gNB, 5GC, NSA, SA, N2, N3, S1-MME, and S1-U. See [GLOSSARY.md](../GLOSSARY.md) and 3GPP specifications for normative definitions.

## 15. Research References

- 3GPP TS 23.401, *General Packet Radio Service (GPRS) enhancements for E-UTRAN access*: https://www.3gpp.org/dynareport/23401.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall Description; Stage 2*: https://www.3gpp.org/dynareport/38300.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm

## 16. Interview Questions

1. Describe the principal EPC nodes and their broad responsibilities.
2. How do AMF, SMF, and UPF divide functions in 5GC?
3. Distinguish standalone and non-standalone 5G deployments.
4. Why does 5G deployment not eliminate the need to assess legacy signaling?

## 17. Knowledge Check

1. Does NSA necessarily mean 5G Core? **Answer:** No; common NSA deployments use LTE/EPC anchoring.
2. Is AMF a direct functional replacement for MME? **Answer:** No; responsibilities and architecture differ.
3. Does NR availability prove a call uses VoNR? **Answer:** No; voice architecture and fallback configuration matter.

## 18. Summary

LTE/EPC and 5G/5GC differ in radio access, core architecture, and interface models. Real networks often interwork across generations, so security analysis must identify the actual deployment and trust boundaries. Capability labels alone do not establish the control path or security posture.