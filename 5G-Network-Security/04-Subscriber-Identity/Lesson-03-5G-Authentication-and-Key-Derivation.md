# Lesson 03: 5G Authentication and Key Derivation

## 1. Learning Objectives

Learners will explain the high-level roles in 5G primary authentication, distinguish authentication from authorization, describe why keys are derived for separate purposes, compare 5G-AKA and EAP-AKA′ at a conceptual level, and analyze a synthetic authentication timeline without handling real credentials.

## 2. Introduction

5G authentication establishes confidence that a subscription possesses the expected secret material and helps establish security context for subsequent communication. It is not the same as proving a user's civil identity, authorizing every requested service, or encrypting all traffic end-to-end. Primary authentication uses standardized procedures and carefully separated functions across the UE, serving network, and home network.

## 3. Technical Explanation

3GPP specifies 5G-AKA and EAP-AKA′ as primary authentication methods. In both, long-term subscriber credential material is provisioned in the USIM and protected home-network systems. The AUSF and UDM/ARPF participate on the home-network side; the serving AMF coordinates access and NAS procedures. Protocol details and supported methods depend on profile and release.

At a high level, the home network supplies an authentication challenge and expected response-related material. The USIM computes a response using its protected credential and challenge; the network compares the result. Authentication also includes freshness and key confirmation considerations, so replayed or stale exchanges should not be treated as valid successful authentication. In 5G-AKA, the serving network's role and home-network confirmation are explicitly addressed in the defined procedure. EAP-AKA′ provides an EAP method with key derivation and network binding properties specified by its standards profile.

After successful primary authentication, a hierarchy of keys is derived and used to establish access-stratum and NAS security contexts. Derivation separates keys by purpose and context; derived keys are not interchangeable with the long-term secret. Subsequent procedures derive keys for particular access, signaling, or user-plane protection functions. This conceptual lesson intentionally omits operational key values, extraction methods, and hand-computable recipes: actual derivation is governed by TS 33.501 and related specifications.

Authentication proves possession of credential material within a protocol context. Authorization and policy decisions determine what an authenticated subscription or NF may do. Encryption and integrity protection are applied by specific protocol layers and contexts; successful authentication alone does not mean every application payload is protected end-to-end.

## 4. Internal Working

The UE requests network access and the serving network initiates an allowed primary authentication method. The serving network obtains the appropriate authentication data through protected core interactions. The UE's USIM processes the challenge, and responses are checked through the defined serving/home-network procedure. On success, the network and UE establish derived security context for the relevant access and NAS procedures. On failure, the procedure terminates or follows specified recovery behavior; implementations should avoid leaking sensitive cause details. Keys remain within intended trust boundaries and are never logged or exported as part of normal troubleshooting.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant UE as UE / USIM
  participant AMF as Serving AMF
  participant AUSF as Home AUSF
  participant UDM as UDM / ARPF
  UE->>AMF: Registration / authentication request
  AMF->>AUSF: Request primary authentication context
  AUSF->>UDM: Obtain authentication data
  UDM-->>AUSF: Authentication challenge/context (protected)
  AUSF-->>AMF: Challenge for UE
  AMF-->>UE: Authentication challenge
  UE->>UE: USIM computes response using protected credential
  UE-->>AMF: Authentication response
  AMF->>AUSF: Forward response for verification
  AUSF-->>AMF: Authentication result and security context outcome
  Note over UE,UDM: Derived keys are purpose-specific; long-term secret is not exported
```

## 6. Protocols Involved

3GPP TS 33.501 specifies 5GS security architecture and authentication procedures; TS 23.501 and TS 23.502 describe architecture and procedures; TS 24.501 defines 5GS NAS protocol procedures; TS 29.509 covers AUSF services; TS 29.503 covers UDM services. EAP-AKA′ is specified by IETF RFC 5448 and its cryptographic updates. Consult the release applicable to an implementation because procedures and supported options evolve.

## 7. Hardware Involved

The UE's USIM/eUICC protects subscriber-side credential operations. Network-side AUSF, UDM/ARPF, and AMF functions run within protected operator infrastructure, with key management and access controls appropriate to deployment. No physical SIM, radio, or production core is required for this conceptual lesson; labs use paper or synthetic events.

## 8. Software and Tools

Use official 3GPP and IETF specifications, course diagrams, and a synthetic event worksheet. A private simulator may be used only with fabricated credentials and isolated networking, but the recommended exercise requires no simulator. Do not use tools that extract secrets, brute-force credentials, replay authentication, or connect to live networks. Never place real keys or authentication vectors in logs, tickets, or chat systems.

## 9. Real-World Applications

Primary authentication supports network access for home and roaming subscribers, while derived security contexts protect defined signaling and access procedures. Separate keys and contexts allow systems to limit the scope of compromise and apply security appropriate to each protocol layer. Authentication telemetry also supports service reliability and defensive incident response, subject to privacy and retention controls.

## 10. Security Risks

Threats include compromise of credential provisioning or key stores, weak access controls to authentication services, replay or freshness failures, incorrect network configuration, downgrade or fallback exposure, implementation defects, and leakage through traces or logs. Misinterpreting authentication success as user identity or service authorization can cause harmful decisions. Storing derived keys outside their intended context can expand compromise impact.

## 11. Detection and Defense

Protect long-term credentials and key stores with strict least-privilege access, hardware-backed protection where appropriate, separation of duties, and audited lifecycle management. Validate freshness, response integrity, and serving-network context according to standards. Monitor abnormal failure rates, unexpected authentication method changes, unusual roaming/authentication patterns, and access to sensitive authentication services. Redact secrets and minimize identifiers in logs; test standards-conformant implementations using authorized synthetic environments.

## 12. Practical Lab

**Objective:** Annotate a fictional primary-authentication sequence and identify trust boundaries, without calculating or exposing keys.

- **Required hardware:** Computer or paper worksheet.
- **Required software:** Text editor or diagramming tool, optional.
- **Architecture:** Use the sequence diagram in Section 5.
- **Setup requirements:** Use only the invented entities `UE-DEMO`, `AMF-DEMO`, `AUSF-DEMO`, and `UDM-DEMO`; represent secrets as `[REDACTED]` and challenges as opaque labels.
- **Safe instructions:** Given a synthetic timeline of request, challenge, response, and success/failure, annotate which entity sends each event, where the long-term credential remains protected, which checks precede success, and which derived security context is established. Mark authentication, authorization, and encryption as distinct concepts. Do not compute keys, use real credentials, capture radio traffic, or replay messages.
- **Expected output:** An annotated sequence with trust boundaries and a short table of claims authentication does and does not establish.
- **Analysis questions:** Why should derived keys be purpose-specific? What does authentication success prove in protocol context? Why is it not equivalent to authorization? Which data must never be logged?
- **Troubleshooting:** If a supplied trace contains realistic identifiers or key material, stop, quarantine it according to local policy, and replace it with the synthetic worksheet.
- **Security lessons learned:** Authentication relies on protected credentials, fresh protocol context, verified outcomes, and strict separation of key purpose and access rights.

## 13. Example Scenarios

A fictional roaming registration sequence shows an authentication challenge and successful response. The analyst records only event labels and result codes, not key values. A later policy check rejects an unauthorized service request despite successful authentication, illustrating that authentication and authorization are separate decisions.

## 14. Important Terminology

5G-AKA, EAP-AKA′, primary authentication, challenge, response, freshness, AUSF, UDM, ARPF, AMF, long-term credential, authentication vector, key hierarchy, key separation, NAS security context, and authorization.

## 15. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 24.501, *Non-Access-Stratum (NAS) protocol for 5G System (5GS)*: https://www.3gpp.org/dynareport/24501.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 29.509, *Authentication Server Function Services*: https://www.3gpp.org/dynareport/29509.htm
- 3GPP TS 29.503, *Unified Data Management Services*: https://www.3gpp.org/dynareport/29503.htm
- IETF RFC 5448, *Improved EAP Method for 3GPP Mobile Network Authentication and Key Agreement (EAP-AKA′)*: https://www.rfc-editor.org/rfc/rfc5448

## 16. Interview Questions

1. What is the high-level role of the USIM, AMF, AUSF, and UDM/ARPF in primary authentication?
2. Why are derived keys separated by purpose and context?
3. How do 5G-AKA and EAP-AKA′ fit into primary authentication at a high level?
4. Why does successful authentication not imply authorization for every service?

## 17. Knowledge Check

1. Should a long-term credential be returned to ordinary device software during authentication? **Answer:** No; it remains protected in the subscriber-side and home-network trust domains.
2. Are derived keys interchangeable across protocol purposes? **Answer:** No; key separation scopes their use.
3. Does authentication success prove the user's civil identity or all requested permissions? **Answer:** No; it establishes a protocol-level result for a subscription context, while authorization is separate.

## 18. Summary

5G primary authentication uses protected subscriber credentials and coordinated serving/home-network functions. Successful authentication leads to purpose-specific security context, not unrestricted authorization or proof of a person's identity. Defenders protect secrets, verify protocol context, minimize logs, and use synthetic data for training.