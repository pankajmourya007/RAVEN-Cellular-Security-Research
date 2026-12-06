# Lesson 01: SIM, USIM, and Subscription Data

## 1. Learning Objectives

Learners will distinguish a SIM card, the USIM application, and operator-held subscription data; describe the role of the UICC and secure elements; identify the high-level relationship between subscriber credentials and 5G authentication; and handle identity data safely in synthetic, authorized exercises.

## 2. Introduction

Mobile subscription identity and authentication depend on both a subscriber-side credential environment and network-side records. Everyday usage often calls the removable card a “SIM,” but 3GPP systems use the USIM application, which may reside on a removable UICC or an embedded/eUICC platform. The card or embedded secure environment is not the whole subscription: operator systems maintain related subscription profiles and authentication material. This lesson introduces those roles without exposing real credentials or describing credential extraction.

## 3. Technical Explanation

A UICC is a tamper-resistant smart-card platform that can host one or more applications. The USIM application provides 3GPP subscriber functions, including identity-related operations and authentication support. A physical removable UICC is one implementation; eSIM/eUICC deployments manage profiles in an embedded platform. A consumer device may also support other application types, so “SIM” is often colloquial rather than a precise description of the application in use.

The subscription is provisioned with identifiers and authentication-related data. A long-term secret is provisioned in the subscriber's secure environment and corresponding network-side authentication systems. Authentication procedures use derived values and challenge-response operations; the long-term secret should not be disclosed to the device operating system, user, or ordinary packet capture. In 5G, the AUSF and UDM/ARPF participate in authentication functions, while the USIM performs the corresponding subscriber-side operations as specified by 3GPP.

Subscription data is broader than an identifier or a card. It can include service entitlements, authentication parameters, status, and policy-related attributes stored or managed in operator systems. Exact data models and storage arrangements depend on network design and release. A USIM is not an account database and does not, by itself, prove who is physically using a device.

## 4. Internal Working

At a high level, an operator provisions a subscription and its credentials into controlled network systems and a USIM profile. During network authentication, the serving network obtains or derives appropriate authentication material through protected core procedures. The UE's USIM processes the challenge using its protected credential and returns a response; the network validates the result. Session and service authorization use further subscription and policy context. Detailed key derivation belongs in the authentication lesson; this lesson does not provide procedures for reading, copying, or testing real credentials.

## 5. Architecture Diagram

```mermaid
flowchart LR
  subgraph Device[UE / device]
    USIM[USIM application]
    ME[Mobile equipment and modem]
    USIM <--> ME
  end
  RAN[gNB / access network] --> AMF[AMF]
  ME <--> RAN
  AMF --> AUSF[AUSF]
  AUSF --> UDM[UDM / ARPF authentication functions]
  UDM --> SUB[Protected subscription and credential records]
  USIM -. challenge-response using protected credential .-> AUSF
```

## 6. Protocols Involved

Relevant specifications include 3GPP TS 31.102 for the USIM application, TS 31.101 for UICC-terminal interface characteristics, TS 23.501 for 5GS architecture, TS 23.502 for procedures, TS 33.501 for 5G security architecture and authentication, and TS 23.003 for numbering, addressing, and identification. Exact support and behavior depend on release, profile, and implementation. SIM/UICC interfaces must only be studied using authorized test cards and documentation.

## 7. Hardware Involved

Subscriber-side implementations include removable UICC cards, embedded UICCs (eUICCs), and compatible mobile equipment/modems. Network-side functions run on protected operator infrastructure. Safe course exercises require only a computer and fabricated data; they do not require a SIM reader, live subscription, or radio equipment. Never connect test equipment to a real card or network without explicit authorization.

## 8. Software and Tools

Use official 3GPP specifications, operator-provided documentation, and synthetic subscription records. A spreadsheet or local text editor is sufficient for the lab. If a simulated core is used, keep it isolated and populate it only with fabricated credentials. Do not use SIM-dumping utilities, real subscriber credentials, production provisioning systems, or third-party sites that invite uploading card data.

## 9. Real-World Applications

USIM profiles enable subscriber authentication and support network access across compatible devices. Operators provision and manage subscription profiles, service entitlements, and authentication records. eSIM technology supports remote profile lifecycle management under defined security and operational controls. Device replacement, roaming, subscription suspension, and credential lifecycle processes must preserve security and service continuity.

## 10. Security Risks

Risks include credential theft, unauthorized profile provisioning, weak account recovery, insider misuse, compromised provisioning systems, insecure handling of subscription exports, and exposure of identifiers in logs or support workflows. A card's physical security is only one part of the trust model. Misunderstanding an identifier as proof of a person can cause privacy harm and false attribution. Cloned, stolen, or mismanaged credentials may enable unauthorized service access; detailed attack methods are outside this defensive lesson.

## 11. Detection and Defense

Protect provisioning and authentication systems with strict access controls, separation of duties, strong auditing, secure key management, and documented profile lifecycle processes. Minimize identifier collection and redact credentials and sensitive fields from logs. Detect unusual profile changes, repeated authentication failures, unexpected subscription-state transitions, and access to provisioning records. Use approved recovery procedures, protect customer-support workflows against social engineering, and review access to authentication material regularly.

## 12. Practical Lab

**Objective:** Classify synthetic artifacts by whether they describe the USIM application, the device/platform, or operator-held subscription records.

- **Required hardware:** Computer only.
- **Required software:** Spreadsheet or text editor; optional isolated 5G-core simulator with fabricated data only.
- **Architecture:** Use the conceptual flow in Section 5; do not connect to a real network.
- **Setup requirements:** Create a fictional subscriber profile with invented identifiers and dummy values. Do not enter real IMSI/SUPI values, keys, phone numbers, card data, or customer records.
- **Safe instructions:** Prepare three mock artifacts: (a) a USIM profile capability summary, (b) a device/eUICC platform inventory, and (c) a network-side subscription entitlement record. Label each with its fictional owner, data category, sensitivity, and responsible system. Remove all secret values from the worksheet. Map each artifact to the component that should protect it. Do not read, export, clone, or authenticate a real card.
- **Expected output:** A data-flow and responsibility table distinguishing card/application functions from device and network subscription records, with a short list of fields that must be treated as secret or sensitive.
- **Analysis questions:** Why is “SIM” an imprecise term? Which component should protect long-term authentication secrets? Does a subscription identifier alone establish a human identity? Which synthetic fields should never appear in operational logs?
- **Troubleshooting:** If the simulated environment requires genuine credentials or external connectivity, stop and use the paper-only synthetic exercise instead.
- **Security lessons learned:** Protect credential material end-to-end, minimize personal data, and distinguish a subscription from its user and device.

## 13. Example Scenarios

A fictional operator migrates a test subscription from a removable UICC to an eUICC profile. The security reviewer inventories which system stores profile status, which secure environment performs subscriber-side authentication, and which operator functions maintain subscription data. The review uses dummy values and confirms that logs contain event identifiers rather than authentication secrets.

## 14. Important Terminology

UICC, USIM, SIM (colloquial usage), eUICC, UE, subscription profile, subscriber identity, long-term credential, authentication vector, UDM, ARPF, AUSF, provisioning, and entitlement. Related identity formats are covered in the next lesson; authentication and key derivation are covered later in this module.

## 15. Research References

- 3GPP TS 31.102, *Characteristics of the Universal Subscriber Identity Module (USIM) application*: https://www.3gpp.org/dynareport/31102.htm
- 3GPP TS 31.101, *UICC-terminal interface; Physical and logical characteristics*: https://www.3gpp.org/dynareport/31101.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 23.003, *Numbering, addressing and identification*: https://www.3gpp.org/dynareport/23003.htm

## 16. Interview Questions

1. What is the distinction between a UICC, a USIM application, and a subscription?
2. Why should a long-term authentication secret not be exposed to ordinary software or logs?
3. Which 5GC functions participate in subscriber authentication at a high level?
4. Why does a subscriber identifier not prove the identity of the person using a device?

## 17. Knowledge Check

1. Is a USIM the same thing as all operator subscription data? **Answer:** No; it is a subscriber-side application, while subscription records are also managed in network systems.
2. Is every modern SIM implementation a removable card? **Answer:** No; embedded/eUICC implementations are also used.
3. Should an analyst put real authentication secrets into a course worksheet? **Answer:** No; use fabricated values and never disclose secrets.

## 18. Summary

The USIM is an application in a protected subscriber-side environment, while subscription data and authentication functions also reside in controlled network systems. Removable UICCs and eUICCs are different deployment forms. Safe analysis separates device, application, subscription, and user; protects credentials; and uses synthetic data only.