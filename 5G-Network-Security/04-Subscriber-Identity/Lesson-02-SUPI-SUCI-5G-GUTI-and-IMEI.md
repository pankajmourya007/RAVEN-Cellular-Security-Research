# Lesson 02: SUPI, SUCI, 5G-GUTI, and IMEI

## 1. Learning Objectives

Learners will distinguish permanent subscription identifiers, concealed identifiers, temporary UE identities, and equipment identities; describe the privacy purpose and limits of SUCI; recognize where identifiers can appear in authorized procedures; and handle identity examples using fictional data only.

## 2. Introduction

5G uses several identifiers for different purposes. Confusing them can cause privacy exposure and incorrect attribution. SUPI identifies a subscription permanently, SUCI is a privacy-protecting concealed representation used in applicable procedures, 5G-GUTI is a temporary identity assigned by the network, and IMEI identifies mobile equipment. None should be casually treated as a person's name or a guaranteed means to locate a device.

## 3. Technical Explanation

The Subscription Permanent Identifier (SUPI) is the permanent identity of a 5G subscription. It may use an IMSI-based format or another standardized format, depending on deployment. The Subscription Concealed Identifier (SUCI) is a concealed form of SUPI generated according to the selected protection scheme and home-network public-key parameters. In the IMSI-based format, the SUCI includes routing and protection-related components; it is not simply an encrypted string that an observer can freely reverse. A home network can recover the SUPI through authorized procedures using corresponding private-key material.

The 5G Globally Unique Temporary Identifier (5G-GUTI) is assigned by the network to identify a UE context temporarily and reduce routine use of permanent identity over the air. It includes a globally unique AMF identity component and a 5G-TMSI component. It can change during network procedures and is not a permanent subscriber identifier. Temporary does not mean impossible to correlate: repeated observations, signaling context, or network records may still create privacy risk.

The International Mobile Equipment Identity (IMEI) identifies equipment, not the subscription. Equipment identity checks and subscription identity procedures have different purposes and handling. A handset may be used with different subscriptions, and a subscription may be used with different devices subject to operator policy. An identifier value alone does not establish a person's identity, current location, or ownership.

## 4. Internal Working

When a UE needs to identify its subscription in applicable initial procedures, it can provide a SUCI instead of exposing the SUPI in clear over the radio. The serving network routes authentication toward the home network, where authorized functions recover or otherwise process the SUPI as specified and continue authentication. After registration, the network can assign a temporary identity such as a 5G-GUTI for subsequent use. Equipment identity can be requested or checked separately under applicable procedures and policies. Exact behavior depends on registration state, network configuration, and standards release.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE as UE / USIM
  participant RAN as NG-RAN
  participant AMF as AMF / serving network
  participant HOME as Home network identity functions
  UE->>RAN: Registration with SUCI when applicable
  RAN->>AMF: Forward NAS registration
  AMF->>HOME: Route identity/authentication processing
  HOME-->>AMF: Authorized subscriber context and authentication result
  AMF-->>UE: Registration outcome and temporary identity (e.g. 5G-GUTI)
  Note over UE,HOME: IMEI is an equipment identifier, not a subscription identity
```

## 6. Protocols Involved

Relevant material is specified in 3GPP TS 23.003 for identifiers, TS 24.501 for 5GS NAS procedures and identity handling, TS 23.501 and TS 23.502 for architecture and procedures, and TS 33.501 for security architecture and SUCI-related protection. The exact fields, format options, and procedure details vary by release and deployment. Identifier privacy must be evaluated across the full signaling and logging path, not only one message.

## 7. Hardware Involved

UE hardware and its USIM/eUICC participate in subscriber-side procedures; gNBs carry NAS signaling toward the core; AMF and home-network functions process identity and authentication. No radio equipment is needed for this lesson. Labs use diagrams and invented identifier strings only, not SIM readers, SDRs, or real devices connected to mobile networks.

## 8. Software and Tools

Use official 3GPP specifications, course diagrams, and a local worksheet. If reviewing protocol traces, use only synthetic or explicitly authorized offline files with identifiers replaced by fabricated values. Do not use IMSI-catcher tools, identity harvesting utilities, subscriber lookup services, or public-network captures. Do not enter real identifiers into external websites or shared documents.

## 9. Real-World Applications

SUPI supports subscription identification within protected network procedures; SUCI reduces permanent-identity exposure over the radio; 5G-GUTI supports temporary identification in mobility and registration procedures; and IMEI can support equipment management and policy controls. Network operators and device vendors must protect identity data throughout signaling, logs, analytics, support systems, and retention processes.

## 10. Security Risks

Risks include SUPI exposure due to legacy, fallback, configuration, or implementation conditions; weak or incorrect SUCI protection configuration; overlong reuse or correlation of temporary identifiers; unauthorized collection of identifiers; and conflating IMEI with a person or subscription. Logs, support tickets, and analytics can re-identify individuals when identifiers are linkable. This lesson excludes instructions for collecting identities over the air or tracking people.

## 11. Detection and Defense

Use supported SUCI protection configurations and protect home-network key material; review identity-handling behavior across supported access and fallback modes; rotate or reassign temporary identities according to standard procedures and policy; minimize identifier exposure in logs; and apply strict access control and retention limits. Audit identity-related API and operator access, investigate anomalous clear permanent-identity exposure in authorized traces, and document uncertainty before attributing an event to a subscription, device, or person.

## 12. Practical Lab

**Objective:** Correctly classify synthetic identity tokens and document which entity each represents and what conclusions are not justified.

- **Required hardware:** Computer only.
- **Required software:** Spreadsheet or text editor; optional offline decoder for a synthetic training trace.
- **Architecture:** Use the identity flow in Section 5.
- **Setup requirements:** Generate obviously fictional tokens such as `SUPI-DEMO-001`, `SUCI-DEMO-ALPHA`, `GUTI-DEMO-XYZ`, and `IMEI-DEMO-000`; do not use valid-looking real subscriber or equipment numbers.
- **Safe instructions:** Build a four-column table for identifier, category (permanent subscription, concealed subscription, temporary UE identity, equipment identity), likely issuing/protecting context, and limitations. Add a fictional event timeline showing a mock SUCI followed by a mock temporary identity. Do not decode real SUCI values, query real identifiers, capture radio traffic, or attempt to locate a device or subscriber.
- **Expected output:** A classification table and short explanation of why the four values are not interchangeable and cannot alone identify a human or current location.
- **Analysis questions:** Which identifier is temporary? Which identifies equipment? What is the privacy role of SUCI? Why can a temporary identifier still be linkable in context?
- **Troubleshooting:** If a training trace includes realistic identifiers, stop and replace it with fabricated values before continuing. If identifier formats are ambiguous, consult the applicable release of TS 23.003 rather than guessing.
- **Security lessons learned:** Identifier minimization, protected permanent identities, controlled correlation, and careful attribution all reduce privacy risk.

## 13. Example Scenarios

A fictional UE sends a mock SUCI in a registration example and later receives a mock 5G-GUTI. A separate inventory contains a fictional equipment label. The analyst classifies each value and states that none independently proves the user's identity, exact location, or ownership. The worksheet contains no real subscriber information.

## 14. Important Terminology

SUPI, SUCI, 5G-GUTI, 5G-TMSI, AMF identity, IMSI, IMEI, permanent identifier, concealed identifier, temporary identity, equipment identity, home-network public key, and identity correlation. Related subscription and USIM concepts are covered in Lesson 01.

## 15. Research References

- 3GPP TS 23.003, *Numbering, addressing and identification*: https://www.3gpp.org/dynareport/23003.htm
- 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS)*: https://www.3gpp.org/dynareport/24501.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm

## 16. Interview Questions

1. How do SUPI and SUCI differ?
2. Why does 5G use a temporary identity such as 5G-GUTI?
3. How is IMEI different from a subscription identity?
4. Why can temporary identifiers still present privacy risks?

## 17. Knowledge Check

1. Is SUCI the permanent identifier itself? **Answer:** No; it is a concealed representation of SUPI used under applicable procedures.
2. Does IMEI identify the subscription? **Answer:** No; it identifies equipment.
3. Does a 5G-GUTI prove the identity or current location of a person? **Answer:** No; it is a temporary network identity and requires authorized context to interpret.

## 18. Summary

SUPI is a permanent subscription identity, SUCI is a concealed form used to protect it in applicable procedures, 5G-GUTI is a temporary UE identity, and IMEI identifies equipment. These identifiers serve different roles and can still be sensitive or linkable. Safe analysis uses fictional data, minimizes exposure, and avoids personal attribution without authorized evidence.